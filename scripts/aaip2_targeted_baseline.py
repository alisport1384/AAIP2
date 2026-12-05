"""CPU inference only on the immutable project after110 checkpoint; zero updates."""
import json,hashlib,time,os
from pathlib import Path
from collections import defaultdict
import torch
from transformers import AutoTokenizer,AutoModelForCausalLM,GenerationConfig,set_seed
import aaip2_run as project
from aaip.training.durable import DraftStore,sha256
from aaip.data.targeted_skills import records,score
from aaip.tools.contracts import get_compact_tool_schemas

def main():
 set_seed(42);torch.set_num_threads(4);torch.set_num_interop_threads(1)
 assert not torch.cuda.is_available()
 root=project.ROOT;out=root/'public_reports/targeted-baseline';out.mkdir(parents=True,exist_ok=True)
 def save(name,obj):(out/(name+'.json')).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 work=project.WORK/'targeted-baseline';work.mkdir(parents=True,exist_ok=True)
 DraftStore('468938755').restore_directory('merged-fp16.tar',work)
 path=work/'merged_fp16';weight_hash=sha256(path/'model.safetensors')
 tok=AutoTokenizer.from_pretrained('Qwen/Qwen2.5-0.5B-Instruct',revision=project.MODEL_REVISION)
 model=AutoModelForCausalLM.from_pretrained(path,dtype=torch.float32,attn_implementation='eager')
 model.requires_grad_(False);model.eval();versions=[p._version for p in model.parameters()]
 cfg=GenerationConfig(do_sample=False,num_beams=1,use_cache=True,max_new_tokens=128,repetition_penalty=1.0,bos_token_id=tok.bos_token_id,eos_token_id=tok.eos_token_id,pad_token_id=tok.pad_token_id)
 save('provenance',{'source_draft':468938755,'source_archive':'merged-fp16.tar','checkpoint':'project_after110','weights_sha256':weight_hash,'tokenizer_revision':project.MODEL_REVISION,'bundle_sha256':sha256(root/'data/targeted/skills_v1.jsonl'),'generation':cfg.to_dict(),'training_updates':0,'dtype':'float32','cpu_only':True,'caveat':'Not original Phase1 or external personal-project model; development baseline only; supplied tool results are fictional fixtures.'})
 rows=records();answers=[];begin=time.monotonic()
 for row in rows:
  # Last assistant is the reference only, never part of the inference input.
  messages=row['row']['messages'][:-1]
  ids=tok.apply_chat_template(messages,tools=get_compact_tool_schemas(include_ask_user=True),tokenize=True,add_generation_prompt=True,return_tensors='pt')
  start=time.monotonic()
  with torch.inference_mode():generated=model.generate(ids,attention_mask=torch.ones_like(ids),generation_config=cfg,use_model_defaults=False)
  new=generated[0,ids.shape[1]:];text=tok.decode(new,skip_special_tokens=True).strip()
  rec={'id':row['row']['id'],'split':row['split'],'family':row['family'],'output':text,'input_tokens':ids.shape[1],'new_tokens':len(new),'cap_hit':len(new)>=128,'input_sha256':hashlib.sha256(json.dumps(ids.tolist(),separators=(',',':')).encode()).hexdigest(),'seconds':time.monotonic()-start,**score(row,text,len(new)>=128)}
  answers.append(rec);save('progress',{'records':answers,'training_updates':0});print('BASELINE',rec['id'],rec['passed'],rec['new_tokens'],flush=True)
 assert versions==[p._version for p in model.parameters()] and all(p.grad is None and not p.requires_grad for p in model.parameters())
 summary=defaultdict(lambda:{'total':0,'passed':0,'cap_hits':0})
 for r in answers:
  for key in [r['split'],r['split']+'/'+r['family']]:
   summary[key]['total']+=1;summary[key]['passed']+=int(r['passed']);summary[key]['cap_hits']+=int(r['cap_hit'])
 report={'records':answers,'summary':dict(summary),'generations':len(answers),'training_updates':0,'weights_unchanged':sha256(path/'model.safetensors')==weight_hash,'parameter_versions_unchanged':True,'seconds':time.monotonic()-begin,'release_approved':False,'scope':'Train probes are memorization diagnostics; dev is visible development, not final certification.'}
 save('report',report);print('BASELINE_COMPLETE',json.dumps(report['summary']),flush=True)
if __name__=='__main__':main()
