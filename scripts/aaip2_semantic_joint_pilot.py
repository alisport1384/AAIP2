"""Bounded CPU route/direct/instruction candidate; no export or release."""
import os,json,time,math,hashlib
import torch
from transformers import AutoModelForCausalLM,AutoTokenizer,set_seed
from peft import LoraConfig,get_peft_model
import aaip2_run as p
from aaip.training.durable import DraftStore
from aaip.training.loss_masking import build_masked_example,render_qwen_chatml_with_spans
from aaip.training.field_objective import field_balanced_loss
from aaip2_fit_metrics import field_positions,selected_cross_entropy
from aaip2_native_query_data import build
from aaip2_retention_data import build as retention_data
from aaip2_retention_plan import retention_gates
from aaip2_semantic_joint_data import build as joint_data,plan
from aaip2_bilingual_pilot import TOOLS,tests,SYSTEM
from aaip2_semantic_pilot import evaluate
from aaip2_transfer_eval import score
from aaip2_instruction_matrix import score as instruction_score

def main():
 set_seed(42);torch.set_num_threads(4);torch.set_num_interop_threads(1);assert not torch.cuda.is_available()
 store=DraftStore(os.environ['JOINT_RELEASE_ID']);assert store.release_id not in ['468938755','470008914','470100956']
 work=p.WORK/'semantic-joint';work.mkdir(parents=True,exist_ok=True);out=p.ROOT/'public_reports/semantic-joint';out.mkdir(parents=True,exist_ok=True)
 def save(name,data): (out/(name+'.json')).write_text(json.dumps(data,ensure_ascii=False,indent=2))
 DraftStore('468938755').restore_directory('merged-fp16.tar',work)
 legacyheld=build()[2];data=joint_data();route=data['route'];direct=data['direct'];held=data['held'];ret_held=retention_data()[1];schedule=plan();controls=[dict(r,slice='controls') for r in tests() if 'engine' not in r]
 probe=[r for r in route if r['topic_group']=='hand']+[r for r in direct if '-sum-14' in r['id'] or '-json-Roya' in r['id'] or '-word-happy' in r['id']];items=probe+held+controls;assert len(items)==54
 kinds=['route','extract','intent','direct','echo'];offsets={};rows=[]
 for k in kinds:offsets[k]=len(rows);rows+=data[k]
 assert len(rows)==344
 train_q={r['q'] for r in rows};assert len(train_q)==344 and not train_q&{r['q'] for r in held+controls+ret_held+data['auxheld']+legacyheld}
 golden={json.loads(l)['prompt'] for l in (p.ROOT/'eval/golden_eval_250.jsonl').read_text().splitlines()};assert not train_q&golden
 save('plan',schedule);save('items',items);save('retention-held',ret_held);(out/'train.jsonl').write_text('\n'.join(json.dumps(x,ensure_ascii=False) for x in rows)+'\n')
 tok=AutoTokenizer.from_pretrained(work/'merged_fp16');features=[]
 for row in rows:
  f=build_masked_example(row['messages'],tok,tools=TOOLS,max_length=1600,verify_against_template=True);assert f is not None
  pos=[i for i in range(1,len(f['labels'])) if f['labels'][i]!=-100];assert pos;spec=None
  if 'engine' in row:
   text,spans=render_qwen_chatml_with_spans(row['messages'],tools=TOOLS);enc=tok(text,add_special_tokens=False,return_offsets_mapping=True);assert enc['input_ids']==f['input_ids']
   e,_=field_positions(text,enc['offset_mapping'],spans,'engine_group');q,_=field_positions(text,enc['offset_mapping'],spans,'query');assert set(e+q)<=set(pos);spec=([pos.index(i) for i in e],[pos.index(i) for i in q])
  features.append((f,pos,spec))
 model=AutoModelForCausalLM.from_pretrained(work/'merged_fp16',dtype=torch.float32,attn_implementation='eager');model.config.use_cache=False;start=time.monotonic()
 def ev(label,rows):
  result=score(evaluate(model,tok,rows,out,label+'-raw'));save(label,result);return result
 def rev(label):
  model.eval();records=[];slices={}
  for tools_label,tools in [('with_tools',TOOLS),('no_tools',None)]:
   for item in ret_held:
    kw={'tools':tools} if tools else {};ids=tok.apply_chat_template([{'role':'system','content':SYSTEM},{'role':'user','content':item['q']}],tokenize=True,add_generation_prompt=True,return_tensors='pt',**kw)
    with torch.inference_mode():g=model.generate(ids,attention_mask=torch.ones_like(ids),max_new_tokens=64,do_sample=False,num_beams=1,use_cache=True,pad_token_id=tok.pad_token_id)
    new=g[0,ids.shape[1]:];text=tok.decode(new,skip_special_tokens=True).strip();sc=instruction_score(text,item['expected'],len(new)>=64);rec={'item':item,'tools':tools_label,'output':text,**sc};records.append(rec)
    k='/'.join([tools_label,item['language'],item['task']]);v=slices.setdefault(k,{'total':0,'exact':0,'cap_hits':0});v['total']+=1;v['exact']+=int(sc['exact']);v['cap_hits']+=int(sc['cap_hit']);print('RETENTION_EVAL',label,item['id'],tools_label,sc,flush=True)
  result={'records':records,'slices':slices};save(label,result);return result
 def auxev(label):
  model.eval();records=[];slices={}
  for item in data['auxheld']:
   ids=tok.apply_chat_template([{'role':'system','content':SYSTEM},{'role':'user','content':item['q']}],tools=TOOLS,tokenize=True,add_generation_prompt=True,return_tensors='pt')
   with torch.inference_mode():g=model.generate(ids,attention_mask=torch.ones_like(ids),max_new_tokens=64,do_sample=False,num_beams=1,use_cache=True,pad_token_id=tok.pad_token_id)
   new=g[0,ids.shape[1]:];text=tok.decode(new,skip_special_tokens=True).strip();sc=instruction_score(text,item['expected'],len(new)>=64);records.append({'item':item,'output':text,**sc});k=item['language']+'/'+item['task'];v=slices.setdefault(k,{'total':0,'exact':0,'cap_hits':0});v['total']+=1;v['exact']+=int(sc['exact']);v['cap_hits']+=int(sc['cap_hit']);print('JOINT_AUX',label,item['id'],sc,flush=True)
  result={'records':records,'slices':slices};save(label,result);return result
 before=ev('before',items);legacy_before=ev('legacy-before',legacyheld);rb=rev('retention-before');ab=auxev('aux-before');store.upload_directory(out,'joint-before.tar')
 model=get_peft_model(model,LoraConfig(r=8,lora_alpha=16,lora_dropout=0.,target_modules=['q_proj','v_proj'],task_type='CAUSAL_LM'));params=[v for v in model.parameters() if v.requires_grad];opt=torch.optim.AdamW(params,lr=.0003,weight_decay=0.);trace=[];train_start=time.monotonic()
 for step,batch in enumerate(schedule,1):
  # Hard budget applies between updates: never claim an interrupted run passed.
  if time.monotonic()-train_start>3300:raise TimeoutError('55 minute training budget exceeded before next step')
  model.train();opt.zero_grad(set_to_none=True);losses={k:[] for k in kinds}
  for kind,weight in [('route',.4/4),('extract',.2/2),('intent',.1/2),('direct',.15/2),('echo',.15/2)]:
   offset=offsets[kind]
   for idx in batch[kind]:
    f,pos,spec=features[offset+idx];ids=torch.tensor([f['input_ids'][:max(pos)+1]],dtype=torch.long);logits=model(input_ids=ids,attention_mask=torch.ones_like(ids),logits_to_keep=torch.tensor([i-1 for i in pos]),use_cache=False).logits
    ce=selected_cross_entropy(logits,f['input_ids'],pos);loss=field_balanced_loss(ce,*spec) if spec else ce.mean();assert torch.isfinite(loss);losses[kind].append(float(loss.detach()));(weight*loss).backward()
  assert all(v.grad is not None and torch.isfinite(v.grad).all() for v in params)
  norm=float(torch.nn.utils.clip_grad_norm_(params,1.));assert math.isfinite(norm) and norm>0;previous=[v.detach().clone() for v in params];opt.step();delta=math.sqrt(sum(float(((v.detach()-u).double()**2).sum()) for v,u in zip(params,previous)));assert math.isfinite(delta) and delta>0
  trace.append({'step':step,**{k:sum(v)/len(v) for k,v in losses.items()},'grad_norm_before_clip':norm,'update_norm':delta});save('trace',trace);print('JOINT_STEP',step,trace[-1],flush=True)
  if step in [24,48]:
   ck=work/f'joint-step-{step}';model.save_pretrained(ck);torch.save({'step':step,'optimizer':opt.state_dict(),'torch_rng':torch.get_rng_state()},ck/'training_state.pt');store.upload_directory(ck,f'joint-step-{step}.tar');store.upload_directory(out,f'joint-progress-{step}.tar')
 seconds=time.monotonic()-train_start;after=ev('after',items);legacy_after=ev('legacy-after',legacyheld);ra=rev('retention-after');aa=auxev('aux-after');a=after['slice_metrics'];lost=[b['item']['id'] for b,c in zip(before['records'],after['records']) if b['item']['slice']=='controls' and b['passed'] and not c['passed']]
 gates={'train_route':a['train_route']['passed']>=10 and a['train_route']['fa_passed']>=5,'train_direct':a['train_direct']['passed']>=5,'held_route':a['held_route']['passed']>=18 and a['held_route']['fa_passed']>=9 and a['held_route']['en_passed']>=9,'controls':not lost and a['controls']['passed']>=before['slice_metrics']['controls']['passed']}
 rg,lost_ret=retention_gates(rb,ra);gates.update(rg);gates['auxiliary_semantic']=all(v['exact']>=9 for v in aa['slices'].values());gates['legacy_route']=legacy_after['slice_metrics']['held_route']['passed']>=18 and legacy_after['slice_metrics']['held_route']['fa_passed']>=9 and legacy_after['slice_metrics']['held_route']['en_passed']>=9
 report={'legacy_before':legacy_before,'legacy_after':legacy_after,'aux_before':ab,'aux_after':aa,'before':before,'after':after,'retention_before':rb,'retention_after':ra,'gates':gates,'pilot_passed':all(gates.values()),'lost_baseline_controls':lost,'lost_baseline_retention':lost_ret,'steps':len(trace),'trace':trace,'training_seconds':seconds,'seconds':time.monotonic()-start,'release_approved':False,'base_release':'468938755','recipe':'CPU fp32 4threads; fresh qv LoRA r8 alpha16 seed42 AdamW lr.0003 wd0 clip1;48steps each mean4route*.4 + mean2extract*.2 + mean2intent*.1 + mean2direct*.15 + mean2echo*.15; route field CE .5/.25/.25; tools in all train','caveat':'candidate changes data, steps, objective, exposures; not isolated causal ablation; all data synthetic author-visible, historical held is development, no independent human validation'}
 save('report',report);store.upload_directory(out,'joint-evidence.tar');print('JOINT_COMPLETE',json.dumps(gates),flush=True)
if __name__=='__main__':main()
