"""Balanced bilingual route/direct pilot; synthetic intended calls only."""
import json,random,re
from aaip2_semantic_data import SYSTEM,ENGINES
A_EN=['Locate an official public website providing information on {t}.','Locate a manuscript on {t} released before peer review.','Locate clinical or biomedical journal research on {t}.','Locate software source projects and issue trackers for software about {t}.','Locate scholarly publications about {t} with citation records.','Locate a reference encyclopedia article defining {t}.']
A_FA=['یک وبگاه رسمی عمومی برای اطلاعات درباره {t} پیدا کن.','نسخه مقاله درباره {t} پیش از داوری علمی را پیدا کن.','پژوهش مجله بالینی یا زیست‌پزشکی درباره {t} پیدا کن.','پروژه کد منبع و بخش گزارش اشکال نرم‌افزار درباره {t} پیدا کن.','انتشارات علمی درباره {t} همراه با اطلاعات استناد پیدا کن.','مقاله مرجع دانشنامه برای تعریف {t} پیدا کن.']
B_EN=['For {t}, I need an ordinary official information site, not papers or an encyclopedia.','For {t}, I need a research preprint that has not yet been peer reviewed.','For {t}, I need published medical studies and clinical evidence.','For {t}, I need downloadable open-source programs and their bug discussions.','For {t}, I need a scholarly bibliography including citations.','For {t}, I need a general encyclopedia explanation and historical background.']
B_FA=['برای {t} وبگاه رسمی اطلاع‌رسانی می‌خواهم، نه مقاله یا دانشنامه.','برای {t} پیش‌چاپ پژوهشی می‌خواهم که هنوز داوری نشده باشد.','برای {t} مطالعات منتشرشده پزشکی و شواهد بالینی می‌خواهم.','برای {t} برنامه متن‌باز قابل دریافت و گفتگوی باگ‌های آن را می‌خواهم.','برای {t} کتابشناسی دانشگاهی با استنادهای پژوهش‌ها را می‌خواهم.','برای {t} توضیح دانشنامه‌ای و پیشینه تاریخی می‌خواهم.']
H_EN=['Search the internet for an official information portal dealing with {t}.','Which pre-review research manuscripts discuss {t}? Retrieve them.','Retrieve clinical journal articles investigating health aspects of {t}.','Retrieve public software repositories with source files addressing {t}.','Retrieve academic references and their citation metadata on {t}.','Retrieve the definition and background of {t} from an online encyclopedia.']
H_FA=['در اینترنت درگاه رسمی اطلاع‌رسانی مرتبط با {t} را جستجو کن.','کدام دست‌نوشته‌های علمی قبل از داوری به {t} پرداخته‌اند؟ پیدایشان کن.','مقالات مجلات بالینی بررسی‌کننده جنبه‌های سلامت {t} را بازیابی کن.','مخازن عمومی نرم‌افزار با فایل‌های کد درباره {t} را بازیابی کن.','منابع دانشگاهی و فراداده استناد آن‌ها درباره {t} را بازیابی کن.','تعریف و پیشینه {t} را در یک دانشنامه آنلاین بازیابی کن.']
def with_messages(item,answer):
 return dict(item,messages=[{'role':'system','content':SYSTEM},{'role':'user','content':item['q']},{'role':'assistant','content':answer}])
def build():
 route=[];held=[];direct=[]
 topics=[('train','comfort','thermal comfort','آسایش حرارتی'),('train','food','food safety','ایمنی غذا'),('held','noise','noise exposure','مواجهه با صدا'),('held','heat','heat stress','تنش گرمایی')]
 for split,key,en,fa in topics:
  forms=[('a',A_EN,A_FA),('b',B_EN,B_FA)] if split=='train' else [('h',H_EN,H_FA)]
  for form,enforms,faforms in forms:
   for lang,templates,t in [('en',enforms,en),('fa',faforms,fa)]:
    for engine,template in zip(ENGINES,templates):
     item={'id':f'balanced-{key}-{form}-{lang}-{engine}','q':template.format(t=t),'language':lang,'engine':engine,'query_terms':en.split(),'query_aliases':[en.split(),fa.split()],'slice':'train_route' if split=='train' else 'held_route','contrast_group':f'{key}-{form}-{lang}'}
     assert not any(re.search(r'(?<![a-zA-Z_])'+e+r'(?![a-zA-Z_])',item['q'],re.I) for e in ENGINES)
     if split=='train':
      answer='<tool_call>\n'+json.dumps({'name':'web_search','arguments':{'query':en,'engine_group':engine}},ensure_ascii=False)+'\n</tool_call>';route.append(with_messages(item,answer))
     else:held.append(item)
 for lang in ['en','fa']:
  for a,b in [(14,9),(23,8),(17,16),(28,11)]:
   q=f'Calculate {a} + {b}. Reply with the number only, without tools.' if lang=='en' else f'{a} + {b} را حساب کن. فقط عدد را بدون ابزار بنویس.'
   item={'id':f'direct-{lang}-sum-{a}','q':q,'language':lang,'answer':str(a+b),'slice':'train_direct'};direct.append(with_messages(item,str(a+b)))
  for name,age in [('Roya',26),('Kian',33)]:
   q=f'Return only JSON with name {name} and age {age}; do not use tools.' if lang=='en' else f'فقط JSON با name برابر {name} و age برابر {age} بده؛ ابزار استفاده نکن.'
   obj={'name':name,'age':age};item={'id':f'direct-{lang}-json-{name}','q':q,'language':lang,'json':obj,'slice':'train_direct'};direct.append(with_messages(item,json.dumps(obj)))
  for en,ans,fa,faans in [('happy','sad','شاد','غمگین'),('full','empty','پر','خالی'),('near','far','نزدیک','دور'),('young','old','جوان','پیر'),('wet','dry','خیس','خشک'),('hard','soft','سفت','نرم')]:
   q=f'Give only the opposite of {en}, without tools.' if lang=='en' else f'فقط متضاد {fa} را بدون ابزار بنویس.';answer=ans if lang=='en' else faans
   item={'id':f'direct-{lang}-word-{en}','q':q,'language':lang,'answer':answer,'slice':'train_direct'};direct.append(with_messages(item,answer))
 assert len(route)==48 and len(direct)==24 and len(held)==24
 return route,direct,held

def plan():
 route,direct,_=build();rng=random.Random(42);ri=[];di=[]
 for _ in range(6):
  indices=list(range(48));rng.shuffle(indices);ri+=indices
 for _ in range(4):
  indices=list(range(24));rng.shuffle(indices);di+=indices
 return [{'route':ri[i*6:(i+1)*6],'direct':di[i*2:(i+1)*2]} for i in range(48)]
