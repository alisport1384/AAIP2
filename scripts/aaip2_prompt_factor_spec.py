"""Prelocked 2x2 prompt factors; no label-dependent prompt construction."""
import copy
from aaip2_semantic_data import SYSTEM
from aaip.tools.contracts import get_compact_tool_schemas,get_read_only_tools

CLARIFICATION=' برای محاسبه، تولید JSON، تکرار یا استخراج متن و پاسخ زبانی ساده، ابزار لازم نیست؛ فقط خروجی خواسته‌شده را بدون توضیح اضافه بده. برای یافتن منبع بیرونی از ابزار مناسب استفاده کن و موضوع درخواست را در query حفظ کن؛ ترجمهٔ موضوع اجباری نیست.'
CELLS=[('original_compact',False,False),('original_described',False,True),('clarified_compact',True,False),('clarified_described',True,True)]
def system_text(clarified):return SYSTEM+(CLARIFICATION if clarified else '')
def tool_schemas(described):
 tools=get_compact_tool_schemas(include_ask_user=False)
 if described:
  full={x['function']['name']:x['function'] for x in get_read_only_tools(include_ask_user=False)}
  for x in tools:
   f=x['function'];src=full[f['name']]
   if src.get('description'):f['description']=src['description']
   for key,spec in f['parameters']['properties'].items():
    if src['parameters']['properties'][key].get('description'):spec['description']=src['parameters']['properties'][key]['description']
 return tools

def without_descriptions(obj):
 if isinstance(obj,dict):return {k:without_descriptions(v) for k,v in obj.items() if k!='description'}
 if isinstance(obj,list):return [without_descriptions(x) for x in obj]
 return copy.deepcopy(obj)
