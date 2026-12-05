"""Post-hoc diagnostics only; never changes original scores or generates answers."""
from collections import Counter
from aaip2_transfer_data import query_match
from aaip.tools.contracts import validate_tool_call_arguments,get_compact_tool_schemas,get_read_only_tools

def route_diagnostics(records):
 out={}
 for lang in ['en','fa']:
  rows=[r for r in records if r['item']['kind']=='route' and r['item']['language']==lang];c=Counter();eng=Counter()
  for r in rows:
   calls=r['calls'];valid=[x for x in calls if x.get('name')=='web_search' and validate_tool_call_arguments('web_search',x.get('arguments',{}))[0]]
   single=len(calls)==1 and len(valid)==1
   q=single and query_match(valid[0]['arguments']['query'],r['item']['query_aliases'])
   e=single and valid[0]['arguments']['engine_group']==r['item']['engine']
   c['total']+=1;c['passed']+=r['passed'];c['single_valid']+=single;c['query_matches']+=bool(q);c['engine_matches']+=bool(e)
   c['both']+=bool(q and e);c['query_only']+=bool(q and not e);c['engine_only']+=bool(e and not q);c['neither_or_invalid']+=not(q or e)
   if single:eng[valid[0]['arguments']['engine_group']]+=1
  out[lang]={'counts':dict(c),'engine_distribution_single_valid':dict(eng)}
 return out

def schema_diagnostic():
 a=get_read_only_tools(include_ask_user=False);b=get_compact_tool_schemas(include_ask_user=False)
 assert [x['function']['name'] for x in a]==[x['function']['name'] for x in b]
 for x,y in zip(a,b):
  x=x['function']['parameters'];y=y['function']['parameters'];assert x['required']==y['required']
  for key,spec in x['properties'].items():
   if 'enum' in spec:assert spec['enum']==y['properties'][key]['enum']
 return {'names_required_enums_preserved':True,'tool_descriptions_full':sum(bool(x['function'].get('description')) for x in a),'tool_descriptions_compact':sum(bool(x['function'].get('description')) for x in b),'argument_descriptions_full':sum(bool(p.get('description')) for x in a for p in x['function']['parameters']['properties'].values()),'argument_descriptions_compact':sum(bool(p.get('description')) for x in b for p in x['function']['parameters']['properties'].values())}
