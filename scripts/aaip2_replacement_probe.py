"""Inference-only alternative candidate screening; never switches project weights."""
import json,hashlib,time
from pathlib import Path
from collections import defaultdict
import torch
from transformers import AutoTokenizer,AutoModelForCausalLM,GenerationConfig,set_seed
from huggingface_hub import hf_hub_download
from aaip.data.targeted_skills import records,score
from aaip.data.epistemic_dataset_builder import build_synthetic_direct_answer_rows
from aaip.tools.contracts import get_compact_tool_schemas

MODEL='Qwen/Qwen3-0.6B'
REVISION='c1899de289a04d12100db370d81485cdf75e47ca'

def main():
 set_seed(42);torch.set_num_threads(4);torch.set_num_interop_threads(1);assert not torch.cuda.is_available()
 out=Path('public_reports/replacement-probe');out.mkdir(parents=True,exist_ok=True)
 save=lambda n,o:(out/(n+'.json')).write_text(json.dumps(o,ensure_ascii=False,indent=2)+'\n')
 plan=json.loads(Path('experiments/targeted_comparison_v1/plan.json').read_text());ids=set(plan['retention_ids'])
 ret=[r for r in build_synthetic_direct_answer_rows(repeats=4) if r['id'] in ids];assert len(ret)==6
 checks=[r for r in records() if r['split']=='dev']+[{'split':'retention','family':'retention_direct','row':r,'evaluation':{'kind':'exact','text':r['messages'][-1]['content']}} for r in ret]
 tok=AutoTokenizer.from_pretrained(MODEL,revision=REVISION);model=AutoModelForCausalLM.from_pretrained(MODEL,revision=REVISION,dtype=torch.float32,attn_implementation='eager');model.requires_grad_(False);model.eval()
 cfg=GenerationConfig(do_sample=False,num_beams=1,use_cache=True,max_new_tokens=128,repetition_penalty=1.,bos_token_id=tok.bos_token_id,eos_token_id=tok.eos_token_id,pad_token_id=tok.pad_token_id)
 save('provenance',{'model':MODEL,'revision':REVISION,'training_updates':0,'production_model_changed':False,'cpu_only':True,'mode':'enable_thinking=False','generation':cfg.to_dict(),'caveat':'Same task messages, schemas, cap and greedy mode, but native tokenizer/template differ. Not a trained replacement or ARMv7 execution test.'})
 rs=[];versions=[x._version for x in model.parameters()];start=time.monotonic()
 for row in checks:
  inp=tok.apply_chat_template(row['row']['messages'][:-1],tools=get_compact_tool_schemas(include_ask_user=True),enable_thinking=False,tokenize=True,add_generation_prompt=True,return_tensors='pt')
  with torch.inference_mode():g=model.generate(inp,attention_mask=torch.ones_like(inp),generation_config=cfg,use_model_defaults=False)
  new=g[0,inp.shape[1]:];text=tok.decode(new,skip_special_tokens=True).strip();r={'id':row['row']['id'],'split':row['split'],'family':row['family'],'output':text,'tokens':len(new),'cap_hit':len(new)>=128,'input_sha256':hashlib.sha256(json.dumps(inp.tolist(),separators=(',',':')).encode()).hexdigest(),**score(row,text,len(new)>=128)};rs.append(r);save('progress',rs);print('REPLACEMENT',r['id'],r['passed'],flush=True)
 assert versions==[x._version for x in model.parameters()]
 summary=defaultdict(lambda:{'total':0,'passed':0})
 for r in rs:
  for k in [r['split'],r['split']+'/'+r['family']]:summary[k]['total']+=1;summary[k]['passed']+=int(r['passed'])
 path=hf_hub_download(MODEL,'model.safetensors',revision=REVISION);h=hashlib.sha256()
 with open(path,'rb') as f:
  for b in iter(lambda:f.read(8*1024*1024),b''):h.update(b)
 save('report',{'records':rs,'summary':dict(summary),'generations':len(rs),'training_updates':0,'weights_unchanged':True,'weights_sha256':h.hexdigest(),'seconds':time.monotonic()-start,'release_approved':False})
 print('REPLACEMENT_COMPLETE',dict(summary),flush=True)
if __name__=='__main__':main()
