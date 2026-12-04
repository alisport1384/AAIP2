import importlib.util,json
from pathlib import Path
spec=importlib.util.spec_from_file_location('prompt_probe',Path(__file__).resolve().parents[1]/'scripts/aaip2_prompt_probe.py')
mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)

def test_probe_checker_rejects_wrong_answers_and_engines():
    assert mod.check(mod.PROBES[0],{'content':'۴۳'})
    assert not mod.check(mod.PROBES[0],{'content':'۴۴'})
    assert not mod.check(mod.PROBES[0],{'content':'۴۳','tool_calls':[{'function':{'name':'bash','arguments':'{}'}}]})
    assert mod.check(mod.PROBES[3],{'content':'{"age":7,"name":"Sana"}'})
    assert not mod.check(mod.PROBES[3],{'content':'{"age":"7","name":"Sana"}'})
    assert mod.check(mod.PROBES[4],{'tool_calls':[{'function':{'name':'web_search','arguments':'{"engine_group":"arxiv"}'}}]})
    assert not mod.check(mod.PROBES[4],{'tool_calls':[{'function':{'name':'web_search','arguments':'{"engine_group":"general_web"}'}}]})

def test_new_probe_prompts_do_not_equal_locked_golden_prompts():
    root=Path(__file__).resolve().parents[1]
    golden={json.loads(line)['prompt'] for line in (root/'eval/golden_eval_250.jsonl').read_text().splitlines()}
    assert not golden.intersection(p['fa'] for p in mod.PROBES)
    assert len({p['id'] for p in mod.PROBES})==8
