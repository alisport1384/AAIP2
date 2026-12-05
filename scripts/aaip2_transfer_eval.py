"""CPU inference only: final guarded adapter vs fixed base. Never train or release."""
import os,json,time,hashlib
from pathlib import Path
import torch
from transformers import AutoModelForCausalLM,AutoTokenizer,set_seed
from peft import PeftModel
import aaip2_run as p
from aaip.training.durable import DraftStore
from aaip2_bilingual_pilot import tests,TOOLS
from aaip2_semantic_data import build
from aaip2_semantic_pilot import evaluate
from aaip2_transfer_data import transfer_rows,query_match

def summarize(result):
 stats={}
 for rec in result['records']:
  item=rec['item'];key=item['slice'];g=stats.setdefault(key,{'total':0,'passed':0,'engine_correct':0,'valid':0,'cap_hits':0,'fa_passed':0,'en_passed':0})
  g['total']+=1;g['passed']+=int(rec['passed']);g['engine_correct']+=int(rec['engine_correct']);g['valid']+=int(rec['valid_web_call']);g['cap_hits']+=int(rec['cap_hit']);g[item['language']+'_passed']+=int(rec['passed'])
 return stats

def score(result):
 for rec in result['records']:
  item=rec['item'];rec['legacy_passed']=rec['passed']
  if 'engine' in item:
   # Exactly one call: multi-engine shotgun answers must not pass.
   calls=rec['calls'];matching=len(calls)==1 and calls[0].get('name')=='web_search' and rec['valid_web_call'] and calls[0].get('arguments',{}).get('engine_group')==item['engine']
   rec['passed']=bool(matching and not rec['cap_hit'] and query_match(calls[0]['arguments'].get('query',''),item['query_aliases']))
 result['slice_metrics']=summarize(result)
 return result

def main():
 set_seed(42);torch.set_num_threads(4);torch.set_num_interop_threads(1);assert not torch.cuda.is_available()
 out=p.ROOT/'public_reports/transfer';out.mkdir(parents=True,exist_ok=True);work=p.WORK/'transfer';work.mkdir(parents=True,exist_ok=True)
 store=DraftStore(os.environ['TRANSFER_RELEASE_ID']);assert store.release_id not in ['468938755','469977771']
 DraftStore('468938755').restore_directory('merged-fp16.tar',work)
 DraftStore('469977771').restore_directory('guarded-microfit-adapter.tar',work)
 seen=[dict(r,slice='seen',query_aliases=[['air','pollution'],['آلودگی','هوا']]) for r in build()[0] if r['topic_group']=='air_pollution' and r['language']=='en'];assert len(seen)==6
 controls=[dict(r,slice='nonrouting') for r in tests() if 'engine' not in r];assert len(controls)==12
 items=seen+transfer_rows()+controls;assert len(items)==54 and len({x['q'] for x in items})==54
 train_prompts={r['q'] for r in seen};assert not train_prompts&{r['q'] for r in items if r['slice']!='seen'}
 (out/'items.json').write_text(json.dumps(items,ensure_ascii=False,indent=2))
 tok=AutoTokenizer.from_pretrained(work/'merged_fp16');model=AutoModelForCausalLM.from_pretrained(work/'merged_fp16',dtype=torch.float32,attn_implementation='eager');model.eval();start=time.monotonic()
 before=score(evaluate(model,tok,items,out,'base-raw'));(out/'base-scored.json').write_text(json.dumps(before,ensure_ascii=False,indent=2));store.upload_directory(out,'transfer-base.tar')
 model=PeftModel.from_pretrained(model,work/'guarded-microfit-adapter',is_trainable=False);model.requires_grad_(False);model.eval()
 after=score(evaluate(model,tok,items,out,'adapter-raw'));(out/'adapter-scored.json').write_text(json.dumps(after,ensure_ascii=False,indent=2))
 a=after['slice_metrics'];lost=[b['item']['id'] for b,c in zip(before['records'],after['records']) if b['item']['slice']=='nonrouting' and b['passed'] and not c['passed']]
 gates={'seen':a['seen']['passed']==6,'new_topic':a['new_topic']['passed']>=18 and a['new_topic']['fa_passed']>=9 and a['new_topic']['en_passed']>=9,'paraphrase':a['paraphrase']['passed']>=9,'no_lost_baseline_controls':not lost}
 report={'before':before,'after':after,'gates':gates,'diagnostic_transfer_passed':all(gates.values()),'lost_baseline_controls':lost,'seconds':time.monotonic()-start,'training_steps':0,'adapter_step':48,'base_release':'468938755','adapter_release':'469977771','release_approved':False}
 (out/'report.json').write_text(json.dumps(report,ensure_ascii=False,indent=2));store.upload_directory(out,'transfer-evidence.tar');print('TRANSFER_COMPLETE',json.dumps(gates),flush=True)
 # This workflow measures diagnostic failure as data, not an execution failure.
if __name__=='__main__':main()
