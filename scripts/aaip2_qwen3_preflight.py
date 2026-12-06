"""Tokenizer-only native-template audit, no training or weight download."""
import json
from collections import Counter
from pathlib import Path
from transformers import AutoTokenizer
from tokenizers import Tokenizer
from aaip2_qwen3_prepare import WORK,ROOT,MODEL,REV,native_features
from aaip.data.epistemic_dataset_builder import build_epistemic_phase5_datasets
from aaip.data.targeted_skills import records
from aaip.tools.contracts import get_compact_tool_schemas
from aaip.eval.golden_eval_250 import verify_phase0_sha256_locks,detect_golden_eval_leakage,load_golden_eval_250

def main():
 golden=load_golden_eval_250();verify_phase0_sha256_locks();tok=AutoTokenizer.from_pretrained(MODEL,revision=REV);raw=Tokenizer.from_file(str(WORK/'.cache/tokenizer.json'));tools=get_compact_tool_schemas(include_ask_user=True)
 path=WORK/'core-source';build_epistemic_phase5_datasets(output_dir=path,epistemic_repeat=1)
 rows=[json.loads(l) for l in (path/'core_sft_train.jsonl').read_text().splitlines()];rows=[r for r in rows if r['bucket']!='persian_replay']+[r['row'] for r in records() if r['split']=='train'];counts=Counter();dropped=Counter();seen=set();masked=0
 for r in rows:
  messages=[m for m in r['messages'] if m['role']!='system'];k=json.dumps(messages,sort_keys=True,ensure_ascii=False)
  if k in seen:continue
  seen.add(k);f=native_features(messages,tok.chat_template,raw,tools,max_length=2048)
  if f is None:dropped[r['bucket']]+=1;continue
  assert not detect_golden_eval_leakage([r],golden);assert f['input_ids']==tok.apply_chat_template(messages,tools=tools,enable_thinking=False,add_generation_prompt=False,tokenize=True)
  counts[r['bucket']]+=1;masked+=sum(x==-100 for x in f['labels'])
 # Stream all examples, avoiding a second in-memory copy on a 2GiB host.
 fa=0
 for name in ['persian_train','persian_dev']:
  with (WORK/'.cache/curriculum'/(name+'.jsonl')).open() as file:
   for line in file:
    r=json.loads(line);assert r['features']['input_ids']==tok.apply_chat_template(r['messages'],enable_thinking=False,add_generation_prompt=False,tokenize=True);assert not detect_golden_eval_leakage([r],golden);fa+=1
 report={'native_core_rows':sum(counts.values()),'core_buckets':dict(counts),'core_over_2048_dropped':dict(dropped),'masked_core_tokens':masked,'persian_rows_tokenizer_parity_verified':fa,'model_weights_loaded':False,'training_updates':0,'phase0_locks_verified':True,'golden_exact_leaks':0,'caveat':'This verifies representation/masking and exact leakage only; no model training, semantic certification or full Ultimate curriculum claim.'}
 (ROOT/'experiments/qwen3_training_v1/native-preflight.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n');print('PREFLIGHT_COMPLETE',report,flush=True)
if __name__=='__main__':main()
