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
 from aaip2_component_spec import items,score,summarize
 from aaip2_semantic_data import SYSTEM
 from aaip.tools.contracts import get_compact_tool_schemas
 store=DraftStore(os.environ['AUDIT_RELEASE_ID']);assert store.release_id!='468938755';work=p.WORK/'component';work.mkdir(parents=True,exist_ok=True);out=p.ROOT/'public_reports/component';out.mkdir(parents=True,exist_ok=True)
 def save(name,obj):(out/(name+'.json')).write_text(json.dumps(obj,ensure_ascii=False,indent=2))
 DraftStore('468938755').restore_directory('merged-fp16.tar',work);model=AutoModelForCausalLM.from_pretrained(str(work/'merged_fp16'),dtype=torch.float32,attn_implementation='eager');model.requires_grad_(False);model.eval();versions=[x._version for x in model.parameters()]
 tok=AutoTokenizer.from_pretrained('Qwen/Qwen2.5-0.5B-Instruct',revision=p.MODEL_REVISION);rows=items();save('items',rows);records=[];start=time.monotonic()
 save('provenance',{'source_draft':468938755,'source_archive':'merged-fp16.tar','weights_sha256':sha256(work/'merged_fp16/model.safetensors'),'tokenizer_revision':p.MODEL_REVISION,'system':SYSTEM,'training_updates':0,'caveat':'component prompts differ; success is not product routing success; supplied topic is oracle diagnostic only'})
 for row in rows:
  kw={'tools':get_compact_tool_schemas(include_ask_user=False)} if row['tools'] else {};ids=tok.apply_chat_template([{'role':'system','content':SYSTEM},{'role':'user','content':row['q']}],tokenize=True,add_generation_prompt=True,return_tensors='pt',**kw)
  cfg=GenerationConfig(do_sample=False,num_beams=1,use_cache=True,max_new_tokens=row['cap'],bos_token_id=tok.bos_token_id,eos_token_id=tok.eos_token_id,pad_token_id=tok.pad_token_id,repetition_penalty=1.0)
  with torch.inference_mode():g=model.generate(ids,attention_mask=torch.ones_like(ids),generation_config=cfg,use_model_defaults=False)
  new=g[0,ids.shape[1]:];text=tok.decode(new,skip_special_tokens=True).strip();rec={'item':row,'output':text,'new_tokens':len(new),'input_tokens':ids.shape[1],'input_sha256':hashlib.sha256(json.dumps(ids.tolist(),separators=(',',':')).encode()).hexdigest(),**score(row,text,len(new)>=row['cap'])};records.append(rec);save('raw',{'records':records,'summary':summarize(records)});print('COMPONENT',row['id'],rec['passed'],len(new),flush=True)
  if len(records) in [52,76]:store.upload_directory(out,'component-progress-'+str(len(records))+'.tar')
 assert versions==[x._version for x in model.parameters()] and all(x.grad is None and not x.requires_grad for x in model.parameters())
 report={'records':records,'summary':summarize(records),'weights_unchanged':True,'training_updates':0,'generations':76,'seconds':time.monotonic()-start,'release_approved':False,'scope':'development component probes only, no replacement router'};save('report',report);store.upload_directory(out,'component-evidence.tar');print('COMPONENT_COMPLETE',flush=True)
if __name__=='__main__':main()
