"""Only FA routing assistant query values differ from balanced v1."""
import copy,json
from aaip2_balanced_data import build as original_build

def build():
 route,direct,held=original_build();route=copy.deepcopy(route)
 for r in route:
  if r['language']!='fa':continue
  content=r['messages'][-1]['content'];obj=json.loads(content.split('<tool_call>\n',1)[1].split('\n</tool_call>',1)[0]);obj['arguments']['query']=' '.join(r['query_aliases'][1]);r['messages'][-1]['content']='<tool_call>\n'+json.dumps(obj,ensure_ascii=False)+'\n</tool_call>'
 return route,direct,held
