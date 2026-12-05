"""Regression gates for the confirmed audit findings."""
import json
import subprocess
import sys
import pytest
from aaip.data.epistemic_dataset_builder import (
 _load_persian_replay, build_epistemic_phase5_datasets, validate_epistemic_row,
)

def example(i,language='fa'):
 return {'language':language,'messages':[{'role':'user','content':f'پرسش {i}'},{'role':'assistant','content':f'پاسخ فارسی {i}'}]}

def test_external_cap_dedup_language_and_audit(tmp_path):
 f=tmp_path/'external.jsonl';rows=[example(i) for i in range(125)]+[example(0),example(999,'en')]
 f.write_text('\n'.join(json.dumps(r) for r in rows));stats={}
 selected=_load_persian_replay(tmp_path/'no-seeds',f,audit=stats)
 assert len(selected)==120
 assert len({json.dumps(r['messages']) for r in selected})==120
 assert stats['dropped_non_fa_or_unknown_metadata']==1
 assert stats['eligible_unique']==125 and len(stats['external_sha256'])==64
 assert all('999' not in r['messages'][1]['content'] for r in selected)

def test_missing_external_path_fails(tmp_path):
 with pytest.raises(FileNotFoundError):_load_persian_replay(tmp_path/'no-seeds',tmp_path/'missing')

def test_all_ineligible_external_fails(tmp_path):
 f=tmp_path/'external';f.write_text(json.dumps(example(0,'en')))
 with pytest.raises(ValueError):_load_persian_replay(tmp_path/'no-seeds',f)

def test_array_request_rejects_object_and_accepts_array():
 row={'bucket':'synthetic_direct_answer','messages':[{'role':'user','content':'به آرایهٔ JSON تبدیل کن'},{'role':'assistant','content':'{"items": ["الف"]}'}]}
 assert any('array' in e for e in validate_epistemic_row(row))
 row['messages'][1]['content']='["الف"]'
 assert validate_epistemic_row(row)==[]

def test_build_targets_and_independent_dpo_val(tmp_path):
 report=build_epistemic_phase5_datasets(output_dir=tmp_path,epistemic_repeat=1)
 read=lambda n:[json.loads(l) for l in (tmp_path/n).read_text().splitlines()]
 tr=read('core_sft_train.jsonl')
 arrays=[r for r in tr if 'آرایهٔ JSON' in r['messages'][1]['content']]
 assert len(arrays)==12 and all(isinstance(json.loads(r['messages'][-1]['content']),list) for r in arrays)
 dpo=read('adversarial_dpo_pairs.jsonl');val=read('adversarial_sft_val.jsonl')
 assert len(dpo)==14 and report['adversarial_dpo_val_count']==2
 assert not {json.dumps(d['prompt'],sort_keys=True) for d in dpo}&{json.dumps(r['messages'][:-1],sort_keys=True) for r in val}
 bad=[r for r in tr if 'shapes not aligned' in r['messages'][1]['content']]
 assert len(bad)==2
 call=json.loads(bad[0]['messages'][-1]['content'].split('<tool_call>')[1].split('</tool_call>')[0])
 # Execute this known fixed, safe target only; never execute arbitrary dataset commands.
 command='import numpy as np; np.dot(np.zeros((3,2)), np.zeros((3,2)))'
 assert call['arguments']['command']=='python3 -c "'+command+'"'
 pytest.importorskip('numpy')
 result=subprocess.run([sys.executable,'-c',command],capture_output=True,text=True)
 assert result.returncode!=0 and 'ValueError' in result.stderr and 'not aligned' in result.stderr

def test_continuation_requires_verified_replay_before_model_import(monkeypatch,tmp_path):
 import importlib.util
 from pathlib import Path
 spec=importlib.util.spec_from_file_location('repaired_runner',Path(__file__).resolve().parents[1]/'scripts/aaip2_run.py')
 mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
 monkeypatch.delenv('AAIP2_PERSIAN_REPLAY',raising=False)
 monkeypatch.delenv('AAIP2_PERSIAN_REPLAY_SHA256',raising=False)
 with pytest.raises(RuntimeError,match='explicitly'):mod.prepare(tmp_path,None)
 f=tmp_path/'replay';f.write_text('verified')
 monkeypatch.setenv('AAIP2_PERSIAN_REPLAY',str(f));monkeypatch.setenv('AAIP2_PERSIAN_REPLAY_SHA256','wrong')
 with pytest.raises(RuntimeError,match='checksum'):mod.required_replay()
 import hashlib
 monkeypatch.setenv('AAIP2_PERSIAN_REPLAY_SHA256',hashlib.sha256(f.read_bytes()).hexdigest())
 assert mod.required_replay()==f
