import sys
from pathlib import Path
from collections import Counter
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from aaip2_retention_plan import plan,retention_gates

def test_locked_exposures():
 p=plan();assert p==plan() and len(p)==24
 for k,n,size,repeat in [('route',6,48,3),('direct',2,24,2),('retention',4,64,None)]:
  c=Counter(i for b in p for i in b[k]);assert len(c)==size and sum(c.values())==24*n
  assert all(len(b[k])==n and all(0<=i<size for i in b[k]) for b in p)
  if repeat:assert set(c.values())=={repeat}
  else:assert set(c.values())=={1,2}

def test_retention_no_aggregate_rescue():
 b={'records':[{'item':{'id':'base-pass'},'exact':True},{'item':{'id':'base-fail'},'exact':False}]}
 a={'records':[{'item':{'id':'base-pass'},'exact':False},{'item':{'id':'base-fail'},'exact':True}],'slices':{'fa/echo':{'exact':6}}}
 g,lost=retention_gates(b,a);assert g['retention_floor'] and not g['retention_no_lost_base'] and lost==['base-pass']
 a['slices']['fa/echo']['exact']=5;assert not retention_gates(b,a)[0]['retention_floor']
