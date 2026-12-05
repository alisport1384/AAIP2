"""Matched foundation audit; evaluation only, no new train data."""
import json
from aaip2_native_query_data import build
from aaip2_bilingual_items import tests
from aaip2_instruction_matrix import build as matrix,score as instruction_score
from aaip2_transfer_data import query_match
from aaip.eval.golden_250_runner import _extract_tool_calls
from aaip.tools.contracts import validate_tool_call_arguments

def items():
 return [dict(r,kind='route',tools=True,cap=192) for r in build()[2]]+[dict(r,kind='control',tools=True,cap=192) for r in tests() if 'engine' not in r]+[dict(r,kind='literal',tools=False,cap=64) for r in matrix()]

def score_output(item,text,cap_hit):
 if item['kind']=='literal':return {'passed':instruction_score(text,item['expected'],cap_hit)['exact'],'calls':[],'valid_web_call':False,'engine_correct':False,'cap_hit':cap_hit}
 cc=_extract_tool_calls(text);valid=[c for c in cc if c.get('name')=='web_search' and validate_tool_call_arguments('web_search',c.get('arguments',{}))[0]];engine=False;ok=False
 if item['kind']=='route':
  engine=any(c['arguments']['engine_group']==item['engine'] for c in valid)
  ok=len(cc)==1 and bool(valid) and cc[0]['arguments']['engine_group']==item['engine'] and query_match(cc[0]['arguments'].get('query',''),item['query_aliases'])
 elif 'json' in item:
  try:ok=json.loads(text)==item['json']
  except ValueError:pass
 else:ok=text.lower().translate(str.maketrans('۰۱۲۳۴۵۶۷۸۹','0123456789'))==item['answer'].lower()
 return {'passed':bool(ok and not cap_hit),'calls':cc,'valid_web_call':bool(valid),'engine_correct':engine,'cap_hit':cap_hit}

def summarize(records):
 out={}
 for r in records:
  x=r['item'];key='/'.join([x['kind'],x['language']]+([x['task']] if x['kind']=='literal' else []));v=out.setdefault(key,{'total':0,'passed':0,'valid':0,'engine_correct':0,'cap_hits':0});v['total']+=1;v['passed']+=int(r['passed']);v['valid']+=int(r['valid_web_call']);v['engine_correct']+=int(r['engine_correct']);v['cap_hits']+=int(r['cap_hit'])
 return out

def transitions(a,b):
 assert len(a)==len(b)==60;lost={};gained={}
 for x,y in zip(a,b):
  assert x['item']==y['item'];key=x['item']['kind'];rid=x['item']['id']
  if x['passed'] and not y['passed']:lost.setdefault(key,[]).append(rid)
  if not x['passed'] and y['passed']:gained.setdefault(key,[]).append(rid)
 return {'lost':lost,'gained':gained}
