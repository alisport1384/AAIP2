"""Hand-authored source-intent contrasts. No claimed real search results."""
import json,hashlib,re
from pathlib import Path
ENGINES=['general_web','arxiv','pubmed','code','scholar','news_wiki']
SYSTEM='تو یک دستیار دقیق هستی. درخواست را انجام بده؛ پاسخ کوتاه، صحیح و به زبان درخواست باشد. فقط در صورت نیاز از ابزار مناسب استفاده کن.'
# Each block is topic-disjoint. Question forms are authored separately per block.
BLOCKS=[
('train','air_pollution','آلودگی هوا','air pollution',[
('وبگاه رسمی سازمانی مسئول پایش آلودگی هوا را پیدا کن.','Find an official agency website for air pollution monitoring.'),
('پیش‌چاپ‌های هنوز داوری‌نشده درباره آلودگی هوا را بیاب.','Find not-yet-peer-reviewed preprints about air pollution.'),
('کارآزمایی‌های بالینی درباره تأثیر آلودگی هوا بر تنفس را جستجو کن.','Search for clinical trials about air pollution and breathing.'),
('مخزن‌های نرم‌افزاری گیتهاب برای تحلیل آلودگی هوا را پیدا کن.','Find GitHub software repositories for air pollution analysis.'),
('پژوهش‌های پراستناد دانشگاهی درباره آلودگی هوا را بیاب.','Find highly cited academic research about air pollution.'),
('مدخل دانشنامه‌ای درباره آلودگی هوا را جستجو کن.','Search for an encyclopedia entry about air pollution.')]),
('train','sleep_tracking','پایش خواب','sleep tracking',[
('برای پایش خواب نشانی سایت رسمی یک سازمان سلامت می‌خواهم؛ آن را پیدا کن.','I need an official health organization website about sleep tracking; locate it.'),
('درباره پایش خواب، نسخه‌های اولیه مقالات قبل از داوری را می‌خواهم؛ جستجو کن.','For sleep tracking, search for early manuscript versions before peer review.'),
('برای پایش خواب به گزارش مطالعه‌های درمانی انسانی تصادفی‌شده نیاز دارم؛ پیدا کن.','For sleep tracking, locate randomized human therapeutic studies.'),
('برای پایش خواب، پیاده‌سازی‌های متن‌باز و issueهای مخزن را جستجو کن.','For sleep tracking, search open-source implementations and repository issues.'),
('درباره پایش خواب، آثار دانشگاهی را بر اساس ارجاع‌های علمی پیدا کن.','For sleep tracking, find academic publications by scholarly citations.'),
('درباره پایش خواب، یک مقاله دانشنامه برای تعریف و تاریخچه بیاب.','For sleep tracking, locate an encyclopedia article defining it and its history.')]),
('control','hearing_aids','سمعک','hearing aids',[
('کدام نشانی متعلق به نهاد رسمی سلامت درباره سمعک است؟ وب را برای یافتنش بگرد.','Look up the website address of an official health authority discussing hearing aids.'),
('مطالب پژوهشی سمعک را در مرحله دست‌نوشته پیش از ارزیابی داوران می‌خواهم؛ بیاب.','Retrieve hearing aids research manuscripts that have not yet undergone peer review.'),
('برای سمعک دنبال نتایج آزمایش درمان روی بیماران هستم؛ مطالعات بالینی را پیدا کن.','Locate patient treatment trial reports evaluating hearing aids.'),
('می‌خواهم برنامه متن‌باز مرتبط با سمعک را بررسی کنم؛ ریپازیتوری و تیکت‌های گیتهابش را جستجو کن.','Look up GitHub repositories and issue tickets for open-source hearing aids software.'),
('کدام آثار علمی سمعک بیشترین ارجاع پژوهشی را دارند؟ منابع دانشگاهی را بگرد.','Look up the most frequently cited scholarly publications concerning hearing aids.'),
('برای شناخت کلی سمعک، مدخل یک دانشنامه معتبر را برایم بیاب.','Retrieve a reliable encyclopedia entry giving an overview of hearing aids.')]),
('control','urban_cycling','دوچرخه‌سواری شهری','urban cycling',[
('برای دوچرخه‌سواری شهری فقط سایت متعلق به شهرداری یا نهاد رسمی می‌خواهم؛ نشانی را جستجو کن.','For urban cycling, look up a website owned by a municipality or official authority.'),
('آیا دست‌نوشته پژوهشی تازه‌ای درباره دوچرخه‌سواری شهری پیش از داوری منتشر شده؟ آن‌ها را جستجو کن.','Locate newly posted urban cycling manuscripts released prior to peer review.'),
('اثر دوچرخه‌سواری شهری بر سلامت قلب را در مطالعه مداخله‌ای انسانی بررسی می‌کنم؛ کارآزمایی‌های بالینی را بیاب.','Retrieve clinical intervention trials on urban cycling and cardiovascular health in humans.'),
('ابزار نرم‌افزاری تحلیل دوچرخه‌سواری شهری لازم دارم؛ مخزن متن‌باز و گزارش باگ‌هایش را پیدا کن.','Locate open-source software repositories and bug reports for urban cycling analysis.'),
('درباره دوچرخه‌سواری شهری مرور ادبیات می‌نویسم؛ مقالات را همراه اطلاعات استناد دانشگاهی جستجو کن.','Look up urban cycling papers with scholarly citation information for a literature review.'),
('تعریف و پیشینه دوچرخه‌سواری شهری را از یک دانشنامه می‌خواهم؛ صفحه آن را پیدا کن.','Look up an encyclopedia page describing the definition and history of urban cycling.')])]

def build():
 train=[];control=[]
 for split,topic,fa,en,pairs in BLOCKS:
  for lang in ['fa','en']:
   for engine,(qfa,qen) in zip(ENGINES,pairs):
    q=qfa if lang=='fa' else qen
    assert not any(re.search(r'(?<![a-zA-Z_])'+e+r'(?![a-zA-Z_])',q,re.I) for e in ENGINES)
    item={'id':f'sem-v1-{topic}-{lang}-{engine}','topic_group':topic,'language':lang,'q':q,'engine':engine,'query_terms':en.split(),'contrast_group':topic+'-'+lang}
    if split=='control':control.append(item)
    else:
     call={'name':'web_search','arguments':{'query':en,'engine_group':engine}}
     train.append({**item,'messages':[{'role':'system','content':SYSTEM},{'role':'user','content':q},{'role':'assistant','content':'<tool_call>\n'+json.dumps(call)+'\n</tool_call>'}]})
 return train,control

def write(root):
 root.mkdir(parents=True,exist_ok=True);train,control=build()
 (root/'train.jsonl').write_text('\n'.join(json.dumps(r,ensure_ascii=False) for r in train)+'\n')
 (root/'controls.json').write_text(json.dumps(control,ensure_ascii=False,indent=2)+'\n')
 manifest={'provenance':'assistant-authored synthetic intended tool calls; no real tool results; no independent human label review','train_rows':len(train),'control_rows':len(control),'topic_disjoint':True,'no_exact_template_independence_claim':True,'release_approved':False,'sha256':{n:hashlib.sha256((root/n).read_bytes()).hexdigest() for n in ['train.jsonl','controls.json']}}
 (root/'manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
if __name__=='__main__':write(Path(__file__).resolve().parents[1]/'experiments/semantic_route_v1')
