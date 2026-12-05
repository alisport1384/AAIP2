"""CPU-only comparison: stock, preserved project before110, merged after110."""
import os,json,time,gc,hashlib
import torch
from transformers import AutoModelForCausalLM,AutoTokenizer,GenerationConfig,set_seed
from huggingface_hub import hf_hub_download
import aaip2_run as p
from aaip.training.durable import DraftStore,sha256
from aaip2_semantic_data import SYSTEM
from aaip.tools.contracts import get_compact_tool_schemas
from aaip2_foundation_spec import items,score_output,summarize,transitions

def main():
 set_seed(42);torch.set_num_threads(4);torch.set_num_interop_threads(1);assert not torch.cuda.is_available()
 store=DraftStore(os.environ['AUDIT_RELEASE_ID']);assert store.release_id!='468938755';work=p.WORK/'foundation-audit';work.mkdir(parents=True,exist_ok=True);out=p.ROOT/'public_reports/foundation-audit';out.mkdir(parents=True,exist_ok=True)
 def save(name,obj):(out/(name+'.json')).write_text(json.dumps(obj,ensure_ascii=False,indent=2))
 source=DraftStore('468938755');source.restore_directory('base-hf.tar',work);source.restore_directory('merged-fp16.tar',work)
 pub='Qwen/Qwen2.5-0.5B-Instruct';revision=p.MODEL_REVISION;tok=AutoTokenizer.from_pretrained(pub,revision=revision);rows=items();assert len(rows)==60;tools=get_compact_tool_schemas(include_ask_user=False);inputs=[]
 for row in rows:
  kw={'tools':tools} if row['tools'] else {};ids=tok.apply_chat_template([{'role':'system','content':SYSTEM},{'role':'user','content':row['q']}],tokenize=True,add_generation_prompt=True,return_tensors='pt',**kw);inputs.append(ids)
 input_hash=hashlib.sha256(json.dumps([x.tolist() for x in inputs],separators=(',',':')).encode()).hexdigest();save('items',rows)
 manifest=json.loads((work/'base_hf/aaip2_base_manifest.json').read_text());save('provenance',{'stock_model':pub,'stock_revision':revision,'project_before110_archive':'base-hf.tar','project_after110_archive':'merged-fp16.tar','project_draft':468938755,'source_manifest':manifest,'input_ids_sha256':input_hash,'shared_tokenizer':True,'training_updates':0,'fresh_generations_all_three_models':True,'common_eos':tok.eos_token_id,'common_bos':tok.bos_token_id,'common_pad':tok.pad_token_id,'repetition_penalty':1.0,'use_model_defaults':False,'caveat':'stock BF16 vs preserved F16 project checkpoints cast to fp32; inherited training plus conversion/merge are not individually isolated'})
 results={};start=time.monotonic()
 for label,path in [('stock',pub),('project_before110',str(work/'base_hf')),('project_after110',str(work/'merged_fp16'))]:
  model=AutoModelForCausalLM.from_pretrained(path,**({'revision':revision} if label=='stock' else {}),dtype=torch.float32,attn_implementation='eager');assert model.config.model_type=='qwen2' and model.config.vocab_size>=len(tok);model.requires_grad_(False);model.eval();versions=[x._version for x in model.parameters()];records=[];begin=time.monotonic()
  original_config=model.generation_config.to_dict();save(label+'-original-generation',original_config)
  for row,ids in zip(rows,inputs):
   cfg=GenerationConfig(do_sample=False,num_beams=1,use_cache=True,max_new_tokens=row['cap'],bos_token_id=tok.bos_token_id,eos_token_id=tok.eos_token_id,pad_token_id=tok.pad_token_id,repetition_penalty=1.0)
   with torch.inference_mode():g=model.generate(ids,attention_mask=torch.ones_like(ids),generation_config=cfg,use_model_defaults=False)
   new=g[0,ids.shape[1]:];text=tok.decode(new,skip_special_tokens=True).strip();rec={'item':row,'output':text,'new_tokens':len(new),**score_output(row,text,len(new)>=row['cap'])};records.append(rec);save(label,{'records':records,'slices':summarize(records)});print('FOUNDATION',label,row['id'],rec['passed'],len(new),flush=True)
  assert versions==[x._version for x in model.parameters()] and all(x.grad is None and not x.requires_grad for x in model.parameters())
  weight=hf_hub_download(pub,'model.safetensors',revision=revision) if label=='stock' else str(__import__('pathlib').Path(path)/'model.safetensors')
  results[label]={'records':records,'slices':summarize(records),'weights_unchanged':True,'seconds':time.monotonic()-begin,'weights_file_sha256':sha256(__import__('pathlib').Path(weight))};save(label,results[label]);store.upload_directory(out,f'foundation-{label}.tar');del model;gc.collect()
 report={'results':results,'paired_changes':{'stock_to_project_before110':transitions(results['stock']['records'],results['project_before110']['records']),'project_before110_to_after110':transitions(results['project_before110']['records'],results['project_after110']['records'])},'training_updates':0,'generations':180,'seconds':time.monotonic()-start,'input_ids_sha256':input_hash,'automatic_base_switch':False,'release_approved':False,'scope':'development checks only; same inputs/config, no broad language guarantee or isolated historical cause'};save('report',report);store.upload_directory(out,'foundation-evidence.tar');print('FOUNDATION_COMPLETE',flush=True)
if __name__=='__main__':main()
