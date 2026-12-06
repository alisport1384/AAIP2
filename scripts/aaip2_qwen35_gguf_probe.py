"""CPU Q4 official-model screening. No training, no production model switch.
Two declared conditions: unchanged project protocol; native protocol alignment.
Native alignment changes representation only, never query/answer expectations.
"""
import copy,hashlib,json,re,subprocess,time,platform,os
from pathlib import Path
from collections import defaultdict
from jinja2.sandbox import ImmutableSandboxedEnvironment
from aaip.data.targeted_skills import records,score
from aaip.data.epistemic_dataset_builder import build_synthetic_direct_answer_rows
from aaip.tools.contracts import get_compact_tool_schemas
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'experiments/qwen35_official_v1'
RUNTIME=Path(os.environ.get('QWEN35_RUNTIME','/home/user/qwen35-runtime/.cache/build/bin/llama-completion'))
MODEL=Path(os.environ.get('QWEN35_GGUF','/home/user/qwen35-runtime/.cache/model.gguf'))
TIME=os.environ.get('GNU_TIME','/home/user/qwen35-runtime/.cache/time/usr/bin/time')
OLD='فراخوانی ابزار فقط با JSON معتبر داخل <tool_call>{"name":...,"arguments":{...}}</tool_call>.'
NEW='فراخوانی ابزار فقط با قالب بومی ابزار معرفی‌شده در همین پیام؛ نام و مقادیر پارامترها دقیقاً مطابق schema باشند.'

def to_native(messages):
 result=[]
 for msg in copy.deepcopy(messages):
  if msg['role']=='system':msg['content']=msg['content'].replace(OLD,NEW)
  elif msg['role']=='assistant':
   match=re.fullmatch(r'<tool_call>\s*(.*?)\s*</tool_call>',msg['content'],re.S)
   if match:
    obj=json.loads(match[1]);msg={'role':'assistant','content':'','tool_calls':[{'type':'function','function':obj}]}
  elif msg['role']=='user' and msg['content'].startswith('<tool_response>'):
   match=re.fullmatch(r'<tool_response>\s*(.*?)\s*</tool_response>',msg['content'],re.S)
   if match:msg={'role':'tool','content':match[1]}
  result.append(msg)
 return result

def normalize_call(text):
 """Strict one native call only. No inferred parameters or removed commentary."""
 if len(re.findall(r'<tool_call>',text))!=1:return text
 match=re.fullmatch(r'\s*<tool_call>\s*<function=([A-Za-z_][A-Za-z_0-9]*)>\s*(.*?)\s*</function>\s*</tool_call>\s*',text,re.S)
 if not match:return text
 args={};body=match[2];pattern=r'<parameter=([A-Za-z_][A-Za-z_0-9]*)>\s*(.*?)\s*</parameter>'
 if re.sub(pattern,'',body,flags=re.S).strip():return text
 for p in re.finditer(pattern,body,re.S):
  if p[1] in args:return text
  args[p[1]]=p[2].strip()
 return '<tool_call>'+json.dumps({'name':match[1],'arguments':args},ensure_ascii=False)+'</tool_call>'

def main():
 OUT.mkdir(exist_ok=True,parents=True);save=lambda n,o:(OUT/(n+'.json')).write_text(json.dumps(o,ensure_ascii=False,indent=2)+'\n')
 env=ImmutableSandboxedEnvironment(trim_blocks=True,lstrip_blocks=True)
 env.filters['tojson']=lambda obj,**kw:json.dumps(obj,ensure_ascii=False,**kw)
 def raise_exc(x):raise ValueError(x)
 env.globals['raise_exception']=raise_exc
 tmpl=env.from_string((OUT/'chat_template.jinja').read_text());tools=get_compact_tool_schemas(include_ask_user=True)
 plan=json.loads((ROOT/'experiments/targeted_comparison_v1/plan.json').read_text());ids=set(plan['retention_ids'])
 ret={r['id']:r for r in build_synthetic_direct_answer_rows(repeats=4) if r['id'] in ids};assert len(ret)==6
 checks=[r for r in records() if r['split']=='dev']+[{'row':ret[i],'split':'retention','family':'retention_direct','evaluation':{'kind':'exact','text':ret[i]['messages'][-1]['content']}} for i in plan['retention_ids']]
 save('plan',{'model':'Qwen/Qwen3.5-0.8B official post-trained; GGML conversion Q4_0','runtime_commit':'a4e5552dbbb8128d5a3335b7dafba40a45a24eac','context':4096,'threads':2,'greedy':True,'max_new_tokens':128,'conditions':['unchanged_project','native_aligned'],'checks_per_condition':24,'updates':0,'host_architecture':platform.machine(),'caveat':'Native aligned edits tool-format system instruction and serializes history natively, with identical task/answer criteria. Q4 llama.cpp x64 is not FP32 Transformers or ARMv7 proof.'})
 result=[];start=time.monotonic()
 for condition in ['unchanged_project','native_aligned']:
  for item in checks:
   name=condition+'--'+item['row']['id'];messages=item['row']['messages'][:-1]
   if condition=='native_aligned':messages=to_native(messages)
   prompt=tmpl.render(messages=messages,tools=tools,add_generation_prompt=True,enable_thinking=False)
   promptpath=OUT/'prompts'/f'{name}.txt';promptpath.parent.mkdir(exist_ok=True);promptpath.write_text(prompt)
   cmd=[str(RUNTIME),'-m',str(MODEL),'-f',str(promptpath),'-n','128','-c','4096','-t','2','--temp','0','--seed','42','--repeat-penalty','1.0','-no-cnv','--no-display-prompt','--simple-io','--no-warmup']
   tick=time.monotonic();p=subprocess.run([TIME,'-v']+cmd,text=True,capture_output=True,timeout=180);elapsed=time.monotonic()-tick
   logpath=OUT/'logs'/f'{name}.txt';logpath.parent.mkdir(exist_ok=True);logpath.write_text(p.stderr)
   if p.returncode:raise RuntimeError(f'{name} exit {p.returncode}: {p.stderr[-2000:]}')
   text=p.stdout.strip();text=re.sub(r'\s*\[end of text\]\s*$','',text).strip()
   gen=re.search(r'(?m)^.*?eval time\s*=.*?/\s*(\d+)\s+runs',p.stderr);tokens=int(gen[1])+1 if gen else None
   cap=tokens is None or tokens>=128
   rss=re.search(r'Maximum resident set size \(kbytes\): (\d+)',p.stderr)
   normalized=normalize_call(text)
   row={'id':item['row']['id'],'split':item['split'],'family':item['family'],'condition':condition,'output':text,'normalized_output':normalized,'tokens_estimated_from_eval_runs':tokens,'cap_hit':cap,'seconds_including_load':elapsed,'peak_rss_kib':int(rss[1]) if rss else None,'input_sha256':hashlib.sha256(prompt.encode()).hexdigest(),'strict':score(item,text,cap),'native_normalized':score(item,normalized,cap)}
   result.append(row);save('progress',result);print('PROBE',condition,row['id'],row['strict']['passed'],row['native_normalized']['passed'],tokens,flush=True)
 summary=defaultdict(lambda:{'total':0,'strict_pass':0,'native_normalized_pass':0,'cap_hits':0})
 for r in result:
  for key in [r['condition']+'/'+r['split'],r['condition']+'/'+r['split']+'/'+r['family']]:
   d=summary[key];d['total']+=1;d['strict_pass']+=int(r['strict']['passed']);d['native_normalized_pass']+=int(r['native_normalized']['passed']);d['cap_hits']+=int(r['cap_hit'])
 save('report',{'records':result,'summary':dict(summary),'generations':len(result),'training_updates':0,'seconds':time.monotonic()-start,'release_approved':False,'production_weights_changed':False});print('COMPLETE',dict(summary),flush=True)
if __name__=='__main__':main()
