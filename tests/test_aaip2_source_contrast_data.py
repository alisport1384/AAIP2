import sys,json,re
from pathlib import Path
from collections import Counter,defaultdict
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from aaip2_source_contrast_data import build,plan,contrasts,pair_metrics

def test_source_counterfactuals_and_splits():
 d=build();assert {k:len(v) for k,v in d.items()}=={'route':192,'extract':96,'intent':96,'direct':24,'echo':32,'held':24,'auxheld':48}
 for split in ['train','held']:
  rows=contrasts(split);groups=defaultdict(list)
  for r in rows:
   groups[r['pair_group']].append(r)
   if r['language']=='en':assert len(re.findall(r'\bnot\b',r['q'],flags=re.I))<=1
  for pair in groups.values():
   assert len(pair)==2;a,b=pair;assert a['engine']==b['rejected_engine'] and b['engine']==a['rejected_engine'];assert a['query_aliases']==b['query_aliases']
   assert Counter(re.findall(r'\w+',a['q']))==Counter(re.findall(r'\w+',b['q']))
 train=sum((d[k] for k in ['route','extract','intent','direct','echo']),[]);qs={r['q'] for r in train};assert len(qs)==len(train)==440
 assert not qs&{r['q'] for r in d['held']+d['auxheld']}
 golden={json.loads(l)['prompt'] for l in (Path(__file__).resolve().parents[1]/'eval/golden_eval_250.jsonl').read_text().splitlines()};assert not qs&golden
 for r in d['route']:
  obj=json.loads(r['messages'][-1]['content'].split('\n')[1]);assert obj['arguments']['engine_group']==r['engine']

def test_source_plan_budget_and_joint_pairs():
 p=plan();d=build();assert p==plan() and len(p)==48
 for k,n in [('route',6),('extract',2),('intent',2),('direct',1),('echo',1)]:
  c=Counter(i for b in p for i in b[k]);assert len(c)==len(d[k]);assert sum(c.values())==48*n;assert all(len(b[k])==n for b in p)
 fake={'records':[{'item':r,'passed':i%2==0} for i,r in enumerate(d['held'])]};assert pair_metrics(fake)['both_correct']==0
 for x in fake['records']:x['passed']=True
 assert pair_metrics(fake)['both_correct']==12


def test_pair_metrics_ignores_training_probe_in_full_main_result():
 d=build();rows=d['held'];training=[r for r in d['route'] if r['id'].startswith('sc-v1-hand-')]
 mixed={'records':[{'item':r,'passed':True} for r in training]+[{'item':r,'passed':False} for r in rows]}
 assert pair_metrics(mixed)['total']==12 and pair_metrics(mixed)['both_correct']==0
