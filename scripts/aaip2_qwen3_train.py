"""CPU-only, native Qwen3 SFT. Segmented execution is one resumable run.
Never merges, publishes, unlocks vault writing, or modifies legacy checkpoints.
"""
import os,json,random,math,gc,time,hashlib
from pathlib import Path
from collections import Counter,defaultdict
import torch
from transformers import AutoTokenizer,AutoModelForCausalLM,GenerationConfig,set_seed
from peft import LoraConfig,get_peft_model,PeftModel
from aaip.training.durable import DraftStore,sha256
from aaip.data.epistemic_dataset_builder import build_epistemic_phase5_datasets
from aaip.data.targeted_skills import records,score
from aaip.tools.contracts import get_compact_tool_schemas
from aaip.eval.golden_eval_250 import verify_phase0_sha256_locks,detect_golden_eval_leakage
from aaip2_qwen3_prepare import MODEL,REV,native_features,WORK,ROOT

def main():
 set_seed(42);torch.set_num_threads(4);torch.set_num_interop_threads(1);assert not torch.cuda.is_available()
 out=ROOT/'public_reports/qwen3-training';out.mkdir(parents=True,exist_ok=True)
 def save(name,obj):(out/(name+'.json')).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 store=DraftStore(os.environ['QWEN3_RELEASE_ID']);assert store.release['tag_name'].startswith('aaip2-qwen3-')
 assert json.loads((ROOT/'configs/ACTIVE-TRAINING.json').read_text())['model_id']==MODEL
 verify_phase0_sha256_locks();data=WORK/'.cache/curriculum';meta=json.loads((data/'manifest.json').read_text())
 assert meta['model']==MODEL and meta['revision']==REV
 fa=[json.loads(l) for l in (data/'persian_train.jsonl').read_text().splitlines()];assert len(fa)>=1000
 assert sha256(data/'persian_train.jsonl')==meta['persian_train_sha256']
 tok=AutoTokenizer.from_pretrained(MODEL,revision=REV);template=tok.chat_template
 from tokenizers import Tokenizer
 rawtok=Tokenizer.from_file(str(WORK/'.cache/tokenizer.json'));tools=get_compact_tool_schemas(include_ask_user=True)
 built=WORK/'core-source';build_epistemic_phase5_datasets(output_dir=built,epistemic_repeat=1)
 core_rows=[json.loads(l) for l in (built/'core_sft_train.jsonl').read_text().splitlines()]
 core_rows=[r for r in core_rows if r['bucket']!='persian_replay']+[x['row'] for x in records() if x['split']=='train']
 core=[];seen=set();dropped=Counter()
 # Do not reuse synthetic direct retention probes or original validation rows.
 for row in core_rows:
  messages=[m for m in row['messages'] if m['role']!='system'];key=json.dumps(messages,ensure_ascii=False,sort_keys=True)
  if key in seen:continue
  seen.add(key)
  feature=native_features(messages,template,rawtok,tools=tools,max_length=2048)
  if feature is None:dropped[row['bucket']]+=1;continue
  assert not detect_golden_eval_leakage([row])
  ids=tok.apply_chat_template(messages,tools=tools,enable_thinking=False,add_generation_prompt=False,tokenize=True)
  assert ids==feature['input_ids'],'native tokenizer feature parity failed'
  core.append({**row,'messages':messages,'features':feature})
 assert len(core)>=50
 # Check public-data pretokenization matches actual Transformers tokenizer before
 # *any* optimizer update, not just the hand-rendered template.
 for r in fa:
  assert tok.apply_chat_template(r['messages'],enable_thinking=False,add_generation_prompt=False,tokenize=True)==r['features']['input_ids']
 rng=random.Random(42);rng.shuffle(fa);by=defaultdict(list)
 for r in core:by[r['bucket']].append(r)
 for rows in by.values():rng.shuffle(rows)
 buckets=sorted(by);core_order=[]
 cycle=0
 while len(core_order)<max(2*len(fa),256):
  for b in rng.sample(buckets,len(buckets)):
   rows=by[b];core_order.append(rows[cycle%len(rows)])
  cycle+=1
 planned=math.ceil(len(fa)/2);limit=min(int(os.environ.get('QWEN3_STOP_STEP','64')),planned)
 plan={'model':MODEL,'revision':REV,'corpus_sha256':meta['persian_train_sha256'],'core_rows':len(core),'core_buckets':dict(Counter(x['bucket'] for x in core)),'core_over_length_drops':dict(dropped),'fa_rows':len(fa),'planned_steps_one_fa_pass':planned,'segment_stop_step':limit,'precision':'float32','lora_rank':8,'lora_alpha':16,'lr':6e-5,'accumulation':4,'fa_core_ratio':.5,'system_prompt_distilled':True,'training_target':'new Qwen3 research candidate, not accepted production','release_approved':False,'limitations':['Core examples are existing project synthetic data plus targeted train; not the full 10,500-row external-source Ultimate curriculum.','Balanced resampling repeats a small core; must evaluate regressions before continuing segments.','One public-data pass may require many CPU segments; 64 steps is not full-corpus training.','No DPO, adversarial adapter or vault unlock before core acceptance.']}
 identity=hashlib.sha256(json.dumps({k:v for k,v in plan.items() if k!='segment_stop_step'},sort_keys=True).encode()).hexdigest();save('plan',plan)
 from huggingface_hub import hf_hub_download
 weights=Path(hf_hub_download(MODEL,'model.safetensors',revision=REV))
 assert sha256(weights)=='f47f71177f32bcd101b7573ec9171e6a57f4f4d31148d38e382306f42996874b'
 def load():return AutoModelForCausalLM.from_pretrained(MODEL,revision=REV,dtype=torch.float32,attn_implementation='eager')
 def evaluate(model,label):
  model.eval();rows=[];cfg=GenerationConfig(do_sample=False,max_new_tokens=128,bos_token_id=tok.bos_token_id,eos_token_id=tok.eos_token_id,pad_token_id=tok.pad_token_id)
  for item in [x for x in records() if x['split']=='dev']:
   messages=[m for m in item['row']['messages'][:-1] if m['role']!='system']
   ids=tok.apply_chat_template(messages,tools=tools,enable_thinking=False,add_generation_prompt=True,return_tensors='pt')
   with torch.inference_mode():new=model.generate(ids,attention_mask=torch.ones_like(ids),generation_config=cfg,use_cache=True)[0,ids.shape[1]:]
   text=tok.decode(new,skip_special_tokens=True).strip();row={'id':item['row']['id'],'output':text,'tokens':len(new),**score(item,text,len(new)>=128)};rows.append(row);save(label,{'records':rows});print('EVAL',label,row['id'],row['passed'],flush=True)
  save(label,{'records':rows,'passed':sum(x['passed'] for x in rows),'total':len(rows)})
  allheld=[json.loads(l) for l in (data/'persian_dev.jsonl').read_text().splitlines()];random.Random(7).shuffle(allheld)
  held=[]
  for source in ['aya','pn_sum','farstail']:held.extend([r for r in allheld if r['source']==source][:10])
  losses=[]
  for r in held:
   f=r['features'];pos=[j for j,v in enumerate(f['labels']) if j>0 and v!=-100];ids=torch.tensor([f['input_ids'][:max(pos)+1]])
   with torch.inference_mode():
    logits=model(input_ids=ids,attention_mask=torch.ones_like(ids),logits_to_keep=torch.tensor([j-1 for j in pos]),use_cache=False).logits
    loss=torch.nn.functional.cross_entropy(logits[0].float(),torch.tensor([f['labels'][j] for j in pos]))
   losses.append(float(loss));del ids,logits,loss
  save(label+'-persian-holdout',{'examples':len(losses),'source_counts':dict(Counter(r['source'] for r in held)),'mean_per_conversation_assistant_ce':sum(losses)/len(losses),'not_semantic_quality_certification':True})
 latest=store.latest_checkpoint();state=None;start=0
 if latest:
  step,name=latest;assert step<=limit,'requested stop is earlier than durable checkpoint'
  store.restore_directory(name,WORK);ck=WORK/f'checkpoint-{step}';state=torch.load(ck/'training_state.pt',map_location='cpu',weights_only=False);assert state['identity']==identity
  model=PeftModel.from_pretrained(load(),ck,is_trainable=True);start=step
 else:
  base=load();evaluate(base,'before');model=get_peft_model(base,LoraConfig(r=8,lora_alpha=16,lora_dropout=0.,target_modules=['q_proj','k_proj','v_proj','o_proj','gate_proj','up_proj','down_proj'],task_type='CAUSAL_LM'))
 model.config.use_cache=False;model.gradient_checkpointing_enable(gradient_checkpointing_kwargs={'use_reentrant':False});model.enable_input_require_grads()
 params=[x for x in model.parameters() if x.requires_grad];opt=torch.optim.AdamW(params,lr=6e-5,weight_decay=.01)
 if state:
  opt.load_state_dict(state['optimizer']);torch.set_rng_state(state['torch_rng']);random.setstate(state['python_rng'])
 trace=[];clock=time.monotonic()
 for step in range(start,limit):
  batch=[fa[(2*step+j)%len(fa)] for j in range(2)]+[core_order[2*step+j] for j in range(2)]
  model.train();opt.zero_grad(set_to_none=True);losses=[]
  for row in batch:
   f=row['features'];pos=[j for j,v in enumerate(f['labels']) if j>0 and v!=-100];ids=torch.tensor([f['input_ids'][:max(pos)+1]])
   logits=model(input_ids=ids,attention_mask=torch.ones_like(ids),logits_to_keep=torch.tensor([j-1 for j in pos]),use_cache=False).logits
   loss=torch.nn.functional.cross_entropy(logits[0].float(),torch.tensor([f['labels'][j] for j in pos]));assert torch.isfinite(loss)
   (loss/4).backward();losses.append(float(loss.detach()));del logits,loss,ids
  grad=float(torch.nn.utils.clip_grad_norm_(params,1.));assert math.isfinite(grad) and grad>0;opt.step()
  trace.append({'step':step+1,'losses':losses,'gradient_norm':grad,'ids':[x['id'] for x in batch]});save('trace',trace);print('TRAIN',step+1,losses,grad,flush=True)
  if (step+1)%8==0 or step+1==limit:
   ck=WORK/f'checkpoint-{step+1}';model.save_pretrained(ck);tok.save_pretrained(ck)
   torch.save({'identity':identity,'step':step+1,'optimizer':opt.state_dict(),'torch_rng':torch.get_rng_state(),'python_rng':random.getstate()},ck/'training_state.pt');(ck/'plan.json').write_text(json.dumps(plan,indent=2));store.upload_directory(ck,f'checkpoint-step-{step+1:04d}.tar')
 evaluate(model,'after');save('segment-result',{'start_step':start,'end_step':limit,'updates_this_segment':limit-start,'fa_examples_seen_total':min(2*limit,len(fa)),'corpus_train_rows':len(fa),'training_complete':limit==planned,'release_approved':False,'seconds_train_and_after_eval':time.monotonic()-clock});print('QWEN3_SEGMENT_COMPLETE',start,limit,planned,flush=True)
if __name__=='__main__':main()
