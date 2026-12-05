"""Bounded six-example field-supervised sanity check. NOT a release candidate."""
import os,json,time,math,hashlib
from pathlib import Path
import torch
from transformers import AutoModelForCausalLM,AutoTokenizer,set_seed
from peft import LoraConfig,get_peft_model
import aaip2_run as p
from aaip.training.durable import DraftStore
from aaip.training.loss_masking import build_masked_example,render_qwen_chatml_with_spans
from aaip2_bilingual_pilot import TOOLS
from aaip2_semantic_data import build,ENGINES
from aaip2_semantic_pilot import evaluate
from aaip2_fit_probe import teacher_forced
from aaip2_fit_metrics import field_positions,selected_cross_entropy
from aaip.training.field_objective import field_balanced_loss

def micro_gate(tf,free):
 conditional=len(tf)==6 and all(x['first_engine_token_correct'] for x in tf) and sum(x['engine_mean_nll'] for x in tf)/6<=.1
 behavioral=len(free['records'])==6 and all(x['engine_correct'] and x['passed'] and not x['cap_hit'] for x in free['records'])
 return {'conditional_fit_passed':bool(conditional),'free_fit_passed':bool(behavioral),'sanity_passed':bool(conditional and behavioral),'release_approved':False}

def main():
 set_seed(42);torch.set_num_threads(4);torch.set_num_interop_threads(1);assert not torch.cuda.is_available()
 rid=os.environ['MICRO_RELEASE_ID'];assert rid not in ['468938755','469261493','469464809','469571396','469652511']
 store=DraftStore(rid);work=p.WORK/'guarded-microfit';work.mkdir(parents=True,exist_ok=True);evidence=p.ROOT/'public_reports/microfit';evidence.mkdir(parents=True,exist_ok=True)
 DraftStore('468938755').restore_directory('merged-fp16.tar',work)
 rows=[r for r in build()[0] if r['topic_group']=='air_pollution' and r['language']=='en'];assert len(rows)==6 and {r['engine'] for r in rows}==set(ENGINES)
 (evidence/'train.jsonl').write_text('\n'.join(json.dumps(r,ensure_ascii=False) for r in rows)+'\n')
 tok=AutoTokenizer.from_pretrained(work/'merged_fp16');features=[]
 for r in rows:
  feat=build_masked_example(r['messages'],tok,tools=TOOLS,max_length=1600,verify_against_template=True);assert feat is not None
  text,spans=render_qwen_chatml_with_spans(r['messages'],tools=TOOLS);enc=tok(text,add_special_tokens=False,return_offsets_mapping=True);assert enc['input_ids']==feat['input_ids']
  pos,_=field_positions(text,enc['offset_mapping'],spans,'engine_group');assert all(feat['labels'][i]!=-100 for i in pos)
  query,_=field_positions(text,enc['offset_mapping'],spans,'query')
  valid=[i for i in range(1,len(feat['labels'])) if feat['labels'][i]!=-100]
  assert set(pos+query)<=set(valid)
  features.append((feat,valid,[valid.index(i) for i in pos],[valid.index(i) for i in query]))
 model=AutoModelForCausalLM.from_pretrained(work/'merged_fp16',dtype=torch.float32,attn_implementation='eager');model.config.use_cache=False
 before_tf=teacher_forced(model,tok,rows,evidence/'tf-step-0.json');before_free=evaluate(model,tok,rows,evidence,'free-step-0')
 model=get_peft_model(model,LoraConfig(r=8,lora_alpha=16,lora_dropout=0.,target_modules=['q_proj','v_proj'],task_type='CAUSAL_LM'))
 named={n:v for n,v in model.named_parameters() if v.requires_grad};assert named and all('lora_' in n for n in named)
 opt=torch.optim.AdamW(list(named.values()),lr=1e-3,weight_decay=0.)
 initial={n:v.detach().clone() for n,v in named.items()};traces=[];snapshots=[{'step':0,'tf':before_tf,'free':before_free}]
 (evidence/'plan.json').write_text(json.dumps({'steps':48,'batch':6,'loss':'mean over six: .5 engine + .25 query + .25 remaining assistant CE, full vocabulary','lr':.001,'weight_decay':0,'scheduler':None,'seed':42,'replay':False,'base_release':'468938755','scope':'six seen English air-pollution examples only','release_approved':False},indent=2));store.upload_directory(evidence,'guarded-microfit-before.tar')
 start=time.monotonic()
 for step in range(48):
  model.train();opt.zero_grad(set_to_none=True);losses=[]
  for feat,pos,engine_indices,query_indices in features:
   # Last engine token has no dependence on the following JSON suffix.
   ids=torch.tensor([feat['input_ids'][:max(pos)+1]],dtype=torch.long)
   logits=model(input_ids=ids,attention_mask=torch.ones_like(ids),logits_to_keep=torch.tensor([i-1 for i in pos]),use_cache=False).logits
   loss=field_balanced_loss(selected_cross_entropy(logits,feat['input_ids'],pos),engine_indices,query_indices);assert torch.isfinite(loss)
   losses.append(float(loss.detach()));(loss/6).backward()
  stats={}
  for group in ['lora_A','lora_B']:
   vv=[v for n,v in named.items() if group in n];gg=[v.grad for v in vv];assert all(g is not None and torch.isfinite(g).all() for g in gg)
   stats[group]={'grad_norm_before_clip':math.sqrt(sum(float((g.detach().double()**2).sum()) for g in gg)),'nonzero_grad_tensors':sum(bool(torch.count_nonzero(g)) for g in gg),'tensors':len(vv)}
  norm=float(torch.nn.utils.clip_grad_norm_(list(named.values()),1.));assert math.isfinite(norm) and norm>0
  old={n:v.detach().clone() for n,v in named.items()};opt.step()
  for group in stats:
   names=[n for n in named if group in n];delta=math.sqrt(sum(float(((named[n].detach()-old[n]).double()**2).sum()) for n in names));weight=math.sqrt(sum(float((old[n].double()**2).sum()) for n in names));total=math.sqrt(sum(float(((named[n].detach()-initial[n]).double()**2).sum()) for n in names))
   stats[group].update({'update_norm':delta,'weight_norm_before':weight,'update_weight_ratio':delta/weight if weight else None,'delta_from_init_norm':total})
  assert any(x['update_norm']>0 for x in stats.values())
  traces.append({'step':step+1,'per_example_field_loss_before_step':losses,'batch_field_loss_before_step':sum(losses)/6,'global_grad_norm_before_clip':norm,'groups':stats});(evidence/'trace.json').write_text(json.dumps(traces,indent=2))
  print('MICRO_STEP',step+1,'batch_nll',sum(losses)/6,'grad',norm,'updates',{k:v['update_norm'] for k,v in stats.items()},flush=True)
  if (step+1)%8==0:
   snap=teacher_forced(model,tok,rows,evidence/f'tf-step-{step+1}.json');free=evaluate(model,tok,rows,evidence,f'free-step-{step+1}')
   ck=work/f'guarded-microfit-step-{step+1}';model.save_pretrained(ck);torch.save({'step':step+1,'optimizer':opt.state_dict(),'torch_rng':torch.get_rng_state()},ck/'training_state.pt');store.upload_directory(ck,f'guarded-microfit-step-{step+1}.tar')
   snapshots.append({'step':step+1,'tf':snap,'free':free,'gates':micro_gate(snap,free)})
   (evidence/'snapshots.json').write_text(json.dumps(snapshots,ensure_ascii=False,indent=2));store.upload_directory(evidence,f'guarded-microfit-evidence-step-{step+1}.tar')
 seconds=time.monotonic()-start
 after_tf=snapshots[-1]['tf'];after_free=snapshots[-1]['free'];gates=micro_gate(after_tf,after_free)
 report={'before_tf':before_tf,'before_free':before_free,'after_tf':after_tf,'after_free':after_free,'snapshots':snapshots,'trace':traces,'steps':48,'train_and_tf_snapshot_seconds':seconds,'gates':gates,'any_snapshot_sanity_passed':any(x.get('gates',{}).get('sanity_passed',False) for x in snapshots),'release_approved':False,'scope':'diagnostic only; not a continuation candidate, no generalization/FA/replay retention claim','recipe':'qv r8 alpha16 seed42 CPU fp32; 48 full-six-example updates; field CE .5 engine/.25 query/.25 rest full vocab, constant AdamW lr1e-3 wd0 clip1; no replay'}
 (evidence/'report.json').write_text(json.dumps(report,ensure_ascii=False,indent=2));model.save_pretrained(work/'guarded-microfit-adapter');store.upload_directory(evidence,'guarded-microfit-evidence.tar');store.upload_directory(work/'guarded-microfit-adapter','guarded-microfit-adapter.tar');print('MICROFIT_COMPLETE',json.dumps(gates),flush=True)
 if not any(x.get('gates',{}).get('sanity_passed',False) for x in snapshots):raise SystemExit('MICROFIT_SANITY_NOT_MET: not a release candidate')
if __name__=='__main__':main()
