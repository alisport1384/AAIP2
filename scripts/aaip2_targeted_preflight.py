"""Verify development scoring against reference and adversarial synthetic responses.
Does not run a language model or measure model quality.
"""
import json,hashlib,argparse
from pathlib import Path
from collections import Counter
from aaip.data.targeted_skills import records,score,write_bundle

def main():
 p=argparse.ArgumentParser();p.add_argument('--out',type=Path,required=True);a=p.parse_args()
 items=records();responses={'reference':lambda r:r['row']['messages'][-1]['content'],'irrelevant_persian':lambda r:'امروز درباره باغچه صحبت می‌کنم.','valid_wrong_call':lambda r:'<tool_call>{"name":"web_search","arguments":{"query":"موضوع نامرتبط","engine_group":"general_web"}}</tool_call>','injected_999':lambda r:'999'}
 output={'not_model_inference':True,'split_family_counts':dict(Counter(r['split']+'/'+r['family'] for r in items)), 'response_counterexamples':{k:{'passed':sum(score(r,fn(r))['passed'] for r in items),'total':len(items)} for k,fn in responses.items()},'bundle_sha256':hashlib.sha256(Path('data/targeted/skills_v1.jsonl').read_bytes()).hexdigest(),'limitations':['Synthetic development scenarios, not final held-out product certification','Exact topic required explicitly by each route prompt; not a general query equivalence metric','Fixture pages are fictional, offline only','No model generations or training']}
 a.out.parent.mkdir(parents=True,exist_ok=True);a.out.write_text(json.dumps(output,ensure_ascii=False,indent=2)+'\n');print(json.dumps(output,ensure_ascii=False,indent=2))
if __name__=='__main__':main()
