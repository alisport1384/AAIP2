"""Offline audit of archived examples. No model inference, no causal sufficiency claim."""
import json,re,hashlib,argparse
from pathlib import Path
from collections import Counter,defaultdict

def key(x):return json.dumps(x,ensure_ascii=False,sort_keys=True)
def norm(s):return re.sub(r'\s+',' ',s).strip()
def users(row):return [norm(m['content']) for m in row['messages'] if m['role']=='user']
def prompts(row):return key([m for m in row['messages'] if m['role'] in ('system','user')])
def audit(root):
 names=['core_sft_train','core_sft_val','adversarial_sft_train','adversarial_sft_val','adversarial_dpo_pairs']
 data={n:[json.loads(l) for l in (root/(n+'.jsonl')).read_text().splitlines() if l.strip()] for n in names}
 tr,va=data[names[0]],data[names[1]]
 out={'scope':'All rows in archived 110-step data; exact/normalized matching, not a full semantic correctness or model capability evaluation.', 'files':{n:{'rows':len(data[n]),'sha256':hashlib.sha256((root/(n+'.jsonl')).read_bytes()).hexdigest()} for n in names},'buckets':{},'tool_calls':{},'cross_split':{}}
 for b in sorted({r['bucket'] for r in tr+va}):
  a=[r for r in tr if r['bucket']==b];v=[r for r in va if r['bucket']==b]
  out['buckets'][b]={'train_rows':len(a),'unique_conversations':len({key(r['messages']) for r in a}),'unique_user_turn_texts':len({u for r in a for u in users(r)}),'val_rows':len(v),'sample_train_ids':[r['id'] for r in a[:3]]}
 for label,field in [('messages',lambda r:key(r['messages'])),('user_turn',lambda r:None)]:
  aa={field(r) for r in tr} if label=='messages' else {u for r in tr for u in users(r)}
  vv={field(r) for r in va} if label=='messages' else {u for r in va for u in users(r)}
  out['cross_split']['core_'+label]={'overlap':len(aa&vv),'texts':list(sorted(aa&vv))}
 byprompt=defaultdict(list)
 for r in tr:
  byprompt[prompts(r)].append(r)
 out['same_prompt_different_targets']=[{'ids':list(dict.fromkeys(r['id'] for r in rs)),'target_variants':len({key([m for m in r['messages'] if m['role']=='assistant']) for r in rs})} for rs in byprompt.values() if len({key([m for m in r['messages'] if m['role']=='assistant']) for r in rs})>1]
 calls=[];bad=[];sequences=Counter();examples=defaultdict(list)
 for r in tr:
  seq=[]
  for m in r['messages']:
   if m['role']!='assistant':continue
   for text in re.findall(r'<tool_call>(.*?)</tool_call>',m['content'],re.S):
    try:c=json.loads(text)
    except Exception:bad.append(r['id']);continue
    calls.append((r['id'],c));seq.append(c.get('name','MISSING'))
  sequences[' -> '.join(seq) if seq else 'NO_CALL']+=1
  if len(examples[r['bucket']])<3:examples[r['bucket']].append({'id':r['id'],'users':users(r),'tool_sequence':seq})
 out['tool_calls']={'count':len(calls),'names':dict(Counter(c.get('name') for _,c in calls)),'bad_json_ids':bad,'sequence_rows':dict(sequences)}
 out['web_queries']=[{'id':i,'arguments':c.get('arguments')} for i,c in calls if c.get('name')=='web_search']
 advval=data['adversarial_sft_val'];dpo=data['adversarial_dpo_pairs']
 out['cross_split']['adversarial_val_in_dpo']=[{'sft_val_id':v['id'],'dpo_id':d['id'],'chosen_identical':d['chosen']==[m for m in v['messages'] if m['role']=='assistant']} for v in advval for d in dpo if d['prompt']==[m for m in v['messages'] if m['role'] in ('user','system')]]
 out['bucket_examples']=dict(examples)
 return out
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--data',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();a.out.parent.mkdir(parents=True,exist_ok=True);a.out.write_text(json.dumps(audit(a.data),ensure_ascii=False,indent=2)+'\n')
