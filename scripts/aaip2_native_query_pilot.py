"""Bounded bilingual route/direct mixture. Diagnostic only, no release."""
import os,json,time,math,hashlib
import torch
from transformers import AutoModelForCausalLM,AutoTokenizer,set_seed
from peft import LoraConfig,get_peft_model
import aaip2_run as p
from aaip.training.durable import DraftStore
from aaip.training.loss_masking import build_masked_example,render_qwen_chatml_with_spans
from aaip.training.field_objective import field_balanced_loss
from aaip2_fit_metrics import field_positions,selected_cross_entropy
from aaip2_balanced_data import plan
from aaip2_native_query_data import build
from aaip2_bilingual_pilot import TOOLS,tests
from aaip2_semantic_pilot import evaluate
from aaip2_transfer_eval import score

def main():
 set_seed(42);torch.set_num_threads(4);torch.set_num_interop_threads(1);assert not torch.cuda.is_available()
 store=DraftStore(os.environ['NATIVE_RELEASE_ID']);assert store.release_id not in ['468938755','469977771','469997550']
 work=p.WORK/'native-query-pilot';work.mkdir(parents=True,exist_ok=True);out=p.ROOT/'public_reports/native-query';out.mkdir(parents=True,exist_ok=True)
 DraftStore('468938755').restore_directory('merged-fp16.tar',work)
 route,direct,held=build();schedule=plan();controls=[dict(r,slice='controls') for r in tests() if 'engine' not in r]
 # One bilingual six-engine train group plus six balanced direct rows, chosen before outputs.
 probe=[r for r in route if r['id'].startswith('balanced-comfort-a-')]+[r for r in direct if '-sum-14' in r['id'] or '-json-Roya' in r['id'] or '-word-happy' in r['id']];assert len(probe)==18
 items=probe+held+controls;assert len(items)==54
 train_prompts={r['q'] for r in route+direct};assert not train_prompts&{r['q'] for r in held+controls}
 golden={json.loads(l)['prompt'] for l in (p.ROOT/'eval/golden_eval_250.jsonl').read_text().splitlines()};assert not train_prompts&golden
 (out/'train.jsonl').write_text('\n'.join(json.dumps(x,ensure_ascii=False) for x in route+direct)+'\n');(out/'items.json').write_text(json.dumps(items,ensure_ascii=False,indent=2));(out/'plan.json').write_text(json.dumps(schedule))
 tok=AutoTokenizer.from_pretrained(work/'merged_fp16');features=[]
 for row in route+direct:
  f=build_masked_example(row['messages'],tok,tools=TOOLS,max_length=1600,verify_against_template=True);assert f is not None
  pos=[i for i in range(1,len(f['labels'])) if f['labels'][i]!=-100];assert pos
  spec=None
  if 'engine' in row:
   text,spans=render_qwen_chatml_with_spans(row['messages'],tools=TOOLS);enc=tok(text,add_special_tokens=False,return_offsets_mapping=True);assert enc['input_ids']==f['input_ids']
   e,_=field_positions(text,enc['offset_mapping'],spans,'engine_group');q,_=field_positions(text,enc['offset_mapping'],spans,'query');assert set(e+q)<=set(pos)
   spec=([pos.index(i) for i in e],[pos.index(i) for i in q])
  features.append((f,pos,spec))
 model=AutoModelForCausalLM.from_pretrained(work/'merged_fp16',dtype=torch.float32,attn_implementation='eager');model.config.use_cache=False
 def ev(label,rows):
  result=score(evaluate(model,tok,rows,out,label+'-raw'));(out/(label+'.json')).write_text(json.dumps(result,ensure_ascii=False,indent=2));return result
 old=DraftStore('470008914');old.restore_directory('balanced-evidence.tar',work/'reference')
 reference=work/'reference/balanced';old_rows=[json.loads(x) for x in (reference/'train.jsonl').read_text().splitlines()]
 old_items=json.loads((reference/'items.json').read_text());assert [{k:v for k,v in x.items() if k!='messages'} for x in items]==[{k:v for k,v in x.items() if k!='messages'} for x in old_items]
 from aaip2_balanced_data import build as old_build
 original_route,original_direct,_=old_build();assert old_rows==original_route+original_direct
 changes=[]
 for a,b in zip(old_rows,route+direct):
  if a==b:continue
  assert a['language']=='fa' and 'engine' in a
  assert a['messages'][:-1]==b['messages'][:-1] and {k:v for k,v in a.items() if k!='messages'}=={k:v for k,v in b.items() if k!='messages'}
  x=json.loads(a['messages'][-1]['content'].split('\n')[1]);y=json.loads(b['messages'][-1]['content'].split('\n')[1]);assert y['arguments']['query']==' '.join(a['query_aliases'][1]);y['arguments']['query']=x['arguments']['query'];assert x==y;changes.append(a['id'])
 assert len(changes)==24
 (out/'paired-preflight.json').write_text(json.dumps({'only_changed_fa_query_ids':changes,'all_eval_prompts_identical':True,'baseline_reused_from_run':47477170719,'reference_sha256':hashlib.sha256((reference/'train.jsonl').read_bytes()).hexdigest()},indent=2))
 before=json.loads((reference/'before.json').read_text());(out/'before.json').write_text(json.dumps(before,ensure_ascii=False,indent=2));store.upload_directory(out,'native-query-before.tar')
 model=get_peft_model(model,LoraConfig(r=8,lora_alpha=16,lora_dropout=0.,target_modules=['q_proj','v_proj'],task_type='CAUSAL_LM'));params=[v for v in model.parameters() if v.requires_grad];opt=torch.optim.AdamW(params,lr=.001,weight_decay=0.);trace=[];start=time.monotonic()
 for step,batch in enumerate(schedule,1):
  model.train();opt.zero_grad(set_to_none=True);losses={'route':[],'direct':[]}
  for kind,indices,weight in [('route',batch['route'],.5/6),('direct',batch['direct'],.5/2)]:
   for idx in indices:
    f,pos,spec=features[idx if kind=='route' else 48+idx];ids=torch.tensor([f['input_ids'][:max(pos)+1]],dtype=torch.long)
    logits=model(input_ids=ids,attention_mask=torch.ones_like(ids),logits_to_keep=torch.tensor([i-1 for i in pos]),use_cache=False).logits
    ce=selected_cross_entropy(logits,f['input_ids'],pos);loss=field_balanced_loss(ce,*spec) if spec else ce.mean();assert torch.isfinite(loss);losses[kind].append(float(loss.detach()));(weight*loss).backward()
  assert all(v.grad is not None and torch.isfinite(v.grad).all() for v in params)
  norm=float(torch.nn.utils.clip_grad_norm_(params,1.));assert math.isfinite(norm) and norm>0;old=[v.detach().clone() for v in params];opt.step();delta=math.sqrt(sum(float(((v.detach()-u).double()**2).sum()) for v,u in zip(params,old)));assert math.isfinite(delta) and delta>0
  trace.append({'step':step,'route_loss':sum(losses['route'])/6,'direct_loss':sum(losses['direct'])/2,'grad_norm_before_clip':norm,'update_norm':delta});(out/'trace.json').write_text(json.dumps(trace,indent=2));print('BALANCED_STEP',step,trace[-1],flush=True)
  if step in [24,48]:
   ck=work/f'native-query-step-{step}';model.save_pretrained(ck);torch.save({'step':step,'optimizer':opt.state_dict(),'torch_rng':torch.get_rng_state()},ck/'training_state.pt');store.upload_directory(ck,f'native-query-step-{step}.tar')
   ev(f'train-probe-step-{step}',probe);store.upload_directory(out,f'native-query-progress-{step}.tar')
 seconds=time.monotonic()-start;after=ev('after',items);a=after['slice_metrics'];lost=[b['item']['id'] for b,c in zip(before['records'],after['records']) if b['item']['slice']=='controls' and b['passed'] and not c['passed']]
 gates={'train_route':a['train_route']['passed']>=10 and a['train_route']['fa_passed']>=5,'train_direct':a['train_direct']['passed']>=5,'held_route':a['held_route']['passed']>=18 and a['held_route']['fa_passed']>=9 and a['held_route']['en_passed']>=9,'controls':a['controls']['passed']>=before['slice_metrics']['controls']['passed'] and not lost}
 report={'before':before,'after':after,'steps':48,'trace':trace,'training_and_midpoint_seconds':seconds,'gates':gates,'pilot_passed':all(gates.values()),'lost_baseline_controls':lost,'release_approved':False,'only_intervention':'24 FA route query target values now Persian; baseline reused from matched previous run','recipe':'fresh qv LoRA r8 alpha16 seed42 CPU fp32 AdamW lr.001 wd0 clip1, 48 steps; each .5 mean6route(field CE .5/.25/.25)+.5 mean2direct(assistant CE); no old replay; route 6 epochs direct 4 epochs'}
 (out/'report.json').write_text(json.dumps(report,ensure_ascii=False,indent=2));store.upload_directory(out,'native-query-evidence.tar');print('BALANCED_COMPLETE',json.dumps(gates),flush=True)
if __name__=='__main__':main()
