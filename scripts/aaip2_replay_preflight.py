"""Validate replay plan on real private source data; no model loading/training."""
import json
from pathlib import Path
from transformers import AutoTokenizer
import aaip2_run as p
from aaip.training.durable import DraftStore
from aaip.training.loss_masking import build_masked_example
from aaip.tools.contracts import get_compact_tool_schemas
from aaip2_replay_plan import build
from aaip2_prompt_probe import PROBES

def main():
 root=p.WORK/'replay-preflight';root.mkdir(parents=True,exist_ok=True)
 DraftStore('468938755').restore_directory('data.tar',root)
 DraftStore('469261493').restore_directory('bilingual-pilot-evidence.tar',root/'old')
 load=lambda file:[json.loads(l) for l in file.read_text().splitlines() if l.strip()]
 old=root/'old/evidence';forbidden={x['q'] for x in json.loads((old/'heldout.json').read_text())}|{x['prompt'] for x in load(p.ROOT/'eval/golden_eval_250.jsonl')}|{q for item in PROBES for q in [item['fa'],item['en']]}
 rows,report=build(load(root/'data/core_sft_train.jsonl'),load(old/'train.jsonl'),forbidden)
 tok=AutoTokenizer.from_pretrained('Qwen/Qwen2.5-0.5B-Instruct',revision=p.MODEL_REVISION);tools=get_compact_tool_schemas(include_ask_user=False)
 stats={'rows':len(rows),'over_1600':[],'supervised_tokens_by_role':dict(new=0,replay=0),'total_tokens_by_role':dict(new=0,replay=0),'max_length':0}
 for row in rows:
  f=build_masked_example(row['messages'],tok,tools=tools,max_length=100000,verify_against_template=True)
  if f is None:raise RuntimeError('unusable training row')
  role=row['replay_role'];stats['supervised_tokens_by_role'][role]+=f['supervised_tokens'];stats['total_tokens_by_role'][role]+=f['num_tokens'];stats['max_length']=max(stats['max_length'],f['num_tokens'])
  if f['num_tokens']>1600:stats['over_1600'].append(row['id'])
 total_supervised=sum(stats['supervised_tokens_by_role'].values())
 stats['supervised_token_fraction_by_role']={k:v/total_supervised for k,v in stats['supervised_tokens_by_role'].items()}
 report['tokenization']=stats;report['max_context_tokens']=1600;report['objective_review_required']=True;report['training_started']=False
 public=p.ROOT/'public_reports';public.mkdir(exist_ok=True);(public/'replay-preflight.json').write_text(json.dumps(report,indent=2))
 print('REPLAY_PREFLIGHT',json.dumps(report),flush=True)
 if stats['over_1600']:raise SystemExit('BLOCKED: candidate contains overlength rows, none silently dropped')
if __name__=='__main__':main()
