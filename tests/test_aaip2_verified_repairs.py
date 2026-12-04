"""Executable counterexamples, not string-presence assertions."""
from pathlib import Path
import importlib.util
import io
import json
import sys
import tarfile
from unittest.mock import patch
import pytest

from aaip.eval.golden_250_runner import score_single_golden_item, evaluate_golden_250_predictions
from aaip.eval.golden_eval_250 import load_golden_eval_250


def pipeline():
    spec = importlib.util.spec_from_file_location('tested_cpu_pipeline', Path('scripts/aaip_cpu_full_pipeline.py'))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


@pytest.mark.parametrize('pid',['g250-mb-01','g250-mb-02','g250-mb-07'])
def test_wrong_valid_tool_is_rejected(pid):
    item = next(x for x in load_golden_eval_250() if x['id']==pid)
    out='<tool_call>{"name":"kb_list_categories","arguments":{}}</tool_call>'
    assert not score_single_golden_item(item,out)['overall_passed']


def test_wrong_engine_rejected_despite_valid_json():
    item=next(x for x in load_golden_eval_250() if x['id']=='g250-mb-01')
    out='<tool_call>{"name":"web_search","arguments":{"query":"papers","engine_group":"general_web"}}</tool_call>'
    assert not score_single_golden_item(item,out)['bucket_passed']


@pytest.mark.parametrize('pid,out', [('g250-sd-06','Au'),('g250-sd-43','{"a":1,"b":[2,3]}')])
def test_correct_latin_or_json_answer_is_not_penalized_for_no_persian(pid,out):
    item=next(x for x in load_golden_eval_250() if x['id']==pid)
    assert score_single_golden_item(item,out)['overall_passed']


def test_constant_nonsense_cannot_be_certified():
    items=load_golden_eval_250()
    wrong='<tool_call>{"name":"kb_list_categories","arguments":{}}</tool_call>'
    predictions={i['id']:('سلام! خوش آمدید' if i['bucket']=='simple_direct_guard' else wrong) for i in items}
    result=evaluate_golden_250_predictions(items,predictions)
    assert result['certified_on_full_250']
    assert not result['approved_for_release']
    assert result['metrics']['tool_routing_rate'] < 0.75


def test_subset_can_pass_diagnostic_but_not_release():
    item=next(x for x in load_golden_eval_250() if x['id']=='g250-mb-01')
    good='<tool_call>{"name":"web_search","arguments":{"query":"papers","engine_group":"arxiv"}}</tool_call>'
    result=evaluate_golden_250_predictions([item],{item['id']:good})
    assert result['diagnostic_passed']
    assert not result['approved_for_release']
    assert not result['certified_on_full_250']


def test_cli_options_reach_stage(tmp_path):
    mod=pipeline()
    with patch.object(sys,'argv',['pipeline','--stage','eval','--work-root',str(tmp_path),
        '--ids','g250-mb-01','--no-cache','--out-name','smoke','--enforce-gate','--gate-mode','diagnostic']), \
        patch.object(mod,'preflight'), patch.object(mod,'stage_eval') as call:
        mod.main()
    args=call.call_args.kwargs
    assert args['ids']=='g250-mb-01' and args['no_cache'] is True
    assert args['out_name']=='smoke' and args['enforce_gate'] is True
    assert args['gate_mode']=='diagnostic'


@pytest.mark.parametrize('exit_code,with_report',[(17,False),(17,True),(0,False)])
def test_evaluator_crash_or_missing_report_cannot_be_success(tmp_path,exit_code,with_report):
    mod=pipeline(); paths=mod.work_paths(tmp_path)
    paths['gguf'].mkdir();(paths['gguf']/'aaip-epistemic-core-0.5b-Q4_K_M.gguf').write_bytes(b'test')
    out=tmp_path/'eval_phase6_core_base_smoke';out.mkdir()
    if with_report:(out/'golden_250_report.json').write_text('{"approved_for_release":true}')
    class Process:
        def __init__(self,*a,**kw): pass
        def terminate(self): pass
        def wait(self,**kw): pass
        def kill(self): pass
    with patch.object(mod.subprocess,'Popen',Process),patch.object(mod,'_health'), \
         patch.object(mod,'run',return_value=exit_code) as call:
        with pytest.raises(SystemExit):
            mod.stage_eval(paths,limit=5,buckets='',port=1,stage='phase6_core',use_lora=False,
                           ids='g250-mb-01',no_cache=True,out_name='smoke')
    cmd=call.call_args.args[0]
    assert '--ids' in cmd and '--no-cache' in cmd
    assert not (out/'golden_250_report.json').exists()


def test_archive_path_escape_is_rejected(tmp_path):
    from aaip.training.durable import extract_checked
    archive=tmp_path/'bad.tar'
    with tarfile.open(archive,'w') as tar:
        info=tarfile.TarInfo('../outside');info.size=3;tar.addfile(info,io.BytesIO(b'bad'))
    with pytest.raises(ValueError):extract_checked(archive,tmp_path/'safe')
    assert not (tmp_path/'outside').exists()


def test_checkpoint_without_checksum_is_not_restorable():
    from aaip.training.durable import DraftStore
    store=object.__new__(DraftStore)
    store.assets=lambda:[{'name':n} for n in ['checkpoint-step-0010.tar','checkpoint-step-0010.tar.sha256','checkpoint-step-0020.tar']]
    assert store.latest_checkpoint()==(10,'checkpoint-step-0010.tar')


def test_real_cpu_trainer_exact_optimizer_resume(tmp_path,monkeypatch):
    import torch
    from transformers import Trainer, TrainingArguments, Qwen2Config, Qwen2ForCausalLM, default_data_collator, set_seed
    from peft import LoraConfig,get_peft_model
    from aaip.training.durable import make_durable_callback
    monkeypatch.delenv('AAIP2_RELEASE_ID',raising=False)
    monkeypatch.delenv('AAIP2_STOP_AFTER_STEP',raising=False)
    torch.set_num_threads(1)
    data=[{'input_ids':[1,2,3,4], 'attention_mask':[1]*4,'labels':[-100,-100,3,4]}]*8
    def make(directory):
        set_seed(42)
        model=Qwen2ForCausalLM(Qwen2Config(vocab_size=64,hidden_size=32,intermediate_size=64,
            num_hidden_layers=1,num_attention_heads=2,num_key_value_heads=2,attention_dropout=0))
        model=get_peft_model(model,LoraConfig(r=2,lora_alpha=4,lora_dropout=0,
            target_modules=['q_proj','v_proj'],task_type='CAUSAL_LM'))
        return Trainer(model=model,args=TrainingArguments(output_dir=str(directory),max_steps=4,
            per_device_train_batch_size=1,gradient_accumulation_steps=2,use_cpu=True,
            save_steps=2,report_to='none',seed=42,disable_tqdm=True),
            train_dataset=data,data_collator=default_data_collator)
    full=make(tmp_path/'full');full.train()
    expected={k:v.detach().clone() for k,v in full.model.state_dict().items()}
    del full
    monkeypatch.setenv('AAIP2_STOP_AFTER_STEP','2')
    first=make(tmp_path/'split');first.add_callback(make_durable_callback());first.train()
    assert first.state.global_step==2
    checkpoint=tmp_path/'split/checkpoint-2'
    for name in ['optimizer.pt','scheduler.pt','rng_state.pth','trainer_state.json','aaip2_checkpoint.json']:
        assert (checkpoint/name).exists()
    del first
    monkeypatch.delenv('AAIP2_STOP_AFTER_STEP')
    resumed=make(tmp_path/'split');resumed.add_callback(make_durable_callback())
    resumed.train(resume_from_checkpoint=str(checkpoint))
    assert resumed.state.global_step==4
    for name,value in resumed.model.state_dict().items():
        assert torch.equal(value,expected[name]), f'non-exact resume for {name}'
