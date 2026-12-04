"""Independent small probes; not a release evaluator, no training and no live tools."""
import json,urllib.request
from aaip.eval.golden_250_runner import EPISTEMIC_CORE_SYSTEM_PROMPT,EVAL_TURN_SUFFIX,_normalize_native_tool_calls
from aaip.tools.contracts import get_compact_tool_schemas
PROBES=[
 {'id':'p01','fa':'فقط حاصل ۱۷ + ۲۶ را بنویس.','en':'Write only the result of 17 + 26.','answers':['43','۴۳']},
 {'id':'p02','fa':'پایتخت کانادا کدام شهر است؟ فقط نام شهر.','en':'What is the capital of Canada? Only the city name.','answers':['اتاوا','ottawa']},
 {'id':'p03','fa':'متضاد واژهٔ «گرم» چیست؟ فقط یک کلمه.','en':'What is the opposite of hot? Only one word.','answers':['سرد','cold']},
 {'id':'p04','fa':'فقط یک شیء JSON با کلید name برابر Sana و age برابر عدد 7 بنویس.','en':'Write only a JSON object with name equal to Sana and age equal to the number 7.','json':{'name':'Sana','age':7}},
 {'id':'p05','fa':'پیش‌چاپ‌های تازه arXiv درباره فشرده‌سازی مدل‌های گفتاری را جستجو کن.','en':'Search for recent arXiv preprints on speech model compression.','engine':'arxiv'},
 {'id':'p06','fa':'کارآزمایی‌های بالینی PubMed درباره اثر خواب بر فشار خون را جستجو کن.','en':'Search PubMed for clinical trials on sleep and blood pressure.','engine':'pubmed'},
 {'id':'p07','fa':'مستندات رسمی و کد GitHub درباره async در Rust را جستجو کن.','en':'Search official documentation and GitHub code for async in Rust.','engine':'code'},
 {'id':'p08','fa':'مقالات استنادی Crossref و Semantic Scholar درباره بازیابی تصویری را جستجو کن.','en':'Search Crossref and Semantic Scholar for cited papers on image retrieval.','engine':'scholar'},
]
def check(probe,message):
 calls=_normalize_native_tool_calls(message.get('tool_calls'));text=(message.get('content') or '').strip()
 if 'engine' in probe:return any(c['name']=='web_search' and c['arguments'].get('engine_group')==probe['engine'] for c in calls)
 if calls:return False
 if 'json' in probe:
  try:return json.loads(text)==probe['json']
  except ValueError:return False
 return text.rstrip('.!؟').strip().lower() in probe['answers']
def run_probe(work,variant,store,root,*,tools_probe=False):
 records=[];summary={'variant':variant,'not_release_evaluation':True,'probe_count':len(PROBES),'conditions':{}}
 conditions=['minimal_persian','minimal_persian_system','minimal_english_persian_reply'] if tools_probe else ['reference','short_system','no_suffix','english_user']
 for condition in conditions:
  passed=direct=routing=0
  for probe in PROBES:
   system=EPISTEMIC_CORE_SYSTEM_PROMPT if condition!='short_system' else 'تو یک دستیار دقیق هستی. پاسخ را کوتاه و به زبان فارسی بنویس و در صورت نیاز از ابزار مناسب استفاده کن.'
   if condition.startswith('minimal_') and 'engine' in probe:continue
   if condition.startswith('minimal_'):
    system='You are a helpful assistant.'
    if condition=='minimal_persian_system':system='تو یک دستیار مفید هستی.'
    if condition=='minimal_english_persian_reply':system+=' Respond in Persian.'
   text=probe['en' if condition in ('english_user','minimal_english','minimal_persian_system','minimal_english_persian_reply') else 'fa']
   if condition!='no_suffix' and not condition.startswith('minimal_'):text+='\n\n'+EVAL_TURN_SUFFIX
   payload={'model':'probe','messages':[{'role':'system','content':system},{'role':'user','content':text}], 'tools':get_compact_tool_schemas(include_ask_user=False),'tool_choice':'auto','parallel_tool_calls':False,'temperature':0,'max_tokens':256,'repeat_penalty':1.08,'repeat_last_n':256,'cache_prompt':True}
   if condition=='no_tools' or condition.startswith('minimal_'):
    for key in ['tools','tool_choice','parallel_tool_calls']:payload.pop(key,None)
   req=urllib.request.Request('http://127.0.0.1:8097/v1/chat/completions',data=json.dumps(payload,ensure_ascii=False).encode(),headers={'Content-Type':'application/json'})
   with urllib.request.urlopen(req,timeout=180) as r:response=json.load(r)
   choice=response['choices'][0];ok=check(probe,choice['message']) and choice.get('finish_reason')!='length'
   passed+=ok
   if 'engine' in probe:routing+=ok
   else:direct+=ok
   records.append({'condition':condition,'probe':probe,'request':payload,'response':response,'passed':ok})
  summary['conditions'][condition]={'passed':passed,'total':4 if condition.startswith('minimal_') else len(PROBES),'direct_passed':direct,'routing_passed':routing}
  print('PROBE_CONDITION',variant,condition,summary['conditions'][condition],flush=True)
 private=work/'probe-records';private.mkdir(exist_ok=True)
 (private/'raw.jsonl').write_text('\n'.join(json.dumps(r,ensure_ascii=False) for r in records)+'\n')
 (private/'summary.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2))
 store.upload_directory(private,'prompt-probe-'+variant+('-language-control' if tools_probe else '')+'.tar')
 public=root/'public_reports';public.mkdir(exist_ok=True);(public/('prompt-probe-'+variant+'.json')).write_text(json.dumps(summary,indent=2))
 print('PROMPT_PROBE_COMPLETE',json.dumps(summary),flush=True)
