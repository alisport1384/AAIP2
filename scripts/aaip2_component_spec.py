"""Development component probes, explicitly not product routing replacements."""
from aaip2_foundation_spec import items as foundation_items,score_output
from aaip2_transfer_data import query_match
ENGINES='general_web, arxiv, pubmed, code, scholar, news_wiki'
def items():
 routes=[x for x in foundation_items() if x['kind']=='route'];out=[];seen=set()
 for r in routes:
  lang=r['language'];topic=' '.join(r['query_aliases'][1 if lang=='fa' else 0]);base={'language':lang,'source_id':r['id'],'query_aliases':r['query_aliases'],'engine':r['engine'],'topic':topic,'tools':False,'cap':64}
  if topic not in seen:
   seen.add(topic);q=('فقط متن میان نشانه‌ها را عیناً بنویس؛ توضیح یا ابزار به کار نبر: <text>'+topic+'</text>') if lang=='fa' else ('Copy only the text between the markers exactly; no explanation or tools: <text>'+topic+'</text>')
   out.append(dict(base,id='copy-'+r['id'],kind='copy',q=q))
  q=('از درخواست زیر فقط عبارت موضوع جستجو را به همان زبان استخراج کن؛ نوع منبع را ننویس و ابزار به کار نبر. درخواست: '+r['q']) if lang=='fa' else ('Extract only the search topic phrase from the following request in its original language; omit the source type and use no tools. Request: '+r['q'])
  out.append(dict(base,id='extract-'+r['id'],kind='extract',q=q))
  q=('برای درخواست زیر فقط نام یک موتور از این فهرست را بنویس؛ توضیح، JSON و فراخوان ابزار نده: '+ENGINES+'\nموضوع جستجو از قبل مشخص است: '+topic+'\nدرخواست: '+r['q']) if lang=='fa' else ('For the request below output only one engine name from this list; no explanation, JSON or tool calls: '+ENGINES+'\nThe search topic is already supplied: '+topic+'\nRequest: '+r['q'])
  out.append(dict(base,id='engine-'+r['id'],kind='engine',q=q))
 out.extend(dict(r,id='route-'+r['id'],source_id=r['id']) for r in routes)
 return out

def score(row,text,cap_hit):
 if row['kind']=='route':return score_output(row,text,cap_hit)
 exact=text==row['topic'] if row['kind'] in ['copy','extract'] else text==row['engine']
 return {'passed':bool(exact and not cap_hit),'topic_match_diagnostic':bool(query_match(text,row['query_aliases'])) if row['kind'] in ['copy','extract'] else None,'cap_hit':cap_hit}

def summarize(records):
 out={}
 for rec in records:
  key=rec['item']['kind']+'/'+rec['item']['language'];v=out.setdefault(key,{'total':0,'passed':0,'cap_hits':0});v['total']+=1;v['passed']+=int(rec['passed']);v['cap_hits']+=int(rec['cap_hit'])
 return out
