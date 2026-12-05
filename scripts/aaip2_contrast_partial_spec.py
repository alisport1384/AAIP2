"""Exact evaluation replay of source-contrast protocol; no new training data."""
from aaip2_source_contrast_data import build,pair_metrics
from aaip2_native_query_data import build as native_data
from aaip2_semantic_joint_data import build as joint_data
from aaip2_retention_data import build as retention_data
from aaip2_bilingual_items import tests
from aaip2_retention_plan import retention_gates

def spec():
 data=build();probe=[r for r in data['route'] if r['id'].startswith('sc-v1-hand-')]+[r for r in data['direct'] if '-sum-14' in r['id'] or '-json-Roya' in r['id'] or '-word-happy' in r['id']]
 return {'main':probe+data['held']+[dict(r,slice='controls') for r in tests() if 'engine' not in r],'legacy':native_data()[2],'previous':joint_data()['held'],'retention':retention_data()[1],'aux':data['auxheld']}

def assert_alignment(before,after,retention=False):
 assert len(before['records'])==len(after['records'])
 for b,a in zip(before['records'],after['records']):
  assert b['item']==a['item']
  if retention:assert b['tools']==a['tools']

def assess(before,after,rb,ra,legacy,previous,aa):
 assert_alignment(before,after);assert_alignment(rb,ra,True)
 a=after['slice_metrics'];lost=[b['item']['id'] for b,c in zip(before['records'],after['records']) if b['item']['slice']=='controls' and b['passed'] and not c['passed']]
 gates={'train_route':a['train_route']['passed']>=10 and a['train_route']['fa_passed']>=5,'train_direct':a['train_direct']['passed']>=5,'held_route':a['held_route']['passed']>=18 and a['held_route']['fa_passed']>=9 and a['held_route']['en_passed']>=9,'controls':not lost and a['controls']['passed']>=before['slice_metrics']['controls']['passed']}
 rg,lost_ret=retention_gates(rb,ra);gates.update(rg);gates['auxiliary_semantic']=all(v['exact']>=9 for v in aa['slices'].values())
 for name,result in [('legacy_route',legacy),('previous_joint_route',previous)]:
  v=result['slice_metrics']['held_route'];gates[name]=v['passed']>=18 and v['fa_passed']>=9 and v['en_passed']>=9
 pairs=pair_metrics(after);gates['counterfactual_pairs']=pairs['both_correct']>=9
 return gates,lost,lost_ret,pairs
