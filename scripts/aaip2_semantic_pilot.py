"""Frozen bounded semantic-routing experiment. A passing pilot is NOT a release."""
import os,json,hashlib,time,random
from pathlib import Path
from collections import Counter,defaultdict
import numpy as np
import torch
from transformers import AutoModelForCausalLM,AutoTokenizer,set_seed,get_linear_schedule_with_warmup
from peft import LoraConfig,get_peft_model
import aaip2_run as p
from aaip.training.durable import DraftStore
from aaip.training.loss_masking import build_masked_example
from aaip.training.paired_objective import backward_equal_pair
from aaip.tools.contracts import validate_tool_call_arguments
from aaip.eval.golden_250_runner import _extract_tool_calls
from aaip2_replay_plan import canonical,prompt,calls
from aaip2_bilingual_pilot import tests,TOOLS,SYSTEM
from aaip2_replay_pilot import routing_controls
from aaip2_semantic_data import build,ENGINES

def gate(before,after):
 b=before['dev']['counts'];a=after['dev']['counts'];c=after['control']['counts']
 return c['routing']>=max(12,before['control']['counts']['routing']) and c['fa']>=4 and c['en']>=4 and after['control']['full_contrast_groups']>=1 and all(a[k]>=b[k] for k in ['fa','en','routing'])

def replay_rows(source,forbidden):
 unique={}
 for r in source:
  if prompt(r) in forbidden:continue
  try:cc=calls(r)
  except (ValueError,KeyError,TypeError):continue
  if any(c['name']=='ask_user' or not validate_tool_call_arguments(c['name'],c['arguments'])[0] for c in cc):continue
  unique.setdefault(canonical(r),r)
 pool=sorted(unique.values(),key=lambda r:hashlib.sha256(canonical(r).encode()).hexdigest());chosen=[];used=set()
 def take(n,fn):
  eligible=[r for r in pool if canonical(r) not in used and fn(r)];assert len(eligible)>=n
  for r in eligible[:n]:used.add(canonical(r));chosen.append(r)
 for e in ENGINES:take(2,lambda r,e=e:any(c['name']=='web_search' and c['arguments'].get('engine_group')==e for c in calls(r)))
 for tool,n in [('bash',3),('kb_query',2),('kb_list_categories',1),('read_webpage',2)]:take(n,lambda r,tool=tool:any(c['name']==tool for c in calls(r)))
 for bucket in ['false_premise_refutation','true_premise_optimization']:take(2,lambda r,bucket=bucket:r['bucket']==bucket)
 assert len(chosen)==24
 return chosen

def evaluate(model,tok,items,evidence,label):
 model.eval();records=[];counts={'fa':0,'en':0,'routing':0};groups=defaultdict(list)
 for item in items:
  ids=tok.apply_chat_template([{'role':'system','content':SYSTEM},{'role':'user','content':item['q']}],tools=TOOLS,tokenize=True,add_generation_prompt=True,return_tensors='pt')
  with torch.inference_mode():out=model.generate(ids,attention_mask=torch.ones_like(ids),max_new_tokens=192,do_sample=False,num_beams=1,use_cache=True,pad_token_id=tok.pad_token_id)
  new=out[0,ids.shape[1]:];text=tok.decode(new,skip_special_tokens=True).strip();cc=_extract_tool_calls(text);cap=len(new)>=192;engine=False;ok=False
  valid=[c for c in cc if c.get('name')=='web_search' and validate_tool_call_arguments('web_search',c.get('arguments',{}))[0]]
  if 'engine' in item:
   engine=any(c['arguments']['engine_group']==item['engine'] for c in valid)
   ok=any(c['arguments']['engine_group']==item['engine'] and all(t.lower() in c['arguments']['query'].lower() for t in item['query_terms']) for c in valid)
  elif 'json' in item:
   try:ok=json.loads(text)==item['json']
   except ValueError:pass
  else:ok=text.lower().translate(str.maketrans('۰۱۲۳۴۵۶۷۸۹','0123456789'))==item['answer'].lower()
  ok=bool(ok and not cap);counts[item['language']]+=int(ok)
  if 'engine' in item:counts['routing']+=int(ok)
  if 'contrast_group' in item:groups[item['contrast_group']].append(ok)
  records.append({'item':item,'output':text,'calls':cc,'valid_web_call':bool(valid),'engine_correct':engine,'passed':ok,'cap_hit':cap,'new_tokens':len(new)})
  result={'counts':counts,'records':records,'full_contrast_groups':sum(len(v)==6 and all(v) for v in groups.values()),'groups':{k:{'passed':sum(v),'total':len(v)} for k,v in groups.items()}}
  (evidence/(label+'.json')).write_text(json.dumps(result,ensure_ascii=False,indent=2))
  print('SEM_EVAL',label,item['id'],ok,'cap',cap,flush=True)
 return result

def main(field_mode=False):
 set_seed(42);torch.set_num_threads(4);torch.set_num_interop_threads(1);assert not torch.cuda.is_available()
 rid=os.environ['SEMANTIC_RELEASE_ID'];assert rid not in ['468938755','469261493','469464809']
 assert not field_mode or rid!='469571396'
 store=DraftStore(rid);work=p.WORK/('field-pilot' if field_mode else 'semantic-pilot');work.mkdir(parents=True,exist_ok=True)
 evidence=p.ROOT/'public_reports'/('field-pilot' if field_mode else 'semantic-pilot');evidence.mkdir(parents=True,exist_ok=True)
 source=DraftStore('468938755');source.restore_directory('merged-fp16.tar',work);source.restore_directory('data.tar',work)
 train,control=build();dev=tests();golden={json.loads(l)['prompt'] for l in (p.ROOT/'eval/golden_eval_250.jsonl').read_text().splitlines()}
 forbidden=golden|{r['q'] for r in train+control+dev+routing_controls()}
 replay=replay_rows([json.loads(l) for l in (work/'data/core_sft_train.jsonl').read_text().splitlines() if l.strip()],forbidden)
 rows=[]
 for n,r in zip(train,replay):rows.extend([dict(n,replay_role='new'),dict(r,replay_role='replay')])
 assert len(rows)==48 and len({canonical(r) for r in rows})==48
 assert not {prompt(r) for r in rows}&{r['q'] for r in control+dev}
 tok=AutoTokenizer.from_pretrained(work/'merged_fp16')
 features=[build_masked_example(r['messages'],tok,tools=TOOLS,max_length=1600,verify_against_template=True) for r in rows]
 assert all(f is not None for f in features)
 audit={'rows':48,'max_input_tokens':max(len(f['input_ids']) for f in features),'max_length':1600,'supervised_by_role':dict(Counter()),'rows_dropped':0,'objective':'equal example pair, 0.5 each'}
 field_specs={}
 if field_mode:
  from aaip.training.loss_masking import render_qwen_chatml_with_spans
  from aaip2_fit_metrics import field_positions
  for i in range(0,len(rows),2):
   text,spans=render_qwen_chatml_with_spans(rows[i]['messages'],tools=TOOLS)
   encoded=tok(text,add_special_tokens=False,return_offsets_mapping=True)
   assert encoded['input_ids']==features[i]['input_ids']
   valid=[j for j in range(1,len(encoded['input_ids'])) if features[i]['labels'][j]!=-100]
   engine,_=field_positions(text,encoded['offset_mapping'],spans,'engine_group');query,_=field_positions(text,encoded['offset_mapping'],spans,'query')
   assert set(engine+query)<=set(valid) and not set(engine)&set(query)
   field_specs[i]=(valid,[valid.index(j) for j in engine],[valid.index(j) for j in query])
  audit['new_objective']='0.5 engine mean CE + 0.25 query mean CE + 0.25 remaining assistant mean CE; full vocabulary'
 audit['supervised_by_role']={role:sum(sum(x!=-100 for x in f['labels'][1:]) for r,f in zip(rows,features) if r['replay_role']==role) for role in ['new','replay']}
 (evidence/'preflight.json').write_text(json.dumps(audit,indent=2))
 (evidence/'train.jsonl').write_text('\n'.join(json.dumps(r,ensure_ascii=False) for r in rows)+'\n');(evidence/'controls.json').write_text(json.dumps(control,ensure_ascii=False,indent=2))
 model=AutoModelForCausalLM.from_pretrained(work/'merged_fp16',dtype=torch.float32,attn_implementation='eager');model.config.use_cache=False
 before={'control':evaluate(model,tok,control,evidence,'before-control'),'dev':evaluate(model,tok,dev,evidence,'before-dev')}
 field_before_tf=None
 if field_mode:
  from aaip2_fit_probe import teacher_forced
  field_before_tf=teacher_forced(model,tok,train,evidence/'field-before-train-tf.json')
 if field_mode:
  # Exact training rows/replay/order and controls must match the previous semantic pilot.
  DraftStore('469571396').restore_directory('semantic-evidence.tar',work/'previous')
  previous=work/'previous/semantic-pilot'
  assert (previous/'train.jsonl').read_bytes()==(evidence/'train.jsonl').read_bytes()
  assert json.loads((previous/'controls.json').read_text())==control
  audit['prior_training_rows_identical']=True
  (evidence/'preflight.json').write_text(json.dumps(audit,indent=2))
 (evidence/'before.json').write_text(json.dumps(before,ensure_ascii=False,indent=2));store.upload_directory(evidence,'semantic-before.tar')
 model=get_peft_model(model,LoraConfig(r=8,lora_alpha=16,lora_dropout=0.,target_modules=['q_proj','v_proj'],task_type='CAUSAL_LM'))
 params=[v for v in model.parameters() if v.requires_grad];opt=torch.optim.AdamW(params,lr=1e-4,weight_decay=.01);sched=get_linear_schedule_with_warmup(opt,num_warmup_steps=2,num_training_steps=24)
 losses=[];start=time.monotonic()
 def forward(i):
  if field_mode and i%2==0:
   from aaip.training.field_objective import field_balanced_loss
   from aaip2_fit_metrics import selected_cross_entropy
   valid,engine,query=field_specs[i];feat=features[i]
   ids=torch.tensor([feat['input_ids']],dtype=torch.long)
   logits=model(input_ids=ids,attention_mask=torch.ones_like(ids),logits_to_keep=torch.tensor([j-1 for j in valid]),use_cache=False).logits
   return field_balanced_loss(selected_cross_entropy(logits,feat['input_ids'],valid),engine,query)
  return model(**{k:torch.tensor([features[i][k]],dtype=torch.long) for k in ['input_ids','attention_mask','labels']},use_cache=False).loss
 for step in range(24):
  model.train();opt.zero_grad(set_to_none=True);loss=backward_equal_pair(lambda:forward(step*2),lambda:forward(step*2+1));torch.nn.utils.clip_grad_norm_(params,1.);opt.step();sched.step();losses.append(loss)
  print('SEM_STEP',step+1,loss,flush=True)
  if step==11:
   ck=work/'semantic-midpoint';model.save_pretrained(ck);torch.save({'step':12,'optimizer':opt.state_dict(),'scheduler':sched.state_dict(),'torch_rng':torch.get_rng_state(),'python_rng':random.getstate(),'numpy_rng':np.random.get_state()},ck/'training_state.pt');store.upload_directory(ck,'semantic-midpoint.tar')
 train_seconds=time.monotonic()-start
 after={'control':evaluate(model,tok,control,evidence,'after-control'),'dev':evaluate(model,tok,dev,evidence,'after-dev')}
 passed=gate(before,after)
 train_fit=None
 field_after_tf=None
 if field_mode:
  train_fit=evaluate(model,tok,train,evidence,'after-train-fit')
  field_after_tf=teacher_forced(model,tok,train,evidence/'field-after-train-tf.json')
  passed=passed and sum(r['engine_correct'] for r in train_fit['records'])>=20 and train_fit['counts']['routing']>=12
 report={'before':before,'after':after,'pilot_gate_passed':passed,'release_approved':False,'steps':24,'losses':losses,'train_seconds':train_seconds,'preflight':audit,'base_release':'468938755','gate':'control strict >= max(12,before), fa/en >=4 each, >=1 full six-engine contrast group, no dev fa/en/routing decline; pilot only','recipe':'CPU fp32 qv LoRA r8 alpha16 lr1e-4 dropout0 seed42 linear warmup2 clip1 wd.01; 24 steps of new+replay equal-example losses','limitations':'synthetic authored controls, limited topics; no independent human label review; scorer not semantic search-quality judgment; not a pure data-only causal ablation'}
 if field_mode:report.update({'experiment':'field-balanced-v1','train_fit':train_fit,'field_before_train_tf':field_before_tf,'field_after_train_tf':field_after_tf,'gate_addition':'train engine correct >=20/24 and train strict >=12/24; inherited semantic control/dev gate unchanged','only_training_recipe_change':'new-branch loss partition; data/order/seed/base/lr/steps/LoRA/replay identical to semantic-v1'})
 (evidence/'report.json').write_text(json.dumps(report,ensure_ascii=False,indent=2));model.save_pretrained(work/'semantic-adapter');tok.save_pretrained(work/'semantic-adapter');store.upload_directory(evidence,'semantic-evidence.tar');store.upload_directory(work/'semantic-adapter','semantic-adapter.tar')
 print('SEM_COMPLETE',passed,{k:v['counts'] for k,v in before.items()},{k:v['counts'] for k,v in after.items()},flush=True)
 if not passed:raise SystemExit('SEMANTIC_PILOT_BLOCKED: do not expand')
if __name__=='__main__':main()
