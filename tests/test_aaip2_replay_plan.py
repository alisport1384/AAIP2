import importlib.util,json
from pathlib import Path
spec=importlib.util.spec_from_file_location('replay_plan',Path(__file__).resolve().parents[1]/'scripts/aaip2_replay_plan.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
def test_canonical_ignores_repetition_ids_but_not_the_actual_answer():
 r={'id':'a','messages':[{'role':'system','content':'policy'},{'role':'user','content':'q'},{'role':'assistant','content':'a'}]}
 assert m.canonical(r)==m.canonical(dict(r,id='copy'))
 assert m.canonical(r)!=m.canonical({'messages':r['messages'][:-1]+[{'role':'assistant','content':'wrong'}]})
def test_calls_parse_both_native_and_tagged_without_execution():
 r={'messages':[{'role':'assistant','content':'<tool_call>{"name":"bash","arguments":{"command":"echo x"}}</tool_call>'},{'role':'assistant','tool_calls':[{'function':{'name':'kb_list_categories','arguments':'{}'}}]}]}
 assert [c['name'] for c in m.calls(r)]==['bash','kb_list_categories']
def test_missing_replay_coverage_fails_closed():
 import pytest
 with pytest.raises(ValueError,match='insufficient web:general_web'):
  m.build([],[],set())
