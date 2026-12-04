"""Bounded CPU-only bilingual pilot. Original model/assets never overwritten."""
import json,os,random,sys,hashlib
from pathlib import Path
import torch
from transformers import AutoModelForCausalLM,AutoTokenizer,Trainer,TrainingArguments,set_seed
from peft import LoraConfig,get_peft_model
import aaip2_run as p
from aaip.training.durable import DraftStore
from aaip.training.train_sft import _tokenize_split
from aaip.training.loss_masking import QwenSFTDataCollator
from aaip.tools.contracts import get_compact_tool_schemas
from aaip.eval.golden_250_runner import _extract_tool_calls
SYSTEM='تو یک دستیار دقیق هستی. درخواست را انجام بده؛ پاسخ کوتاه، صحیح و به زبان درخواست باشد. فقط در صورت نیاز از ابزار مناسب استفاده کن.'
TOOLS=get_compact_tool_schemas(include_ask_user=False)
def make_data():
 rows=[]
 def add(pid,lang,q,a):rows.append({'id':pid,'language':lang,'messages':[{'role':'system','content':SYSTEM},{'role':'user','content':q},{'role':'assistant','content':a}]})
 for i in range(2,14):
  a=i;b=i+3
  add(f'sum-fa-{i}','fa',f'فقط حاصل {a} + {b} را بنویس.',str(a+b))
  add(f'sum-en-{i}','en',f'Write only the result of {a} + {b}.',str(a+b))
 for i,name in enumerate(['Leila','Reza','Nima','Sara','Hana','Amir','Dara','Mina']):
  age=20+i;out=json.dumps({'name':name,'age':age})
  add(f'json-fa-{i}','fa',f'فقط JSON با کلید name برابر {name} و age برابر عدد {age} بنویس.',out)
  add(f'json-en-{i}','en',f'Write only JSON with name equal to {name} and age equal to the number {age}.',out)
 for i,(fa,ans,en,eans) in enumerate([('بزرگ','کوچک','big','small'),('بالا','پایین','up','down'),('روشن','تاریک','light','dark'),('باز','بسته','open','closed'),('روز','شب','day','night'),('زود','دیر','early','late')]):
  add(f'word-fa-{i}','fa',f'متضاد «{fa}» را فقط با یک کلمه بنویس.',ans)
  add(f'word-en-{i}','en',f'Write only one word: the opposite of {en}.',eans)
 topics=[('arxiv','شبکه عصبی گراف','graph neural network'),('pubmed','تأثیر پیاده‌روی بر قند خون','walking blood glucose'),('code','Python dataclass','Python dataclass'),('scholar','سامانه‌های توزیع‌شده','distributed systems')]
 for i,(engine,fa,en) in enumerate(topics):
  for j in range(3):
   out='<tool_call>\n'+json.dumps({'name':'web_search','arguments':{'query':en,'engine_group':engine}},ensure_ascii=False)+'\n</tool_call>'
   add(f'route-fa-{i}-{j}','fa',f'در {engine} درباره {fa} جستجو کن.'+(' منبع مرتبط لازم است.' if j else ''),out)
   add(f'route-en-{i}-{j}','en',f'Search {engine} for {en}.'+(' Find relevant sources.' if j else ''),out)
 return rows

def tests():
 out=[]
 for lang in ['fa','en']:
  for a,b in [(31,12),(42,15)]:out.append({'id':f'{lang}-sum-{a}','language':lang,'q':f'فقط حاصل {a} + {b} را بنویس.' if lang=='fa' else f'Write only the result of {a} + {b}.','answer':str(a+b)})
  for name,age in [('Omid',39),('Tara',41)]:out.append({'id':f'{lang}-json-{name}','language':lang,'q':f'فقط JSON با کلید name برابر {name} و age برابر عدد {age} بنویس.' if lang=='fa' else f'Write only JSON with name equal to {name} and age equal to the number {age}.','json':{'name':name,'age':age}})
  for word,answer,en,eans in [('سرد','گرم','cold','hot'),('کند','سریع','slow','fast')]:out.append({'id':f'{lang}-word-{en}','language':lang,'q':f'متضاد «{word}» را فقط با یک کلمه بنویس.' if lang=='fa' else f'Write only one word: the opposite of {en}.','answer':answer if lang=='fa' else eans})
  for engine,fa,en in [('arxiv','روش‌های تشخیص گوینده','speaker recognition'),('pubmed','تأثیر ورزش بر افسردگی','exercise depression'),('code','Java records','Java records'),('scholar','آموزش مشارکتی','collaborative learning')]:out.append({'id':f'{lang}-route-{engine}','language':lang,'q':f'در {engine} درباره {fa} جستجو کن.' if lang=='fa' else f'Search {engine} for {en}.','engine':engine,'query_terms':en.lower().split()})
 return out

def evaluate(model,tok,items):
 model.eval();records=[];counts={'fa':0,'en':0,'routing':0}
 for item in items:
  msgs=[{'role':'system','content':SYSTEM},{'role':'user','content':item['q']}]
  ids=tok.apply_chat_template(msgs,tools=TOOLS,tokenize=True,add_generation_prompt=True,return_tensors='pt')
  with torch.inference_mode():generated=model.generate(ids,attention_mask=torch.ones_like(ids),max_new_tokens=80,do_sample=False,use_cache=True,pad_token_id=tok.pad_token_id)
  text=tok.decode(generated[0,ids.shape[1]:],skip_special_tokens=True).strip();calls=_extract_tool_calls(text);ok=False
  if 'engine' in item:
   ok=any(c.get('name')=='web_search' and c.get('arguments',{}).get('engine_group')==item['engine'] and all(t in str(c.get('arguments',{}).get('query','')).lower() for t in item['query_terms']) for c in calls)
  elif 'json' in item:
   try:ok=json.loads(text)==item['json']
   except ValueError:pass
  else:ok=text.lower().translate(str.maketrans('۰۱۲۳۴۵۶۷۸۹','0123456789'))==item['answer'].lower()
  if generated.shape[1]-ids.shape[1]>=80:ok=False
  counts[item['language']]+=int(ok)
  if 'engine' in item:counts['routing']+=int(ok)
  records.append({'item':item,'output':text,'passed':bool(ok)})
 return {'counts':counts,'records':records,'per_language_total':10}

def main():
 set_seed(42);torch.set_num_threads(4);torch.set_num_interop_threads(1)
 assert os.environ['PILOT_RELEASE_ID']!='468938755', 'pilot assets must be isolated'
 original=DraftStore('468938755');pilot=DraftStore(os.environ['PILOT_RELEASE_ID']);root=p.WORK/'bilingual-pilot';root.mkdir(parents=True,exist_ok=True)
 original.restore_directory('merged-fp16.tar',root)
 base=root/'merged_fp16';tok=AutoTokenizer.from_pretrained(base);model=AutoModelForCausalLM.from_pretrained(base,dtype=torch.float32,attn_implementation='eager');model.config.use_cache=False
 rows=make_data();items=tests();train_prompts={r['messages'][1]['content'] for r in rows}
 golden={json.loads(l)['prompt'] for l in (p.ROOT/'eval/golden_eval_250.jsonl').read_text().splitlines()}
 assert not train_prompts.intersection(golden);assert not train_prompts.intersection(i['q'] for i in items)
 dataset_path=root/'train.jsonl';dataset_path.write_text('\n'.join(json.dumps(r,ensure_ascii=False) for r in rows)+'\n')
 (root/'heldout.json').write_text(json.dumps(items,ensure_ascii=False,indent=2))
 before=evaluate(model,tok,items);print('PILOT_BEFORE',before['counts'],flush=True)
 (root/'before.json').write_text(json.dumps(before,ensure_ascii=False,indent=2))
 evidence=root/'evidence';evidence.mkdir(exist_ok=True)
 for name in ['train.jsonl','heldout.json','before.json']:(evidence/name).write_bytes((root/name).read_bytes())
 pilot.upload_directory(evidence,'pilot-before-evidence.tar')
 features,stats=_tokenize_split(rows,tok,max_length=1536,verify_first=True);assert len(features)==len(rows)
 class Dataset(torch.utils.data.Dataset):
  def __len__(self):return len(features)
  def __getitem__(self,i):return {k:features[i][k] for k in ['input_ids','attention_mask','labels']}
 model=get_peft_model(model,LoraConfig(r=8,lora_alpha=16,lora_dropout=0.0,target_modules=['q_proj','v_proj'],task_type='CAUSAL_LM'))
 args=TrainingArguments(output_dir=str(root/'trainer'),use_cpu=True,per_device_train_batch_size=1,gradient_accumulation_steps=2,max_steps=24,learning_rate=0.0002,warmup_steps=2,lr_scheduler_type='linear',logging_steps=1,save_strategy='no',report_to=[],seed=42,data_seed=42,dataloader_num_workers=0,optim='adamw_torch',bf16=False,fp16=False)
 trainer=Trainer(model=model,args=args,train_dataset=Dataset(),data_collator=QwenSFTDataCollator(pad_token_id=tok.pad_token_id));result=trainer.train();assert trainer.state.global_step==24
 model.config.use_cache=True;after=evaluate(model,tok,items)
 model.save_pretrained(root/'adapter-pilot');tok.save_pretrained(root/'adapter-pilot')
 passed=after['counts']['fa']>=before['counts']['fa']+2 and after['counts']['en']>=before['counts']['en'] and after['counts']['routing']>=before['counts']['routing']
 report={'before':before,'after':after,'tokenization':stats,'steps':trainer.state.global_step,'train_result':result.metrics,'pilot_gate_passed':passed,'release_approved':False,'train_sha256':hashlib.sha256(dataset_path.read_bytes()).hexdigest(),'gate':'fa +2 or more; en no decline; routing no decline; never release certification'}
 (root/'report.json').write_text(json.dumps(report,ensure_ascii=False,indent=2));(evidence/'report.json').write_bytes((root/'report.json').read_bytes());pilot.upload_directory(evidence,'bilingual-pilot-evidence.tar');pilot.upload_directory(root/'adapter-pilot','adapter-pilot.tar')
 aggregate={k:v for k,v in report.items() if k not in ['before','after']};aggregate['before']=before['counts'];aggregate['after']=after['counts']
 public=p.ROOT/'public_reports';public.mkdir(exist_ok=True);(public/'bilingual-pilot.json').write_text(json.dumps(aggregate,indent=2))
 print('PILOT_COMPLETE',json.dumps(aggregate),flush=True)
 if not passed:raise SystemExit('PILOT_BLOCKED: no expansion to long training')
if __name__=='__main__':main()
