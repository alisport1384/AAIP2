"""Reproducible Persian research corpus. Public-source data kept out of git.
Only upstream train splits. No model weights loaded; no training here.
"""
import json,hashlib,re,unicodedata,random,os
from pathlib import Path
from collections import Counter,defaultdict
from functools import lru_cache
import requests,pyarrow.parquet as pq
from tokenizers import Tokenizer
from jinja2.sandbox import ImmutableSandboxedEnvironment
from aaip.eval.golden_eval_250 import load_golden_eval_250,verify_phase0_sha256_locks
from aaip.data.targeted_skills import records
ROOT=Path(__file__).resolve().parents[1]
WORK=Path(os.environ.get('QWEN3_WORK','/home/user/qwen3-training'))
REPORT=ROOT/'experiments/qwen3_training_v1'
MODEL='Qwen/Qwen3-0.6B';REV='c1899de289a04d12100db370d81485cdf75e47ca'
SOURCES=[('CohereForAI/aya_dataset','f9ea04583f02a8f86404ff6c58bf75fe637df8a2','data/train-00000-of-00001.parquet','aya','Apache-2.0'),('ParsiAI/FarsInstruct','54febf62f962beec79568ef7473638faa9829c0f','pn_sum/train-00000-of-00005.parquet','pn_sum','Apache-2.0 compilation; MIT upstream pn_summary'),('ParsiAI/FarsInstruct','54febf62f962beec79568ef7473638faa9829c0f','farstail/train-00000-of-00001.parquet','farstail','Apache-2.0 compilation and upstream FarsTail')]
def norm(s):return ' '.join(unicodedata.normalize('NFKC',s).replace('ي','ی').replace('ك','ک').replace('\u200c',' ').casefold().split())
def digest(s):return hashlib.sha256(s.encode()).hexdigest()
def fetch(url,path):
 if not path.exists():
  path.parent.mkdir(exist_ok=True,parents=True);r=requests.get(url,stream=True,timeout=60);r.raise_for_status()
  with path.with_suffix(path.suffix+'.partial').open('wb') as f:
   for b in r.iter_content(4*1024*1024):f.write(b)
  path.with_suffix(path.suffix+'.partial').rename(path)
 return path

@lru_cache(maxsize=4)
def compiled_template(template):
 env=ImmutableSandboxedEnvironment(trim_blocks=True,lstrip_blocks=True);env.filters['tojson']=lambda obj,**kw:json.dumps(obj,ensure_ascii=False,**kw)
 def fail(x):raise ValueError(x)
 env.globals['raise_exception']=fail
 return env.from_string(template)

def native_features(messages,template,tokenizer,tools=None,max_length=1536):
 text=compiled_template(template).render(messages=messages,tools=tools,add_generation_prompt=False,enable_thinking=False)
 enc=tokenizer.encode(text,add_special_tokens=False)
 if len(enc.ids)>max_length:return None
 spans=[(m.start(1),m.end()) for m in re.finditer(r'<\|im_start\|>assistant\n(.*?)<\|im_end\|>',text,re.S)]
 labels=[token if any(a>=start and b<=end and b>a for start,end in spans) else -100 for token,(a,b) in zip(enc.ids,enc.offsets)]
 assert spans and any(x!=-100 for x in labels)
 return {'input_ids':enc.ids,'labels':labels,'render_sha256':digest(text)}

def main():
 REPORT.mkdir(parents=True,exist_ok=True);cache=WORK/'.cache';cache.mkdir(exist_ok=True,parents=True);out=WORK/'.cache/curriculum';out.mkdir(exist_ok=True)
 verify_phase0_sha256_locks()
 files={n:fetch(f'https://huggingface.co/{MODEL}/resolve/{REV}/{n}',cache/n) for n in ['tokenizer.json','tokenizer_config.json']}
 tok=Tokenizer.from_file(str(files['tokenizer.json']));template=json.loads(files['tokenizer_config.json'].read_text())['chat_template']
 (REPORT/'qwen3_chat_template.jinja').write_text(template)
 banned=[norm(x['prompt']) for x in load_golden_eval_250()]+[norm(m['content']) for x in records() if x['split']=='dev' for m in x['row']['messages'] if m['role']=='user']
 forbidden=re.compile(r'<\|(?:im_start|im_end|endoftext)\|>|<tool_call>|<tool_response>|<think>|</think>')
 counters=Counter();kept=[];seen=set();group_seen=set();source_meta=[]
 for repo,rev,name,source,license in SOURCES:
  path=fetch(f'https://huggingface.co/datasets/{repo}/resolve/{rev}/{name}',cache/(source+'.parquet'))
  sha=hashlib.sha256(path.read_bytes()).hexdigest();source_meta.append({'repo':repo,'revision':rev,'file':name,'sha256':sha,'license':license,'source_split':'train'})
  for batch in pq.ParquetFile(path).iter_batches(batch_size=2048):
   for index,x in enumerate(batch.to_pylist()):
    counters[source+'/scanned']+=1
    if source=='aya':
     if x['language_code']!='pes':continue
     q=x['inputs'];a=x['targets'];template_name=x.get('annotation_type','');group=q
    else:
     q=x['inputs'];a=x['outputs'];template_name=x['template']
     if source=='pn_sum' and 'summari' not in template_name.lower():counters[source+'/not_summary']+=1;continue
     # Long source text for summaries; for NLI normalize entire prompt. Strict
     # prompt hashes + 80-char content anchors also remove templated repetitions.
     group=q
    q=q.strip();a=a.strip();nq=norm(q);counters[source+'/candidate']+=1
    if not q or not a or forbidden.search(q+a):counters[source+'/empty_or_control']+=1;continue
    if len(a)>6000 or len(q)>12000:counters[source+'/character_length']+=1;continue
    arabic=sum('\u0600'<=c<='\u06ff' for c in q+a);letters=sum(c.isalpha() for c in q+a)
    if letters<8 or arabic/max(1,letters)<.5:counters[source+'/not_persian']+=1;continue
    if any(b in nq for b in banned):counters[source+'/eval_overlap']+=1;continue
    h=digest(nq);anchor=digest(nq[-160:])
    if h in seen or anchor in group_seen:counters[source+'/duplicate_prompt_or_tail']+=1;continue
    if any(z in q+a for z in ['@gmail.com','@yahoo.com']):counters[source+'/contact_string']+=1;continue
    messages=[{'role':'user','content':q},{'role':'assistant','content':a}]
    feat=native_features(messages,template,tok)
    if feat is None:counters[source+'/over_1536_tokens']+=1;continue
    seen.add(h);group_seen.add(anchor)
    # Near-duplicate clustering on 80-char source windows is conservative,
    # catches template changes around identical documents. Same cluster same split.
    parts=[nq[i:i+80] for i in range(0,len(nq)-79,80)]
    keys=[digest(z) for z in parts if len(z)>=80]
    kept.append({'id':source+'-'+h[:20],'source':source,'license':license,'template':template_name,'group_keys':keys,'messages':messages,'features':feat})
    counters[source+'/accepted']+=1
    if counters[source+'/accepted']>=({'aya':2000,'pn_sum':12000,'farstail':8000}[source]):break
   if counters[source+'/accepted']>=({'aya':2000,'pn_sum':12000,'farstail':8000}[source]):break
  print('SOURCE_COMPLETE',source,dict(counters),flush=True)
 # Connected components keep shared-document prompts in one split, rather than
 # splitting at row/template level. These are heuristics, not zero-semantic-leak proof.
 parent=list(range(len(kept)));owners={}
 window_frequency=Counter(k for r in kept for k in set(r['group_keys']))
 def find(i):
  while parent[i]!=i:parent[i]=parent[parent[i]];i=parent[i]
  return i
 for i,row in enumerate(kept):
  for k in row.pop('group_keys'):
   if window_frequency[k]>30:continue  # exclude boilerplate/template stop-windows
   if k in owners:parent[find(i)]=find(owners[k])
   else:owners[k]=i
 groups=defaultdict(list)
 for i,r in enumerate(kept):groups[find(i)].append(r)
 rng=random.Random(42);gs=list(groups.values());rng.shuffle(gs);dev=[];train=[];dev_counts=Counter();quotas={'aya':100,'farstail':200,'pn_sum':200}
 for g in gs:
  counts=Counter(r['source'] for r in g)
  if all(dev_counts[k]+v<=quotas[k] for k,v in counts.items()):dev.extend(g);dev_counts.update(counts)
  else:train.extend(g)
 rng.shuffle(train)
 manifest={'model':MODEL,'revision':REV,'sources':source_meta,'counts':dict(counters),'train_rows':len(train),'dev_rows':len(dev),'dev_source_counts':dict(dev_counts),'ignored_frequent_windows':sum(v>30 for v in window_frequency.values()),'document_clusters':len(gs),'max_cluster':max(map(len,gs),default=0),'max_tokens':1536,'training_updates':0,'human_review_completed':False,'release_approved':False,'limitations':['Source-split train only; no original test/validation used.','Partial pn_sum acquisition first shard, capped 12k accepted; not full FarsInstruct training.','Automated Persian/script/length/dedup/leak filters do not guarantee truth or native-quality.','80-char window groups limit template/document leakage but not semantic leakage.','Core agentic curriculum must be blended; this corpus alone does not implement Ultimate E2E.']}
 for name,rows in [('persian_train',train),('persian_dev',dev)]:
  path=out/(name+'.jsonl')
  with path.open('w') as f:
   for r in rows:f.write(json.dumps(r,ensure_ascii=False)+'\n')
  h=hashlib.sha256()
  with path.open('rb') as f:
   for block in iter(lambda:f.read(8*1024*1024),b''):h.update(block)
  manifest[name+'_sha256']=h.hexdigest()
 (out/'manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n');(REPORT/'corpus-audit.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
 # Public evidence contains no original raw conversation and is not a data release.
 (REPORT/'sample-audit.json').write_text(json.dumps([{'id':r['id'],'source':r['source'],'template':r['template'],'tokens':len(r['features']['input_ids']),'assistant_tokens':sum(x!=-100 for x in r['features']['labels'])} for r in random.Random(7).sample(kept,min(40,len(kept)))],indent=2)+'\n')
 print('CORPUS_COMPLETE',len(train),len(dev),flush=True)
if __name__=='__main__':main()
