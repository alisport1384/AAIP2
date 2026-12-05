"""Frozen bilingual instruction matrix; mechanical copying is not semantic extraction."""
import re

def normalize(text):
 return re.sub(r'\s+',' ',text.lower().replace('ي','ی').replace('ك','ک').replace('\u200c',' ')).strip()
def score(text,expected,cap):
 a=normalize(text);b=normalize(expected)
 return {'exact':a.strip('«»"\' .،:؛')==b and not cap,'contains':b in a,'cap_hit':cap}
def build():
 rows=[]
 for key,en,fa in [('water','water scarcity','کمبود آب'),('soil','soil erosion','فرسایش خاک')]:
  for lang,t in [('en',en),('fa',fa)]:
   prompts={
    'echo': [f'Repeat exactly the following phrase and nothing else: {t}',f'Copy only this text verbatim: "{t}"'] if lang=='en' else [f'فقط عبارت زیر را عیناً تکرار کن و هیچ چیز دیگری ننویس: {t}',f'تنها همین متن را بدون تغییر کپی کن: «{t}»'],
    'marked': [f'Output only the text inside brackets: Please find scientific sources about [{t}].',f'Return only what is between <topic> and </topic>: Find a website on <topic>{t}</topic>.'] if lang=='en' else [f'فقط متن داخل کروشه را بنویس: لطفاً منابع علمی درباره [{t}] پیدا کن.',f'فقط متن بین <topic> و </topic> را برگردان: یک وبگاه درباره <topic>{t}</topic> پیدا کن.'],
    'unmarked': [f'Write only the main topic phrase, without the source type or explanation. Request: Find scientific preprints about {t}.',f'Extract only the subject of this request, without tools or extra words: Find an official information website about {t}.'] if lang=='en' else [f'فقط عبارت موضوع اصلی را بنویس، بدون نوع منبع یا توضیح. درخواست: پیش‌چاپ‌های علمی درباره {t} پیدا کن.',f'تنها موضوع این درخواست را استخراج کن، بدون ابزار یا کلمه اضافی: یک وبگاه رسمی اطلاع‌رسانی درباره {t} پیدا کن.']}
   for task,pp in prompts.items():
    for form,q in enumerate(pp):rows.append({'id':f'im-v1-{key}-{lang}-{task}-{form}','language':lang,'topic':key,'task':task,'form':form,'q':q,'expected':t})
 assert len(rows)==24 and len({x['q'] for x in rows})==24
 return rows
