import importlib.util,json,sys,re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('semantic_data',ROOT/'scripts/aaip2_semantic_data.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
from aaip.tools.contracts import validate_tool_call_arguments

def test_disjoint_balanced_and_valid():
 train,control=m.build();assert len(train)==len(control)==24
 assert not {r['q'] for r in train}&{r['q'] for r in control}
 assert not {r['topic_group'] for r in train}&{r['topic_group'] for r in control}
 for rows in [train,control]:
  assert len({r['q'] for r in rows})==24
  for lang in ['fa','en']:
   for e in m.ENGINES:assert sum(r['language']==lang and r['engine']==e for r in rows)==2
 for r in train:
  c=json.loads(r['messages'][-1]['content'].split('<tool_call>')[1].split('</tool_call>')[0]);assert validate_tool_call_arguments(c['name'],c['arguments'])[0]

def test_frozen_data_matches_builder_and_excludes_golden():
 train,control=m.build();root=ROOT/'experiments/semantic_route_v1'
 assert train==[json.loads(l) for l in (root/'train.jsonl').read_text().splitlines()]
 assert control==json.loads((root/'controls.json').read_text())
 golden={json.loads(l)['prompt'] for l in (ROOT/'eval/golden_eval_250.jsonl').read_text().splitlines()}
 assert not {r['q'] for r in train+control}&golden
 for r in train+control:
  for e in m.ENGINES:assert not re.search(r'(?<![a-zA-Z_])'+e+r'(?![a-zA-Z_])',r['q'],re.I)

def test_semantic_gate_refutes_aggregate_only_and_forgetting():
 import ast,copy
 tree=ast.parse((ROOT/'scripts/aaip2_semantic_pilot.py').read_text())
 node=next(n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name=='gate');ns={}
 exec(compile(ast.Module(body=[node],type_ignores=[]),'gate','exec'),ns);gate=ns['gate']
 before={'dev':{'counts':{'fa':2,'en':4,'routing':1}},'control':{'counts':{'routing':0}}}
 after={'dev':copy.deepcopy(before['dev']),'control':{'counts':{'routing':12,'fa':6,'en':6},'full_contrast_groups':1}}
 assert gate(before,after)
 bad=copy.deepcopy(after);bad['control']['full_contrast_groups']=0;assert not gate(before,bad)
 bad=copy.deepcopy(after);bad['dev']['counts']['en']=3;assert not gate(before,bad)
 bad=copy.deepcopy(after);bad['control']['counts']['fa']=3;assert not gate(before,bad)
