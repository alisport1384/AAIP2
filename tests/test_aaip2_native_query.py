import sys,json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from aaip2_native_query_data import build
from aaip2_balanced_data import build as old

def test_only_24_fa_query_values_change():
 a,d,h=old();b,e,i=build();assert d==e and h==i
 changed=0
 for x,y in zip(a,b):
  if x==y:assert x['language']=='en';continue
  assert x['language']=='fa';changed+=1
  xx=json.loads(x['messages'][-1]['content'].split('\n')[1]);yy=json.loads(y['messages'][-1]['content'].split('\n')[1]);assert yy['arguments']['query']==' '.join(x['query_aliases'][1]);yy['arguments']['query']=xx['arguments']['query'];assert xx==yy
  xx=dict(x);yy=dict(y);xx.pop('messages');yy.pop('messages');assert xx==yy
  assert x['messages'][:-1]==y['messages'][:-1]
 assert changed==24
