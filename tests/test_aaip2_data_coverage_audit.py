"""Counterexamples documenting intake behavior; not a production fix."""
import json
from aaip.data.epistemic_dataset_builder import _load_persian_replay

def test_external_replay_is_capped_and_language_overwritten(tmp_path):
 f=tmp_path/'external.jsonl'
 f.write_text('\n'.join(json.dumps({'language':'en','messages':[{'role':'user','content':f'Question {i}'},{'role':'assistant','content':'An English answer.'}]}) for i in range(125)))
 rows=_load_persian_replay(tmp_path/'no-seeds',f)
 assert len(rows)==120
 assert {r['language'] for r in rows}=={'fa'}

def test_missing_external_path_does_not_fail(tmp_path):
 assert _load_persian_replay(tmp_path/'no-seeds',tmp_path/'missing-external')==[]
