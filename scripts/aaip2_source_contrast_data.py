"""Balanced counterfactual source contrasts; no guaranteed generalization."""
import copy,json,random,re
from collections import Counter
from aaip2_semantic_data import ENGINES
from aaip2_semantic_joint_data import build as joint,TOPICS,SOURCES_EN,SOURCES_FA,auxiliary
from aaip2_balanced_data import with_messages
PAIRS=[('general_web','news_wiki'),('arxiv','pubmed'),('code','scholar')]
HELD=[('disinfect','water disinfection','گندزدایی آب'),('hearing','hearing protection','حفاظت شنوایی')]
H_EN={'general_web':'the official guidance section of a public authority','arxiv':'unrefereed draft research manuscripts','pubmed':'published intervention studies in patients','code':'downloadable implementation source and repository tickets','scholar':'research bibliographies indexed by citations','news_wiki':'a general-purpose encyclopedia entry'}
H_FA={'general_web':'بخش راهنمای رسمی یک نهاد عمومی','arxiv':'دست‌نوشته پژوهشی اولیه که داوران هنوز بررسی نکرده‌اند','pubmed':'پژوهش مداخله‌ای منتشرشده روی بیماران','code':'سورس پیاده‌سازی قابل دریافت همراه با تیکت‌های مخزن','scholar':'کتابشناسی پژوهشی نمایه‌شده بر اساس استناد','news_wiki':'مدخل یک دانشنامه عمومی'}
TRAIN_EN=['Find {pos} about {t}, not {neg}.','Do not retrieve {neg} about {t}; retrieve {pos} instead.','For {t}, I want {pos} rather than {neg}.','Regarding {t}, exclude {neg} and look for {pos}.']
TRAIN_FA=['درباره {t}، {pos} را پیدا کن، نه {neg}.','برای {t}، {neg} نمی‌خواهم؛ {pos} را بازیابی کن.','در مورد {t} به جای {neg}، {pos} می‌خواهم.','موضوع {t} است؛ {pos} را بیاب و {neg} را کنار بگذار.']

def contrasts(split):
 rows=[];topics=TOPICS if split=='train' else HELD
 for ti,(key,en,fa) in enumerate(topics):
  for lang,t in [('en',en),('fa',fa)]:
   for pi,(a,b) in enumerate(PAIRS):
    for wanted,rejected in [(a,b),(b,a)]:
     if split=='train':
      sources=(SOURCES_EN if lang=='en' else SOURCES_FA)[ti%2];pos=sources[ENGINES.index(wanted)].split(', not ')[0].split('، نه ')[0];neg=sources[ENGINES.index(rejected)].split(', not ')[0].split('، نه ')[0];template=(TRAIN_EN if lang=='en' else TRAIN_FA)[ti%4];q=template.format(t=t,pos=pos,neg=neg)
     else:
      sources=H_EN if lang=='en' else H_FA;pos=sources[wanted];neg=sources[rejected];q=(f'For {t}, rule out {neg}. What I need you to find is {pos}.' if lang=='en' else f'برای {t}، {neg} را حذف کن. چیزی که باید پیدا کنی {pos} است.')
     item={'id':f'sc-v1-{key}-{lang}-{wanted}','q':q,'language':lang,'topic_group':key,'engine':wanted,'rejected_engine':rejected,'pair_group':f'sc-v1-{key}-{lang}-{pi}','query_terms':en.split(),'query_aliases':[en.split(),fa.split()],'slice':'train_route' if split=='train' else 'held_route','contrast_group':f'sc-v1-{key}-{lang}'}
     answer='<tool_call>\n'+json.dumps({'name':'web_search','arguments':{'query':t,'engine_group':wanted}},ensure_ascii=False)+'\n</tool_call>';rows.append(with_messages(item,answer) if split=='train' else item)
 return rows

def build():
 original=joint();new=contrasts('train');held=contrasts('held');extract=[];intent=[];auxheld=[]
 for row in new:
  t=' '.join(row['query_aliases'][0 if row['language']=='en' else 1]);extract.append(auxiliary(row,'extract',t,True));intent.append(auxiliary(row,'intent',row['engine'],True))
 for row in held:
  t=' '.join(row['query_aliases'][0 if row['language']=='en' else 1]);auxheld.extend([auxiliary(row,'extract',t,False),auxiliary(row,'intent',row['engine'],False)])
 return {'route':original['route']+new,'extract':extract,'intent':intent,'direct':original['direct'],'echo':original['echo'],'held':held,'auxheld':auxheld}

def plan():
 rng=random.Random(42);data=build();width={'route':6,'extract':2,'intent':2,'direct':1,'echo':1};streams={}
 for k,n in width.items():
  seq=[]
  while len(seq)<48*n:
   ids=list(range(len(data[k])));rng.shuffle(ids);seq+=ids
  streams[k]=seq
 return [{k:streams[k][i*n:(i+1)*n] for k,n in width.items()} for i in range(48)]

def pair_metrics(result):
 groups={}
 for r in result['records']:
  if r['item'].get('slice')=='held_route' and 'pair_group' in r['item']:groups.setdefault(r['item']['pair_group'],[]).append(r['passed'])
 assert len(groups)==12 and all(len(v)==2 for v in groups.values())
 return {'total':12,'both_correct':sum(all(v) for v in groups.values()),'groups':{k:all(v) for k,v in groups.items()}}
