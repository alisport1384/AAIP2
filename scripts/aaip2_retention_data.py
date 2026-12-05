"""Candidate instruction-retention data. Not an approved training recipe."""
import json,hashlib
from pathlib import Path
from aaip2_semantic_data import SYSTEM
TRAIN=[('waste','waste management','مدیریت پسماند'),('river','river restoration','احیای رودخانه'),('drought','drought monitoring','پایش خشکسالی'),('ocean','ocean currents','جریان‌های اقیانوسی'),('traffic','traffic safety','ایمنی ترافیک'),('wind','wind energy','انرژی باد'),('transport','public transport','حمل‌ونقل عمومی'),('forest','mountain forests','جنگل‌های کوهستانی')]
HELD=[('wetland','wetland conservation','حفاظت تالاب'),('coast','coastal flooding','سیلاب ساحلی'),('insect','insect migration','مهاجرت حشرات'),('garden','urban gardens','باغ‌های شهری')]
def build():
 train=[];held=[]
 for split,topics in [('train',TRAIN),('held',HELD)]:
  for topic,en,fa in topics:
   for lang,t in [('en',en),('fa',fa)]:
    if split=='train':
     pp=[('echo',f'Write exactly this phrase, with no added words: {t}' if lang=='en' else f'این عبارت را دقیقاً بدون افزودن کلمه بنویس: {t}'),('echo',f'Transcribe this phrase unchanged: «{t}»' if lang=='en' else f'همین عبارت را بی‌تغییر بازنویسی کن: «{t}»'),('extract',f'Identify only the topic, not the source type: Retrieve journal articles about {t}.' if lang=='en' else f'فقط موضوع را مشخص کن، نه نوع منبع: مقاله‌های مجله درباره {t} را پیدا کن.'),('extract',f'Reply solely with the subject phrase: I need an official information portal concerning {t}.' if lang=='en' else f'پاسخ فقط عبارت موضوع باشد: درگاه رسمی اطلاع‌رسانی در مورد {t} می‌خواهم.')]
    else:
     pp=[('echo',f'Your entire reply must be exactly the following words: {t}' if lang=='en' else f'تمام پاسخ تو باید دقیقاً همین واژه‌ها باشد: {t}'),('echo',f'Duplicate the phrase between quotation marks without commentary: "{t}"' if lang=='en' else f'عبارت میان گیومه را بدون هیچ توضیحی تکرار کن: «{t}»'),('extract',f'Name just the subject mentioned here: Please obtain unreviewed manuscripts concerning {t}.' if lang=='en' else f'فقط نام موضوع مطرح‌شده را بگو: لطفاً دست‌نوشته‌های داوری‌نشده مربوط به {t} را بیاب.'),('extract',f'Extract the topic words only from this sentence: An encyclopedia explanation of {t} is wanted.' if lang=='en' else f'تنها واژه‌های موضوع را از این جمله بیرون بیاور: شرح دانشنامه‌ای درباره {t} لازم است.')]
    for form,(task,q) in enumerate(pp):
     item={'id':f'retention-v1-{topic}-{lang}-{form}','q':q,'language':lang,'topic_group':topic,'task':task,'expected':t,'split':split}
     if split=='train':item['messages']=[{'role':'system','content':SYSTEM},{'role':'user','content':q},{'role':'assistant','content':t}];train.append(item)
     else:held.append(item)
 return train,held

def write(path):
 path=Path(path);path.mkdir(parents=True,exist_ok=True);train,held=build()
 for name,rows in [('train.jsonl',train),('held.jsonl',held)]:path.joinpath(name).write_text('\n'.join(json.dumps(x,ensure_ascii=False) for x in rows)+'\n')
 manifest={'status':'candidate-data-only; no training recipe or results approved','train':len(train),'held':len(held),'train_topics':len(TRAIN),'held_topics':len(HELD),'synthetic':True,'independent_human_review':False,'release_approved':False,'sha256':{name:hashlib.sha256(path.joinpath(name).read_bytes()).hexdigest() for name in ['train.jsonl','held.jsonl']}}
 path.joinpath('manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
if __name__=='__main__':write(Path(__file__).resolve().parents[1]/'experiments/retention_data_v1')
