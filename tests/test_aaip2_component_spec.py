from collections import Counter
from aaip2_component_spec import items,score

def test_inventory():
 rows=items();assert len(rows)==76 and len({x['id'] for x in rows})==76
 assert Counter(x['kind'] for x in rows)=={'copy':4,'extract':24,'engine':24,'route':24}
 assert sum(x['language']=='fa' for x in rows)==38
 assert all(x['tools']==(x['kind']=='route') for x in rows)
def test_exact_not_substring_and_cap():
 for x in items():
  if x['kind']=='route':continue
  ans=x['engine'] if x['kind']=='engine' else x['topic']
  assert score(x,ans,False)['passed']
  assert not score(x,'Answer: '+ans,False)['passed']
  assert not score(x,ans,True)['passed']
