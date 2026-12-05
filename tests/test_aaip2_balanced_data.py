import sys
from pathlib import Path
from collections import Counter
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from aaip2_balanced_data import build,plan

def test_disjoint_balanced_matrix():
 r,d,h=build();assert (len(r),len(d),len(h))==(48,24,24)
 assert len({x['q'] for x in r+d+h})==96
 assert Counter(x['language'] for x in r)=={'en':24,'fa':24}
 assert Counter(x['engine'] for x in r)=={k:8 for k in {x['engine'] for x in r}}
 assert {x['messages'][1]['content'] for x in r+d}.isdisjoint(x['q'] for x in h)

def test_exact_exposure_plan():
 p=plan();assert len(p)==48 and all(len(s['route'])==6 and len(s['direct'])==2 for s in p)
 assert set(Counter(i for s in p for i in s['route']).values())=={6}
 assert set(Counter(i for s in p for i in s['direct']).values())=={4}
