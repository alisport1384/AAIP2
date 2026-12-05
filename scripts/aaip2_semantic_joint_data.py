"""Paired source-intent/topic supervision. Hand-authored synthetic candidate."""
import json,random
from aaip2_semantic_data import SYSTEM,ENGINES
from aaip2_balanced_data import with_messages,build as old_data
from aaip2_retention_data import build as retention_data
TOPICS=[('hand','hand hygiene','بهداشت دست'),('storage','food storage','نگهداری غذا'),('drinking','drinking water','آب آشامیدنی'),('sleep','sleep duration','مدت خواب'),('air','indoor air quality','کیفیت هوای داخل'),('exercise','exercise intensity','شدت ورزش'),('work','workplace noise','صدای محیط کار'),('light','indoor lighting','روشنایی داخل ساختمان')]
HELD=[('heat','urban heat islands','جزیره‌های گرمایی شهری'),('pollen','pollen monitoring','پایش گرده')]
# Four genuinely different sentence arrangements; rotated independently of engine.
STYLES_EN=['I need {source} about {topic}. Find them.','Concerning {topic}, retrieve {source}.','Find {source}; the subject is {topic}.','The subject is {topic}. Please locate {source} on this subject.']
STYLES_FA=['درباره {topic} به {source} نیاز دارم؛ پیدا کن.','{source} مرتبط با {topic} را جستجو کن.','موضوع {topic} است؛ برای آن {source} پیدا کن.','برای موضوع {topic}، لطفاً {source} را بازیابی کن.']
SOURCES_EN=[['an official public information website, not papers or an encyclopedia','unreviewed research preprints, not published clinical trials','published clinical journal studies, not preprints','open-source software repositories with bug trackers','academic publications with citation metadata','an encyclopedia definition and history'],['a government agency information portal','early scientific manuscripts released before peer review','human clinical trials published in medical journals','source code projects and their issue discussions','a scholarly bibliography with citation records','a reference encyclopedia article']]
SOURCES_FA=[['وبگاه رسمی اطلاع‌رسانی عمومی، نه مقاله یا دانشنامه','پیش‌چاپ‌های پژوهشی داوری‌نشده، نه کارآزمایی بالینی منتشرشده','مطالعات منتشرشده در مجلات بالینی، نه پیش‌چاپ','مخزن‌های نرم‌افزار متن‌باز همراه با گزارش اشکال','انتشارات دانشگاهی با فراداده استناد','تعریف و پیشینه دانشنامه‌ای'],['درگاه اطلاع‌رسانی یک نهاد دولتی','دست‌نوشته‌های علمی اولیه پیش از داوری','کارآزمایی‌های انسانی منتشرشده در مجلات پزشکی','پروژه‌های کد منبع و گفتگوی issueهای آن‌ها','کتابشناسی علمی همراه با سوابق استناد','مدخل یک دانشنامه مرجع']]
H_EN=['Locate the responsible public agency homepage that explains {t}.','Locate scientific drafts on {t} that have not undergone peer review.','Locate reports of patient treatment trials involving {t}.','Locate downloadable program source repositories addressing {t}.','Locate a citation-indexed scholarly reading list concerning {t}.','Locate an encyclopedic overview defining {t}.']
H_FA=['صفحه اصلی نهاد عمومی مسئول را که درباره {t} توضیح می‌دهد بیاب.','نسخه‌های اولیه پژوهش درباره {t} را که هنوز داوری نشده‌اند بیاب.','گزارش آزمون درمان روی بیماران مرتبط با {t} را پیدا کن.','مخازن دارای سورس برنامه قابل دریافت برای {t} را پیدا کن.','فهرست مطالعه دانشگاهیِ نمایه‌شده با استناد برای {t} را پیدا کن.','یک مرور دانشنامه‌ای برای تعریف {t} پیدا کن.']

def auxiliary(row,task,answer,train):
 if task=='extract':prefix='Return only the complete topic phrase of the request below. Do not search or include the source type. Request: ' if row['language']=='en' else 'فقط عبارت کامل موضوع درخواست زیر را برگردان؛ جستجو نکن و نوع منبع را ننویس. درخواست: '
 else:prefix='Classify the requested source only. Do not search. Reply with exactly one label from general_web, arxiv, pubmed, code, scholar, news_wiki. Request: ' if row['language']=='en' else 'فقط نوع منبع درخواستی را دسته‌بندی کن؛ جستجو نکن. پاسخ دقیقاً یک برچسب از general_web, arxiv, pubmed, code, scholar, news_wiki باشد. درخواست: '
 item={'id':row['id']+'-'+task,'q':prefix+row['q'],'expected':answer,'language':row['language'],'task':task,'topic_group':row['topic_group'],'split':'train' if train else 'held'}
 return with_messages(item,answer) if train else item

def build():
 route=[];held=[];extract=[];intent=[];auxheld=[]
 for split,topics in [('train',TOPICS),('held',HELD)]:
  for ti,(key,en,fa) in enumerate(topics):
   for lang,t in [('en',en),('fa',fa)]:
    for ei,engine in enumerate(ENGINES):
     if split=='train':
      styles=STYLES_EN if lang=='en' else STYLES_FA;sources=SOURCES_EN if lang=='en' else SOURCES_FA;q=styles[(ti+ei)%4].format(topic=t,source=sources[(ti+ei//2)%2][ei])
     else:q=(H_EN if lang=='en' else H_FA)[ei].format(t=t)
     row={'id':f'sj-v1-{key}-{lang}-{engine}','q':q,'language':lang,'topic_group':key,'engine':engine,'query_terms':en.split(),'query_aliases':[en.split(),fa.split()],'slice':'train_route' if split=='train' else 'held_route','contrast_group':f'sj-v1-{key}-{lang}'}
     if split=='train':
      answer='<tool_call>\n'+json.dumps({'name':'web_search','arguments':{'query':t,'engine_group':engine}},ensure_ascii=False)+'\n</tool_call>';route.append(with_messages(row,answer));extract.append(auxiliary(row,'extract',t,True));intent.append(auxiliary(row,'intent',engine,True))
     else:held.append(row);auxheld.extend([auxiliary(row,'extract',t,False),auxiliary(row,'intent',engine,False)])
 _,direct,_=old_data();ret,_=retention_data()
 # Only echo rehearsal in this group: topic extraction has its own diverse paired group.
 echo=[r for r in ret if r['task']=='echo']
 return {'route':route,'extract':extract,'intent':intent,'direct':direct,'echo':echo,'held':held,'auxheld':auxheld}

def plan():
 rng=random.Random(42);data=build();streams={};width={'route':4,'extract':2,'intent':2,'direct':2,'echo':2}
 for key,n in width.items():
  seq=[]
  while len(seq)<48*n:
   ids=list(range(len(data[key])));rng.shuffle(ids);seq+=ids
  streams[key]=seq
 return [{k:streams[k][i*n:(i+1)*n] for k,n in width.items()} for i in range(48)]
