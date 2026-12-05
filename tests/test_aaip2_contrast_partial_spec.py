import sys,copy,ast
from pathlib import Path
import pytest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from aaip2_contrast_partial_spec import spec,assert_alignment

def test_partial_inventory_and_inference_only():
 d=spec();assert {k:len(v) for k,v in d.items()}=={'main':54,'legacy':24,'previous':24,'retention':32,'aux':48};assert sum(len(v) for k,v in d.items() if k!='retention')+64==214
 tree=ast.parse((Path(__file__).resolve().parents[1]/'scripts/aaip2_contrast_partial_eval.py').read_text());calls=[n.func.attr for n in ast.walk(tree) if isinstance(n,ast.Call) and isinstance(n.func,ast.Attribute)]
 assert not {'backward','step','AdamW','train','save_pretrained'}&set(calls)

def test_alignment_rejects_order_or_tool_context_changes():
 b={'records':[{'item':{'id':'one'},'tools':'no_tools'},{'item':{'id':'two'},'tools':'with_tools'}]};assert_alignment(b,copy.deepcopy(b),True)
 a=copy.deepcopy(b);a['records'].reverse()
 with pytest.raises(AssertionError):assert_alignment(b,a,True)
 a=copy.deepcopy(b);a['records'][0]['tools']='with_tools'
 with pytest.raises(AssertionError):assert_alignment(b,a,True)
