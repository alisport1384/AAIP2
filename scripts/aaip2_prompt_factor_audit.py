"""CPU inference-only factorial prompt audit, all cells freshly generated."""
import os,json,time,gc,hashlib
from pathlib import Path
import torch
from transformers import AutoModelForCausalLM,AutoTokenizer,GenerationConfig,set_seed
import aaip2_run as p
from aaip.training.durable import DraftStore,sha256
from aaip2_foundation_spec import items,score_output,summarize,transitions
from aaip2_prompt_factor_spec import CELLS,system_text,tool_schemas

def main():
 set_seed(42);torch.set_num_threads(4);torch.set_num_interop_threads(1);assert not torch.cuda.is_available()
 store=DraftStore(os.environ['AUDIT_RELEASE_ID']);assert store.release_id!='468938755';work=p.WORK/'prompt-factor';work.mkdir(parents=True,exist_ok=True);out=p.ROOT/'public_reports/prompt-factor';out.mkdir(parents=True,exist_ok=True)
 def save(name,obj):(out/(name+'.json')).write_text(json.dumps(obj,ensure_ascii=False,indent=2))
 DraftStore('468938755').restore_directory('merged-fp16.tar',work);model=AutoModelForCausalLM.from_pretrained(str(work/'merged_fp16'),dtype=torch.float32,attn_implementation='eager');model.requires_grad_(False);model.eval();versions=[x._version for x in model.parameters()]
 tok=AutoTokenizer.from_pretrained('Qwen/Qwen2.5-0.5B-Instruct',revision=p.MODEL_REVISION);rows=items();save('items',rows);results={};start=time.monotonic();hashes={}
 save('provenance',{'model':'project_after110','source_draft':468938755,'source_archive':'merged-fp16.tar','weights_file_sha256':sha256(work/'merged_fp16/model.safetensors'),'tokenizer_revision':p.MODEL_REVISION,'training_updates':0,'all_cells_fresh':True,'schema_changes':'description fields only; underlying contracts unchanged','factors':CELLS,'systems':{str(b):system_text(b) for b in [False,True]},'schemas':{str(b):tool_schemas(b) for b in [False,True]}})
 for label,clarified,described in CELLS:
  records=[];inputs=[];begin=time.monotonic()
  for row in rows:
   kw={'tools':tool_schemas(described)} if row['tools'] else {};ids=tok.apply_chat_template([{'role':'system','content':system_text(clarified)},{'role':'user','content':row['q']}],tokenize=True,add_generation_prompt=True,return_tensors='pt',**kw);inputs.append(ids.tolist())
   cfg=GenerationConfig(do_sample=False,num_beams=1,use_cache=True,max_new_tokens=row['cap'],bos_token_id=tok.bos_token_id,eos_token_id=tok.eos_token_id,pad_token_id=tok.pad_token_id,repetition_penalty=1.0)
   with torch.inference_mode():g=model.generate(ids,attention_mask=torch.ones_like(ids),generation_config=cfg,use_model_defaults=False)
   new=g[0,ids.shape[1]:];text=tok.decode(new,skip_special_tokens=True).strip();rec={'item':row,'output':text,'new_tokens':len(new),'input_tokens':ids.shape[1],'input_sha256':hashlib.sha256(json.dumps(ids.tolist(),separators=(',',':')).encode()).hexdigest(),**score_output(row,text,len(new)>=row['cap'])};records.append(rec);save(label,{'records':records,'slices':summarize(records)});print('FACTOR',label,row['id'],rec['passed'],len(new),flush=True)
  assert versions==[x._version for x in model.parameters()] and all(x.grad is None and not x.requires_grad for x in model.parameters())
  hashes[label]=hashlib.sha256(json.dumps(inputs,separators=(',',':')).encode()).hexdigest();results[label]={'records':records,'slices':summarize(records),'weights_unchanged':True,'seconds':time.monotonic()-begin,'input_ids_sha256':hashes[label]};save(label,results[label]);store.upload_directory(out,'factor-'+label+'.tar')
 for a,b in [('original_compact','original_described'),('clarified_compact','clarified_described')]:
  for x,y in zip(results[a]['records'],results[b]['records']):
   if not x['item']['tools']:assert x['input_sha256']==y['input_sha256'] and x['output']==y['output']
 paired={a+'_to_'+b:transitions(results[a]['records'],results[b]['records']) for a,b in [('original_compact','original_described'),('original_compact','clarified_compact'),('clarified_compact','clarified_described'),('original_described','clarified_described')]}
 report={'results':results,'paired_changes':paired,'training_updates':0,'generations':240,'seconds':time.monotonic()-start,'release_approved':False,'scope':'development diagnosis only; description factor also changes token length','literal_schema_negative_control_passed':True};save('report',report);store.upload_directory(out,'factor-evidence.tar');print('FACTOR_COMPLETE',flush=True)
if __name__=='__main__':main()
