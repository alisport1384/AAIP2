"""Inference-only bilingual instruction matrix on fixed base and two fixed adapters."""
import os,json,time,gc
import torch
from transformers import AutoModelForCausalLM,AutoTokenizer,set_seed
from peft import PeftModel
import aaip2_run as p
from aaip.training.durable import DraftStore
from aaip2_bilingual_pilot import SYSTEM
from aaip2_instruction_matrix import build,score

def main():
 set_seed(42);torch.set_num_threads(4);torch.set_num_interop_threads(1);assert not torch.cuda.is_available()
 work=p.WORK/'instruction-probe';work.mkdir(parents=True,exist_ok=True);out=p.ROOT/'public_reports/instruction-probe';out.mkdir(parents=True,exist_ok=True)
 store=DraftStore(os.environ['PROBE_RELEASE_ID']);assert store.release_id not in ['468938755','470008914','470100956']
 DraftStore('468938755').restore_directory('merged-fp16.tar',work);DraftStore('470008914').restore_directory('balanced-step-48.tar',work);DraftStore('470100956').restore_directory('native-query-step-48.tar',work)
 items=build();(out/'items.json').write_text(json.dumps(items,ensure_ascii=False,indent=2));tok=AutoTokenizer.from_pretrained(work/'merged_fp16');start=time.monotonic();results={}
 for label,adapter in [('base',None),('balanced','balanced-step-48'),('native','native-query-step-48')]:
  model=AutoModelForCausalLM.from_pretrained(work/'merged_fp16',dtype=torch.float32,attn_implementation='eager')
  if adapter:model=PeftModel.from_pretrained(model,work/adapter,is_trainable=False)
  model.requires_grad_(False);model.eval();versions=[v._version for v in model.parameters()];records=[]
  for item in items:
   ids=tok.apply_chat_template([{'role':'system','content':SYSTEM},{'role':'user','content':item['q']}],tokenize=True,add_generation_prompt=True,return_tensors='pt')
   with torch.inference_mode():g=model.generate(ids,attention_mask=torch.ones_like(ids),max_new_tokens=64,do_sample=False,num_beams=1,use_cache=True,pad_token_id=tok.pad_token_id)
   new=g[0,ids.shape[1]:];text=tok.decode(new,skip_special_tokens=True).strip();records.append({'item':item,'output':text,'scores':score(text,item['expected'],len(new)>=64)});print('MATRIX',label,item['id'],records[-1]['scores'],flush=True)
  assert versions==[v._version for v in model.parameters()]
  slices={}
  for x in records:
   k=x['item']['language']+'/'+x['item']['task'];d=slices.setdefault(k,{'total':0,'exact':0,'contains':0,'cap_hits':0});d['total']+=1;d['exact']+=int(x['scores']['exact']);d['contains']+=int(x['scores']['contains']);d['cap_hits']+=int(x['scores']['cap_hit'])
  strong={lang:all(slices[lang+'/'+task]['exact']>=3 for task in ['echo','marked','unmarked']) for lang in ['fa','en']}
  results[label]={'records':records,'slices':slices,'descriptive_strong':strong,'weights_unchanged':True};(out/(label+'.json')).write_text(json.dumps(results[label],ensure_ascii=False,indent=2));store.upload_directory(out,f'instruction-{label}.tar');del model;gc.collect()
 report={'results':results,'training_updates':0,'generations':72,'seconds':time.monotonic()-start,'release_approved':False,'scope':'two synthetic topics, two phrasings, no tools; not comprehensive language understanding or production routing'};(out/'report.json').write_text(json.dumps(report,ensure_ascii=False,indent=2));store.upload_directory(out,'instruction-evidence.tar');print('INSTRUCTION_MATRIX_COMPLETE',flush=True)
if __name__=='__main__':main()
