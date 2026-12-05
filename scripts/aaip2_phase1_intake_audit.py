import json,hashlib,collections,argparse
from pathlib import Path
from aaip.data.epistemic_dataset_builder import _load_persian_replay, _CJK_RE
ap=argparse.ArgumentParser();ap.add_argument('--data',type=Path,required=True);ap.add_argument('--out',type=Path,required=True);args=ap.parse_args()
p=args.data;report={};sets={}
for n in ['train','val']:
 f=p/(n+'.jsonl');rows=[json.loads(l) for l in f.read_text().splitlines() if l.strip()]
 sets[n]={json.dumps(r['messages'],ensure_ascii=False,sort_keys=True) for r in rows}
 report[n]={'rows':len(rows),'unique_messages':len(sets[n]),'sha256':hashlib.sha256(f.read_bytes()).hexdigest(),'keys':list(rows[0]),'roles':dict(collections.Counter(m['role'] for r in rows for m in r['messages'])),'metadata_language':dict(collections.Counter(str(r.get('language',r.get('metadata',{}).get('language'))) for r in rows))}
 if n=='train':
  why=collections.Counter()
  for r in rows:
   msgs=r.get('messages',[]);t='\n'.join(m.get('content','') for m in msgs if m['role']=='assistant')
   if len(msgs)<2:why['short_messages']+=1
   elif not t.strip() or len(t)>2500:why['empty_or_over_2500_chars']+=1
   elif _CJK_RE.search(t):why['cjk_by_actual_loader_regex']+=1
   elif t.count('<think>')!=t.count('</think>'):why['unbalanced_think']+=1
   else:why['eligible_by_loader_conditions']+=1
  report['filter_estimate']=dict(why)
  seed=Path('/home/user/DOES_NOT_EXIST_SEED.jsonl')
  actual=_load_persian_replay(seed,f)
  report['actual_loader_default']={'returned':len(actual),'unique_messages':len({json.dumps(r['messages'],sort_keys=True,ensure_ascii=False) for r in actual}),'all_marked_fa':all(r['language']=='fa' for r in actual),'original_metadata_languages':dict(collections.Counter(rows[int(r['id'].rsplit('-',1)[1])]['language'] for r in actual))}
report['train_val_exact_messages_overlap']=len(sets['train']&sets['val'])
args.out.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(report,ensure_ascii=False,indent=2))
