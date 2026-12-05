import sys
from pathlib import Path
from collections import Counter
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from aaip2_retention_data import build
from aaip2_instruction_matrix import build as old_matrix
from aaip2_balanced_data import build as old_balanced

def test_retention_splits_and_no_old_probe_reuse():
 a,b=build();assert len(a)==64 and len(b)==32
 assert len({r['q'] for r in a+b})==96
 assert {r['topic_group'] for r in a}.isdisjoint(r['topic_group'] for r in b)
 old=old_matrix()+sum((x for x in old_balanced()),[])
 assert {r['q'] for r in a+b}.isdisjoint(r['q'] for r in old)

def test_gold_is_literal_and_not_a_tool_trace():
 a,b=build()
 assert Counter(r['language'] for r in a)=={'fa':32,'en':32}
 assert Counter(r['task'] for r in a)=={'echo':32,'extract':32}
 for r in a+b:
  assert r['expected'] in r['q'] and '<tool_call>' not in r['q']
 for r in a:assert r['messages'][-1]['content']==r['expected']
