import sys,json
from pathlib import Path
from collections import Counter
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from aaip2_semantic_joint_data import build,plan,TOPICS,HELD
from aaip2_semantic_data import ENGINES

def test_joint_data_and_no_leakage():
 d=build();assert {k:len(v) for k,v in d.items()}=={'route':96,'extract':96,'intent':96,'direct':24,'echo':32,'held':24,'auxheld':48}
 train=sum((d[k] for k in ['route','extract','intent','direct','echo']),[]);qs={r['q'] for r in train};assert len(qs)==len(train)
 assert not qs&{r['q'] for r in d['held']+d['auxheld']}
 assert not {x[0] for x in TOPICS}&{x[0] for x in HELD}
 golden={json.loads(l)['prompt'] for l in (Path(__file__).resolve().parents[1]/'eval/golden_eval_250.jsonl').read_text().splitlines()};assert not qs&golden
 for r,x,i in zip(d['route'],d['extract'],d['intent']):
  obj=json.loads(r['messages'][-1]['content'].split('\n')[1]);assert x['expected'] in r['q'];assert obj['arguments']=={'query':x['expected'],'engine_group':i['expected']};assert i['expected']==r['engine']
 for topic in TOPICS:
  for lang in ['fa','en']:assert Counter(r['engine'] for r in d['route'] if r['topic_group']==topic[0] and r['language']==lang)==Counter(ENGINES)

def test_joint_plan_full_coverage():
 d=build();p=plan();assert p==plan() and len(p)==48
 for k,n,repeats in [('route',4,2),('extract',2,1),('intent',2,1),('direct',2,4),('echo',2,3)]:
  c=Counter(i for b in p for i in b[k]);assert len(c)==len(d[k]) and set(c.values())=={repeats}
  assert all(len(b[k])==n for b in p)
