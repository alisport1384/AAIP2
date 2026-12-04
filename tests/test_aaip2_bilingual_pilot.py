import importlib.util,sys,json
from pathlib import Path
root=Path(__file__).resolve().parents[1];sys.path.insert(0,str(root/'scripts'))
spec=importlib.util.spec_from_file_location('pilot',root/'scripts/aaip2_bilingual_pilot.py');mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
def test_pilot_data_excludes_heldout_and_golden_and_old_probes():
 rows=mod.make_data();items=mod.tests();prompts={r['messages'][1]['content'] for r in rows}
 assert len(rows)==76
 assert len(items)==20
 assert not prompts.intersection(i['q'] for i in items)
 golden={json.loads(l)['prompt'] for l in (root/'eval/golden_eval_250.jsonl').read_text().splitlines()}
 assert not prompts.intersection(golden)
 from aaip2_prompt_probe import PROBES
 assert not prompts.intersection(p['fa'] for p in PROBES)
 assert not prompts.intersection(p['en'] for p in PROBES)
 assert sum(r['language']=='fa' for r in rows)==sum(r['language']=='en' for r in rows)
