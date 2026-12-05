"""Fixed balanced step48 adapter; 60 inference outputs, zero training."""
import os,json,time
import torch
from transformers import AutoModelForCausalLM,AutoTokenizer,set_seed
from peft import PeftModel
import aaip2_run as p
from aaip.training.durable import DraftStore
from aaip2_balanced_data import build
from aaip2_bilingual_pilot import TOOLS,tests
from aaip2_semantic_pilot import evaluate
from aaip2_transfer_eval import score
from aaip2_query_policy import policy_rows

def main():
 set_seed(42);torch.set_num_threads(4);torch.set_num_interop_threads(1);assert not torch.cuda.is_available()
 work=p.WORK/'query-policy';work.mkdir(parents=True,exist_ok=True);out=p.ROOT/'public_reports/query-policy';out.mkdir(parents=True,exist_ok=True)
 store=DraftStore(os.environ['POLICY_RELEASE_ID']);assert store.release_id not in ['468938755','470008914']
 DraftStore('468938755').restore_directory('merged-fp16.tar',work);old=DraftStore('470008914');old.restore_directory('balanced-step-48.tar',work);old.restore_directory('balanced-evidence.tar',work/'reference')
 reference=json.loads((work/'reference/balanced/report.json').read_text())['after'];refs={x['item']['id']:x for x in reference['records']}
 _,_,held=build();fa=[x for x in held if x['language']=='fa'];en=[x for x in held if x['language']=='en'];controls=[dict(x,slice='controls') for x in tests() if 'engine' not in x]
 items=policy_rows(fa,en,controls);assert len(items)==60;assert len(fa)==len(en)==len(controls)==12
 (out/'items.json').write_text(json.dumps(items,ensure_ascii=False,indent=2))
 tok=AutoTokenizer.from_pretrained(work/'merged_fp16');model=AutoModelForCausalLM.from_pretrained(work/'merged_fp16',dtype=torch.float32,attn_implementation='eager');model=PeftModel.from_pretrained(model,work/'balanced-step-48',is_trainable=False);model.requires_grad_(False);model.eval();start=time.monotonic()
 result=score(evaluate(model,tok,items,out,'policy-raw'));(out/'policy-scored.json').write_text(json.dumps(result,ensure_ascii=False,indent=2))
 check=[x for x in result['records'] if x['item']['slice'] in ['original_fa','english_anchor','controls']];diff=[x['item']['source_id'] for x in check if x['output']!=refs[x['item']['source_id']]['output']]
 m=result['slice_metrics'];gates={'restoration_outputs_identical':not diff,'native_query_full_passes_at_least_9':m['native_fa']['passed']>=9,'native_engine_no_worse_than_original':m['native_fa']['engine_correct']>=m['original_fa']['engine_correct'],'english_anchor_12_of_12':m['english_anchor']['passed']==12,'controls_no_further_regression':all(not refs[x['item']['source_id']]['passed'] or x['passed'] for x in check if x['item']['slice']=='controls')}
 report={'result':result,'gates':gates,'policy_gate_passed':all(gates.values()),'restoration_output_mismatches':diff,'checked_restoration_outputs':len(check),'seconds':time.monotonic()-start,'training_steps':0,'release_approved':False,'known_previous_lost_baseline_controls':['en-sum-42'],'warning':'policy gate does not waive prior arithmetic retention failure; changed FA prompts only, not a production system prompt'}
 (out/'report.json').write_text(json.dumps(report,ensure_ascii=False,indent=2));store.upload_directory(out,'query-policy-evidence.tar');print('POLICY_COMPLETE',json.dumps(gates),flush=True)
if __name__=='__main__':main()
