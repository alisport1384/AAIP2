import json
from collections import Counter
from aaip.data.targeted_skills import records,score,write_bundle
from aaip.data.epistemic_dataset_builder import validate_epistemic_row,build_epistemic_phase5_datasets

def test_reference_targets_and_irrelevant_answer():
 for r in records():
  assert not validate_epistemic_row(r['row'])
  assert score(r,r['row']['messages'][-1]['content'])['passed']
  assert not score(r,r['row']['messages'][-1]['content'],cap_hit=True)['passed']
  assert not score(r,'امروز در باغچه گل کاشتم.')['passed']

def test_engine_and_topic_are_both_required():
 for r in records():
  if r['evaluation']['kind']!='route':continue
  text=r['row']['messages'][-1]['content']
  assert not score(r,text.replace(r['evaluation']['topic'],'موضوع نامرتبط'))['passed']
  other='code' if r['evaluation']['engine']!='code' else 'arxiv'
  assert not score(r,text.replace('"engine_group": "'+r['evaluation']['engine']+'"','"engine_group": "'+other+'"'))['passed']
  assert not score(r,text+text)['passed']

def test_split_is_disjoint_and_only_correct_partition_is_used(tmp_path):
 bundle=tmp_path/'bundle.jsonl';write_bundle(bundle)
 report=build_epistemic_phase5_datasets(output_dir=tmp_path/'built',epistemic_repeat=1,targeted_data_path=bundle)
 read=lambda n:[json.loads(l) for l in (tmp_path/'built'/n).read_text().splitlines()]
 tr=read('core_sft_train.jsonl');va=read('core_sft_val.jsonl')
 assert {r['id'] for r in tr}.isdisjoint(r['id'] for r in va)
 assert not any(r['id'].startswith('target-dev') for r in tr)
 assert not any(r['id'].startswith('target-train') for r in va)
 assert report['targeted_bundle']['counts']=={'train':18,'dev':18}
 assert report['golden_250_leakage']['passed']
