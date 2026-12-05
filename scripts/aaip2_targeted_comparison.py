"""Bounded two-arm CPU experiment. Not a release or proof of data sufficiency."""
import os,json,time,gc,random,hashlib,math
from pathlib import Path
from collections import defaultdict
import torch
from transformers import AutoTokenizer,AutoModelForCausalLM,GenerationConfig,set_seed
from peft import LoraConfig,get_peft_model,PeftModel
import aaip2_run as p
from aaip.training.durable import DraftStore,sha256
from aaip.training.loss_masking import build_masked_example
from aaip.data.targeted_skills import records,score,norm
from aaip.tools.contracts import get_compact_tool_schemas

STEPS=18

def main():
 set_seed(42);torch.set_num_threads(4);torch.set_num_interop_threads(1);assert not torch.cuda.is_available()
 out=p.ROOT/'public_reports/targeted-comparison';out.mkdir(parents=True,exist_ok=True)
 work=p.WORK/'targeted-comparison';work.mkdir(parents=True,exist_ok=True)
 def save(n,obj):(out/(n+'.json')).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 store=DraftStore(os.environ['COMPARISON_RELEASE_ID']);assert store.release_id!='468938755'
 store.restore_directory('corrected-data.tar',work)
 DraftStore('468938755').restore_directory('merged-fp16.tar',work)
 base=work/'merged_fp16';expected='85f1b1a248b1af4028d722767bae30901ee1d98030ae2a1fdafd22598ad48f14';assert sha256(base/'model.safetensors')==expected
 tok=AutoTokenizer.from_pretrained('Qwen/Qwen2.5-0.5B-Instruct',revision=p.MODEL_REVISION);tools=get_compact_tool_schemas(include_ask_user=True)
 train=[json.loads(l) for l in (work/'corrected-data/core_sft_train.jsonl').read_text().splitlines()]
 unique={json.dumps(r['messages'],ensure_ascii=False,sort_keys=True):r for r in train};train=list(unique.values())
 replay=sorted([r for r in train if r['bucket']=='persian_replay'],key=lambda r:r['id']);random.Random(42).shuffle(replay);replay=replay[:18];assert len(replay)==18
 target=[r['row'] for r in records() if r['split']=='train'];assert len(target)==18
 control=[]
 for engine in ['general_web','arxiv','pubmed','scholar','code','news_wiki']:
  selected=[r for r in train if r['bucket']=='synthetic_tool_routing' and '"engine_group": "'+engine+'"' in r['messages'][-1]['content']]
  control.extend(sorted(selected,key=lambda r:r['id'])[:2])
 for bucket in ['synthetic_direct_answer','ask_user_interactive_handoff','prompt_injection_resistance']:
  control.extend(sorted([r for r in train if r['bucket']==bucket],key=lambda r:r['id'])[:2])
 assert len(control)==18
 controlids={r['id'] for r in control}
 retention=sorted([r for r in train if r['bucket']=='synthetic_direct_answer' and r['id'] not in controlids],key=lambda r:r['id'])[-6:];assert len(retention)==6
 # Exact conversation matching guards against repeats with different IDs.
 trained_keys={json.dumps(r['messages'],sort_keys=True) for r in target+control+replay}
 assert not any(json.dumps(r['messages'],sort_keys=True) in trained_keys for r in retention)
 dev=[r for r in records() if r['split']=='dev']
 checks=dev+[{'split':'retention','family':'retention_direct','row':r,'evaluation':{'kind':'exact','text':r['messages'][-1]['content']}} for r in retention]
 def features(rows):
  result=[]
  for r in rows:
   feat=build_masked_example(r['messages'],tok,tools=tools,max_length=3072,verify_against_template=True)
   assert feat is not None, r['id']
   result.append(feat)
  return result
 replayf=features(replay);arms={'control_corrected_old':control,'candidate_targeted':target}
 plan={'steps_per_arm':STEPS,'examples_per_update':2,'target_replay_ratio_rows':.5,'lr':6e-5,'optimizer':'AdamW','rank':8,'alpha':16,'dropout':0.,'target_modules':['q_proj','k_proj','v_proj','o_proj','gate_proj','up_proj','down_proj'],'loss':'equal per-conversation mean assistant-only causal cross entropy','seed':42,'source_weights_sha256':expected,'tokenizer_revision':p.MODEL_REVISION,'training_updates_planned':36,'release_approved':False,'scope':'Bounded data-content comparison, not full 723-row training or final certification','replay_ids':[r['id'] for r in replay],'arm_ids':{k:[r['id'] for r in rows] for k,rows in arms.items()},'retention_ids':[r['id'] for r in retention],'dev_ids':[r['row']['id'] for r in dev]}
 save('plan',plan)
 stage=os.environ.get('COMPARISON_STAGE','all');arm=os.environ.get('COMPARISON_ARM','candidate_targeted')
 if stage=='all':store.upload_directory(out,'comparison-plan.tar')
 cfg=GenerationConfig(do_sample=False,num_beams=1,use_cache=True,max_new_tokens=128,repetition_penalty=1.,bos_token_id=tok.bos_token_id,eos_token_id=tok.eos_token_id,pad_token_id=tok.pad_token_id)
 inputs=[]
 for item in checks:
  ids=tok.apply_chat_template(item['row']['messages'][:-1],tools=tools,tokenize=True,add_generation_prompt=True,return_tensors='pt');inputs.append(ids)
 save('inputs',{'sha256':hashlib.sha256(json.dumps([x.tolist() for x in inputs],separators=(',',':')).encode()).hexdigest(),'generation':cfg.to_dict()})
 def evaluate(model,label):
  model.eval();rs=[]
  for item,ids in zip(checks,inputs):
   with torch.inference_mode():g=model.generate(ids,attention_mask=torch.ones_like(ids),generation_config=cfg,use_model_defaults=False)
   new=g[0,ids.shape[1]:];text=tok.decode(new,skip_special_tokens=True).strip();rec={'id':item['row']['id'],'split':item['split'],'family':item['family'],'output':text,'tokens':len(new),'cap_hit':len(new)>=128,**score(item,text,len(new)>=128)};rs.append(rec);save(label,{'records':rs});print('EVAL',label,rec['id'],rec['passed'],flush=True)
  summary=defaultdict(lambda:{'total':0,'passed':0})
  for r in rs:
   for k in [r['split'],r['split']+'/'+r['family']]:summary[k]['total']+=1;summary[k]['passed']+=int(r['passed'])
  result={'records':rs,'summary':dict(summary)};save(label,result);store.upload_directory(out,'comparison-'+label+'.tar');return result
 def load():return AutoModelForCausalLM.from_pretrained(base,dtype=torch.float32,attn_implementation='eager')
 if stage=='all':
  model=load();model.requires_grad_(False);before=evaluate(model,'before');del model;gc.collect()
 else:
  store.restore_directory('comparison-before.tar',out.parent)
  before=json.loads((out/'before.json').read_text())
 if stage=='eval':
  store.restore_directory(arm+'-step-18.tar',work)
  model=PeftModel.from_pretrained(load(),work/(arm+'-checkpoint'));model.requires_grad_(False)
  evaluate(model,arm);print('EVAL_STAGE_COMPLETE',arm,flush=True);return
 if stage=='final':
  results={}
  for label in arms:
   store.restore_directory('comparison-'+label+'.tar',out.parent)
   results[label]=json.loads((out/(label+'.json')).read_text())
  baseline_pass={r['id'] for r in before['records'] if r['passed']}
  retained=all(r['passed'] for r in results['candidate_targeted']['records'] if r['id'] in baseline_pass)
  c=results['candidate_targeted']['summary']['dev']['passed'];k=results['control_corrected_old']['summary']['dev']['passed'];b=before['summary']['dev']['passed']
  report={'before':before,'arms':results,'steps_per_arm':18,'total_optimizer_updates_completed':36,'generations':72,'base_weights_unchanged':sha256(base/'model.safetensors')==expected,'candidate_improves_dev':c>max(b,k),'preserves_all_previously_passing_dev_and_retention':retained,'release_approved':False,'caveat':'Small development comparison, not final certification; original runner lost 3 non-durable control updates; resumed from full step9 state.'}
  save('report',report);store.upload_directory(out,'comparison-final.tar');print('COMPARISON_COMPLETE',c,k,b,retained,flush=True);return
 results={};start=time.monotonic()
 for label,rows in arms.items():
  if stage=='train' and label!=arm:continue
  set_seed(42);model=load();model.config.use_cache=False
  model=get_peft_model(model,LoraConfig(r=8,lora_alpha=16,lora_dropout=0.,target_modules=plan['target_modules'],task_type='CAUSAL_LM'))
  limit=int(os.environ.get('COMPARISON_STOP','18'));startstep=0;state=None
  available={a['name'] for a in store.assets()}
  for checkpoint_step in range(18,0,-3):
   if checkpoint_step<=limit and label+'-step-'+str(checkpoint_step)+'.tar.sha256' in available:
    store.restore_directory(label+'-step-'+str(checkpoint_step)+'.tar',work)
    del model;gc.collect();model=PeftModel.from_pretrained(load(),work/(label+'-checkpoint'),is_trainable=True);model.config.use_cache=False
    state=torch.load(work/(label+'-checkpoint/training_state.pt'),map_location='cpu',weights_only=False)
    assert state['arm']==label and state['step']==checkpoint_step;startstep=checkpoint_step;break
  model.gradient_checkpointing_enable(gradient_checkpointing_kwargs={'use_reentrant':False});model.enable_input_require_grads()
  params=[v for v in model.parameters() if v.requires_grad];opt=torch.optim.AdamW(params,lr=6e-5,weight_decay=.01);feats=features(rows);trace=[]
  if state is not None:
   opt.load_state_dict(state['optimizer']);torch.set_rng_state(state['torch_rng']);random.setstate(state['python_rng'])
   print('RESUMED_FULL_STATE',label,startstep,flush=True)
  for i in range(startstep,limit):
   model.train();opt.zero_grad(set_to_none=True);losses=[]
   for feat in [feats[i],replayf[i]]:
    pos=[j for j,labelid in enumerate(feat['labels']) if j>0 and labelid!=-100]
    ids=torch.tensor([feat['input_ids'][:max(pos)+1]],dtype=torch.long)
    logits=model(input_ids=ids,attention_mask=torch.ones_like(ids),logits_to_keep=torch.tensor([j-1 for j in pos]),use_cache=False).logits
    loss=torch.nn.functional.cross_entropy(logits[0].float(),torch.tensor([feat['labels'][j] for j in pos]));assert torch.isfinite(loss)
    (loss/2).backward();losses.append(float(loss.detach()))
    del logits,loss,ids
   grad=float(torch.nn.utils.clip_grad_norm_(params,1.));assert math.isfinite(grad) and grad>0;opt.step()
   trace.append({'step':i+1,'skill_loss':losses[0],'replay_loss':losses[1],'gradient_norm':grad});save(label+'-trace',trace);print('TRAIN',label,i+1,losses,flush=True)
   if (i+1)%3==0:
    ck=work/(label+'-checkpoint');model.save_pretrained(ck);tok.save_pretrained(ck)
    torch.save({'step':i+1,'optimizer':opt.state_dict(),'torch_rng':torch.get_rng_state(),'python_rng':random.getstate(),'arm':label},ck/'training_state.pt');store.upload_directory(ck,label+'-step-'+str(i+1)+'.tar')
  if stage=='train':
   print('TRAIN_STAGE_COMPLETE',label,limit,flush=True);return
  results[label]=evaluate(model,label);del opt,params,model;gc.collect()
 assert sha256(base/'model.safetensors')==expected
 baseline_pass={r['id'] for r in before['records'] if r['passed']};retained=all(r['passed'] for r in results['candidate_targeted']['records'] if r['id'] in baseline_pass)
 candidate=results['candidate_targeted']['summary']['dev']['passed'];controlscore=results['control_corrected_old']['summary']['dev']['passed'];b=before['summary']['dev']['passed']
 report={'before':before,'arms':results,'steps_per_arm':18,'total_optimizer_updates':36,'generations':72,'base_weights_unchanged':True,'seconds_train_and_after_eval':time.monotonic()-start,'candidate_improves_dev':candidate>max(b,controlscore),'preserves_all_previously_passing_dev_and_retention':retained,'release_approved':False,'caveat':'Small fixed-budget development comparison. No ARMv7 runtime test, no full training or final semantic certification.'}
 save('report',report);store.upload_directory(out,'comparison-final.tar');print('COMPARISON_COMPLETE',candidate,controlscore,b,retained,flush=True)
if __name__=='__main__':main()
