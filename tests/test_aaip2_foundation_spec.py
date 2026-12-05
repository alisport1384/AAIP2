import sys,json,ast
from pathlib import Path
from collections import Counter
import pytest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from aaip2_foundation_spec import items,score_output,summarize,transitions

def test_foundation_inventory_and_no_training():
 rows=items();assert len(rows)==60 and len({r['id'] for r in rows})==60;assert Counter(x['kind'] for x in rows)=={'route':24,'control':12,'literal':24};assert Counter(x['language'] for x in rows)=={'fa':30,'en':30}
 tree=ast.parse((Path(__file__).resolve().parents[1]/'scripts/aaip2_foundation_audit.py').read_text());calls=[x.func.attr for x in ast.walk(tree) if isinstance(x,ast.Call) and isinstance(x.func,ast.Attribute)];assert not {'backward','step','AdamW','train','save_pretrained'}&set(calls)

def test_foundation_scores_semantics_not_schema_and_respects_cap():
 r=items()[0];q=' '.join(r['query_aliases'][0]);text='<tool_call>\n'+json.dumps({'name':'web_search','arguments':{'query':q,'engine_group':r['engine']}})+'\n</tool_call>'
 assert score_output(r,text,False)['passed'];assert not score_output(r,text,True)['passed'];assert not score_output(r,text.replace(r['engine'],'code' if r['engine']!='code' else 'arxiv'),False)['passed']
 lit=next(x for x in items() if x['kind']=='literal');assert score_output(lit,lit['expected'],False)['passed'];assert not score_output(lit,lit['expected']+' extra',False)['passed']
 a=[{'item':x,'passed':True} for x in items()];b=[dict(x,passed=False) for x in a];assert sum(map(len,transitions(a,b)['lost'].values()))==60
 b.reverse()
 with pytest.raises(AssertionError):transitions(a,b)
