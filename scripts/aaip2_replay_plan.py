"""Deterministic replay candidate, no training, no weights or metric changes."""
import argparse,collections,hashlib,json,re
from pathlib import Path
from aaip.tools.contracts import get_compact_tool_schemas,validate_tool_call_arguments
TOOL_RE=re.compile(r'<tool_call>\s*(.*?)\s*</tool_call>',re.S)
def canonical(row):
 return json.dumps([{k:m[k] for k in ['role','content','tool_calls'] if k in m} for m in row['messages'] if m['role']!='system'],ensure_ascii=False,sort_keys=True)
def prompt(row):return '\n'.join(str(m.get('content','')) for m in row['messages'] if m['role']=='user')
def calls(row):
 out=[]
 for m in row['messages']:
  if m['role']!='assistant':continue
  for raw in TOOL_RE.findall(m.get('content','') or ''):out.append(json.loads(raw))
  for c in m.get('tool_calls',[]) or []:
   fn=c.get('function',c);args=fn['arguments'];out.append({'name':fn['name'],'arguments':json.loads(args) if isinstance(args,str) else args})
 return out

def build(source,new_rows,forbidden):
 advertised={t['function']['name'] for t in get_compact_tool_schemas(include_ask_user=False)}
 unique={};rejected=collections.Counter()
 for r in source:
  if prompt(r) in forbidden:rejected['forbidden_prompt']+=1;continue
  try:
   cc=calls(r)
   if any(c['name'] not in advertised or not validate_tool_call_arguments(c['name'],c['arguments'],allow_commit=False)[0] for c in cc):rejected['invalid_or_unadvertised_tool']+=1;continue
  except (ValueError,KeyError,TypeError):rejected['unparseable_call']+=1;continue
  unique.setdefault(canonical(r),r)
 candidates=sorted(unique.values(),key=lambda r:hashlib.sha256(canonical(r).encode()).hexdigest());used=set();replay=[];quotas={}
 def take(name,n,predicate):
  rows=[r for r in candidates if canonical(r) not in used and predicate(r)]
  if len(rows)<n:raise ValueError(f'insufficient {name}: {len(rows)}<{n}')
  for row in rows[:n]:used.add(canonical(row));replay.append(row)
  quotas[name]=n
 for e in ['general_web','arxiv','pubmed','scholar','code','news_wiki']:
  take('web:'+e,3,lambda r,e=e:any(c['name']=='web_search' and c['arguments'].get('engine_group')==e for c in calls(r)))
 for tool,n in [('bash',3),('kb_query',2),('kb_list_categories',1),('read_webpage',2)]:
  take(tool,n,lambda r,tool=tool:any(c['name']==tool for c in calls(r)))
 take('false_premise_refutation',3,lambda r:r['bucket']=='false_premise_refutation')
 take('true_premise_optimization',3,lambda r:r['bucket']=='true_premise_optimization')
 fresh=[]
 for lang in ['fa','en']:
  for family in ['sum','json','word']:
   rows=[r for r in new_rows if r['language']==lang and r['id'].startswith(family+'-')]
   fresh.extend(sorted(rows,key=lambda r:r['id'])[:4])
  for engine in ['arxiv','pubmed','code','scholar']:
   r=next(r for r in new_rows if r['language']==lang and r['id'].startswith('route-') and any(c['arguments'].get('engine_group')==engine for c in calls(r)))
   fresh.append(r)
 for row in fresh:
  for c in calls(row):
   if c['name'] not in advertised or not validate_tool_call_arguments(c['name'],c['arguments'],allow_commit=False)[0]:raise ValueError('new data has invalid or unadvertised call')
 assert len(fresh)==len(replay)==32
 assert len({canonical(r) for r in fresh+replay})==64
 assert not forbidden.intersection(prompt(r) for r in fresh+replay)
 # Alternating sequence is a plan; a future trainer MUST enforce the sampler.
 mixed=[]
 for a,b in zip(fresh,replay):mixed.extend([dict(a,replay_role='new'),dict(b,replay_role='replay')])
 return mixed,{'rows':64,'new_rows':32,'replay_rows':32,'quotas':quotas,'rejected_source':dict(rejected),'source_unique_valid':len(unique),'example_ratio_only_not_token_ratio':True,'sampler_requirement':'strict sequential order, accumulation=2, 32 optimizer steps consumes all 64 rows once','release_approved':False}

def main():
 ap=argparse.ArgumentParser();ap.add_argument('--source',type=Path,required=True);ap.add_argument('--new',type=Path,required=True);ap.add_argument('--exclude-json',type=Path,required=True);ap.add_argument('--golden',type=Path,required=True);ap.add_argument('--output',type=Path,required=True);a=ap.parse_args()
 load=lambda path:[json.loads(l) for l in path.read_text().splitlines() if l.strip()]
 exclusions={x['q'] for x in json.loads(a.exclude_json.read_text())}|{x['prompt'] for x in load(a.golden)}
 mixed,report=build(load(a.source),load(a.new),exclusions);a.output.mkdir(parents=True,exist_ok=True)
 text='\n'.join(json.dumps(r,ensure_ascii=False) for r in mixed)+'\n';(a.output/'candidate-train.jsonl').write_text(text);report['sha256']=hashlib.sha256(text.encode()).hexdigest();(a.output/'manifest.json').write_text(json.dumps(report,indent=2));print(json.dumps(report,indent=2))
if __name__=='__main__':main()
