"""No optimizer, no step: topic extraction and local objective gradients."""
import os,json,time,gc
import torch
from transformers import AutoModelForCausalLM,AutoTokenizer,set_seed
from peft import PeftModel
import aaip2_run as p
from aaip.training.durable import DraftStore
from aaip.training.loss_masking import build_masked_example,render_qwen_chatml_with_spans
from aaip.training.field_objective import field_balanced_loss
from aaip2_fit_metrics import field_positions,selected_cross_entropy
from aaip2_native_query_data import build
from aaip2_bilingual_pilot import SYSTEM,TOOLS
from aaip2_transfer_data import normalize
from aaip2_gradient_geometry import geometry

def main():
 set_seed(42);torch.set_num_threads(4);torch.set_num_interop_threads(1);assert not torch.cuda.is_available()
 work=p.WORK/'copy-gradient';work.mkdir(parents=True,exist_ok=True);out=p.ROOT/'public_reports/copy-gradient';out.mkdir(parents=True,exist_ok=True)
 store=DraftStore(os.environ['PROBE_RELEASE_ID']);assert store.release_id not in ['468938755','470008914','470100956']
 DraftStore('468938755').restore_directory('merged-fp16.tar',work)
 DraftStore('470008914').restore_directory('balanced-step-48.tar',work)
 DraftStore('470100956').restore_directory('native-query-step-48.tar',work)
 route,direct,held=build();faheld=[x for x in held if x['language']=='fa'];assert len(faheld)==12
 selected=[x for x in route if x['id'].startswith('balanced-comfort-a-')]+[x for x in direct if '-sum-14' in x['id'] or '-json-Roya' in x['id'] or '-word-happy' in x['id']];assert len(selected)==18
 (out/'data.json').write_text(json.dumps({'copy_items':faheld,'gradient_items':selected,'gradient_group_order':['fa_route','en_route','direct'],'common_target_policy':'native query for FA, same rows/targets on both adapters'},ensure_ascii=False,indent=2))
 tok=AutoTokenizer.from_pretrained(work/'merged_fp16');results={};start=time.monotonic()
 for label,adapter in [('base',None),('balanced','balanced-step-48'),('native','native-query-step-48')]:
  model=AutoModelForCausalLM.from_pretrained(work/'merged_fp16',dtype=torch.float32,attn_implementation='eager');model.config.use_cache=False
  if adapter:model=PeftModel.from_pretrained(model,work/adapter,is_trainable=True)
  model.eval();versions=[v._version for v in model.parameters()];snapshot={n:v.detach().clone() for n,v in model.named_parameters() if 'lora_' in n}
  copies=[]
  for item in faheld:
   q='فقط عبارت موضوع اصلی درخواست زیر را عیناً به فارسی بنویس؛ نه نوع منبع، نه توضیح و نه ابزار.\nدرخواست: '+item['q']
   ids=tok.apply_chat_template([{'role':'system','content':SYSTEM},{'role':'user','content':q}],tokenize=True,add_generation_prompt=True,return_tensors='pt')
   with torch.inference_mode():g=model.generate(ids,attention_mask=torch.ones_like(ids),max_new_tokens=64,do_sample=False,num_beams=1,use_cache=True,pad_token_id=tok.pad_token_id)
   new=g[0,ids.shape[1]:];text=tok.decode(new,skip_special_tokens=True).strip();expected=' '.join(item['query_aliases'][1]);clean=normalize(text).strip('«»"\' .،:؛')
   copies.append({'id':item['id'],'q':q,'expected':expected,'output':text,'exact':clean==normalize(expected) and len(new)<64,'contains_expected':normalize(expected) in normalize(text),'cap_hit':len(new)>=64})
   print('COPY',label,item['id'],copies[-1]['exact'],flush=True)
  data={'copy':copies,'copy_exact':sum(x['exact'] for x in copies),'copy_contains':sum(x['contains_expected'] for x in copies),'gradient':None}
  if adapter:
   names=[n for n,v in model.named_parameters() if v.requires_grad];params=[v for n,v in model.named_parameters() if v.requires_grad];assert names and all('lora_' in n for n in names)
   vectors=[];means=[];groups=[[x for x in selected if 'engine' in x and x['language']=='fa'],[x for x in selected if 'engine' in x and x['language']=='en'],[x for x in selected if 'engine' not in x]]
   for group in groups:
    assert len(group)==6;model.zero_grad(set_to_none=True);ls=[]
    for row in group:
     f=build_masked_example(row['messages'],tok,tools=TOOLS,max_length=1600,verify_against_template=True);assert f is not None
     pos=[i for i in range(1,len(f['labels'])) if f['labels'][i]!=-100];spec=None
     if 'engine' in row:
      text,spans=render_qwen_chatml_with_spans(row['messages'],tools=TOOLS);enc=tok(text,add_special_tokens=False,return_offsets_mapping=True);assert enc['input_ids']==f['input_ids'];e,_=field_positions(text,enc['offset_mapping'],spans,'engine_group');q,_=field_positions(text,enc['offset_mapping'],spans,'query');spec=([pos.index(i) for i in e],[pos.index(i) for i in q])
     ids=torch.tensor([f['input_ids'][:max(pos)+1]],dtype=torch.long);logits=model(input_ids=ids,attention_mask=torch.ones_like(ids),logits_to_keep=torch.tensor([i-1 for i in pos]),use_cache=False).logits;ce=selected_cross_entropy(logits,f['input_ids'],pos);loss=field_balanced_loss(ce,*spec) if spec else ce.mean();ls.append(float(loss.detach()));(loss/6).backward()
    assert all(v.grad is not None and torch.isfinite(v.grad).all() for v in params)
    vectors.append(torch.cat([v.grad.detach().flatten().double() for v in params]));means.append(sum(ls)/6)
   gram=[[float(torch.dot(a,b)) for b in vectors] for a in vectors];data['gradient']={'gram':gram,'geometry':geometry(gram),'group_mean_loss':means,'parameter_names':names,'parameter_count':sum(v.numel() for v in params),'scope':'fixed 18 training examples, common native target; local first-order raw gradient, not Adam step'}
  assert versions==[v._version for v in model.parameters()]
  assert all(torch.equal(snapshot[n],v.detach()) for n,v in model.named_parameters() if n in snapshot)
  data['weights_unchanged']=True;results[label]=data;(out/(label+'.json')).write_text(json.dumps(data,ensure_ascii=False,indent=2));store.upload_directory(out,f'copy-gradient-{label}.tar')
  model.zero_grad(set_to_none=True);del model;gc.collect()
 report={'results':results,'training_updates':0,'copy_generations':36,'gradient_example_backwards':36,'seconds':time.monotonic()-start,'release_approved':False,'warning':'copy without tools is a separate prompt/task; gradient conflict is neither a causal attribution nor PCGrad efficacy proof'}
 (out/'report.json').write_text(json.dumps(report,ensure_ascii=False,indent=2));store.upload_directory(out,'copy-gradient-evidence.tar');print('COPY_GRADIENT_COMPLETE',flush=True)
if __name__=='__main__':main()
