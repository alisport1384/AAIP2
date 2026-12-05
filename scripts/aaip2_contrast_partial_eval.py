"""Inference only on durable update24 from budget-interrupted source contrast."""
import os,json,time,hashlib
import torch
from transformers import AutoModelForCausalLM,AutoTokenizer,set_seed
from peft import PeftModel
import aaip2_run as p
from aaip.training.durable import DraftStore
from aaip2_bilingual_pilot import SYSTEM,TOOLS
from aaip2_semantic_pilot import evaluate
from aaip2_transfer_eval import score
from aaip2_instruction_matrix import score as instruction_score
from aaip2_contrast_partial_spec import spec,assess,assert_alignment

def main():
 set_seed(42);torch.set_num_threads(4);torch.set_num_interop_threads(1);assert not torch.cuda.is_available()
 work=p.WORK/'contrast-partial';work.mkdir(parents=True,exist_ok=True);out=p.ROOT/'public_reports/contrast-partial';out.mkdir(parents=True,exist_ok=True)
 store=DraftStore(os.environ['PARTIAL_RELEASE_ID']);assert store.release_id not in ['468938755','470214443']
 source=DraftStore('470214443');DraftStore('468938755').restore_directory('merged-fp16.tar',work);source.restore_directory('contrast-step-24.tar',work);source.restore_directory('contrast-before.tar',work/'reference');ref=work/'reference/source-contrast'
 state=torch.load(work/'contrast-step-24/training_state.pt',map_location='cpu',weights_only=True);assert state['step']==24;del state
 def save(name,obj): (out/(name+'.json')).write_text(json.dumps(obj,ensure_ascii=False,indent=2))
 references={k:json.loads((ref/(filename+'.json')).read_text()) for k,filename in [('before','before'),('legacy_before','legacy-before'),('previous_before','previous-before'),('retention_before','retention-before'),('aux_before','aux-before')]}
 data=spec()
 for k,bkey in [('main','before'),('legacy','legacy_before'),('previous','previous_before'),('aux','aux_before')]:assert data[k]==[r['item'] for r in references[bkey]['records']]
 rb=references['retention_before'];expected=[(r,tools) for tools in ['with_tools','no_tools'] for r in data['retention']];assert expected==[(r['item'],r['tools']) for r in rb['records']]
 save('reference-provenance',{'source_run':47508190242,'source_draft':470214443,'adapter_step':24,'base_draft':468938755,'baseline_reused_not_regenerated':True,'reference_sha256':{x.name:hashlib.sha256(x.read_bytes()).hexdigest() for x in ref.glob('*.json')},'all_items_order_and_conditions_identical':True})
 for k,v in references.items():save(k,v)
 tok=AutoTokenizer.from_pretrained(work/'merged_fp16');model=AutoModelForCausalLM.from_pretrained(work/'merged_fp16',dtype=torch.float32,attn_implementation='eager');model=PeftModel.from_pretrained(model,work/'contrast-step-24',is_trainable=False);model.requires_grad_(False);model.eval();assert not any(v.requires_grad for v in model.parameters());versions=[v._version for v in model.parameters()];start=time.monotonic()
 def ev(label,rows):
  result=score(evaluate(model,tok,rows,out,label+'-raw'));save(label,result);return result
 after=ev('after',data['main']);legacy_after=ev('legacy_after',data['legacy']);previous_after=ev('previous_after',data['previous']);store.upload_directory(out,'partial-main.tar')
 def literal_eval(label,rows,retention):
  records=[];slices={}
  variants=[('with_tools',TOOLS),('no_tools',None)] if retention else [('with_tools',TOOLS)]
  for tools_label,tools in variants:
   for item in rows:
    kw={'tools':tools} if tools else {};ids=tok.apply_chat_template([{'role':'system','content':SYSTEM},{'role':'user','content':item['q']}],tokenize=True,add_generation_prompt=True,return_tensors='pt',**kw)
    with torch.inference_mode():g=model.generate(ids,attention_mask=torch.ones_like(ids),max_new_tokens=64,do_sample=False,num_beams=1,use_cache=True,pad_token_id=tok.pad_token_id)
    new=g[0,ids.shape[1]:];text=tok.decode(new,skip_special_tokens=True).strip();sc=instruction_score(text,item['expected'],len(new)>=64);rec={'item':item,'output':text,**sc}
    if retention:rec['tools']=tools_label
    records.append(rec);key='/'.join(([tools_label] if retention else [])+[item['language'],item['task']]);v=slices.setdefault(key,{'total':0,'exact':0,'cap_hits':0});v['total']+=1;v['exact']+=int(sc['exact']);v['cap_hits']+=int(sc['cap_hit']);save(label,{'records':records,'slices':slices});print('PARTIAL_EVAL',label,item['id'],tools_label,sc,flush=True)
  return {'records':records,'slices':slices}
 ra=literal_eval('retention_after',data['retention'],True);store.upload_directory(out,'partial-retention.tar');aa=literal_eval('aux_after',data['aux'],False)
 for b,a in [('before',after),('legacy_before',legacy_after),('previous_before',previous_after),('aux_before',aa)]:assert_alignment(references[b],a)
 assert versions==[v._version for v in model.parameters()];assert all(v.grad is None for v in model.parameters());save('inference-invariance',{'weights_version_unchanged':True,'all_grad_none':True,'training_updates':0})
 gates,lost,lost_ret,pairs=assess(references['before'],after,rb,ra,legacy_after,previous_after,aa)
 report={**references,'after':after,'legacy_after':legacy_after,'previous_after':previous_after,'retention_after':ra,'aux_after':aa,'gates':gates,'partial_checkpoint_meets_gates':all(gates.values()),'pilot_passed':None,'training_completed':False,'training_updates_this_run':0,'adapter_step':24,'generations_this_run':214,'reused_baseline_generations':214,'lost_baseline_controls':lost,'lost_baseline_retention':lost_ret,'counterfactual_pairs':pairs,'weights_unchanged':True,'seconds':time.monotonic()-start,'release_approved':False,'scope':'partial update24 checkpoint only; never reconstructs missing update40 or completed update48; historical/development evaluation'}
 save('report',report);store.upload_directory(out,'partial-evidence.tar');print('PARTIAL_COMPLETE',json.dumps(gates),flush=True)
if __name__=='__main__':main()
