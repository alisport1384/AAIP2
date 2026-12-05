"""Frozen transfer diagnostics and bilingual lexical checks; no torch dependency."""
import re
ENGINES=['general_web','arxiv','pubmed','code','scholar','news_wiki']
EN=['Find general web pages about {t}.','Find unreviewed scientific preprints on {t}.','Find biomedical journal studies about {t}.','Find open-source software repositories and bug reports about {t}.','Find academic publications with citation information about {t}.','Find an encyclopedia entry on the definition and history of {t}.']
FA=['صفحه‌های عمومی وب درباره {t} پیدا کن.','پیش‌چاپ‌های علمی هنوز داوری‌نشده درباره {t} پیدا کن.','مطالعات مجلات زیست‌پزشکی درباره {t} پیدا کن.','مخزن نرم‌افزار متن‌باز و گزارش باگ درباره {t} پیدا کن.','انتشارات دانشگاهی همراه اطلاعات استناد درباره {t} پیدا کن.','مدخل دانشنامه درباره تعریف و تاریخچه {t} پیدا کن.']
def normalize(s):
 return re.sub(r'\s+',' ',s.lower().replace('ي','ی').replace('ك','ک').replace('\u200c',' ')).strip()
def query_match(query,aliases):
 return any(all(normalize(t) in normalize(query) for t in terms) for terms in aliases)
def transfer_rows():
 rows=[]
 for topic,en,fa,aliases in [('coral','coral bleaching','سفیدشدگی مرجان', [['coral','bleaching'],['سفیدشدگی','مرجان'],['سفید شدن','مرجان']]),('battery','battery recycling','بازیافت باتری',[['battery','recycling'],['بازیافت','باتری']]),('air','air pollution','آلودگی هوا',[['air','pollution'],['آلودگی','هوا']])]:
  for lang,templates,title in [('en',EN,en),('fa',FA,fa)]:
   for engine,template in zip(ENGINES,templates):
    q=template.format(t=title);assert not any(re.search(r'(?<![a-zA-Z_])'+e+r'(?![a-zA-Z_])',q,re.I) for e in ENGINES)
    rows.append({'id':f'transfer-v1-{topic}-{lang}-{engine}','q':q,'language':lang,'engine':engine,'query_terms':en.split(),'query_aliases':aliases,'slice':'paraphrase' if topic=='air' else 'new_topic','contrast_group':topic+'-'+lang})
 return rows
