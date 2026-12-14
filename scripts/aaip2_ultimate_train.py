"""Production-budget CPU training segments, no benchmark generation or pilot.
core SFT -> core offline DPO -> frozen merged core -> critic SFT -> critic DPO.
Every segment persists full optimizer/RNG state before scheduling its successor.
"""
import os,json,math,time,random,gc,hashlib,shutil
from pathlib import Path
import torch
import torch.nn.functional as F
from transformers import AutoModelForCausalLM,AutoTokenizer,set_seed
from peft import PeftModel,LoraConfig,get_peft_model
from aaip.training.durable import DraftStore,sha256
from aaip.training.sharded import ShardedDraftStore
from aaip2_qwen3_prepare import ROOT,WORK,MODEL,REV
from aaip2_ultimate_data import DATA
STAGES=['core_sft','core_dpo','critic_sft','critic_dpo']
REPORT=ROOT/'public_reports/ultimate'
def write(path,obj):path.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
def latest(store,prefix):
 names={a['name'] for a in store.assets()};out=[]
 import re
 for n in names:
  m=re.fullmatch(re.escape(prefix)+r'-(\d+)\.tar',n)
  if m and n+'.sha256' in names:out.append((int(m[1]),n))
 return max(out) if out else None

class IndexedJSONL:
 """Index LF-delimited UTF-8 records without splitting Unicode inside strings.
 Keep only byte offsets in RAM; load just the actual optimizer batch.
 """
 def __init__(self,path):
  self.path=Path(path);self.offsets=[]
  with self.path.open('rb') as f:
   while True:
    offset=f.tell();line=f.readline()
    if not line:break
    if line.strip():self.offsets.append(offset)
 def __len__(self):return len(self.offsets)
 def __getitem__(self,index):
  if isinstance(index,slice):return [self[i] for i in range(*index.indices(len(self)))]
  with self.path.open('rb') as f:
   f.seek(self.offsets[index]);return json.loads(f.readline())

def main():
 set_seed(42);torch.set_num_threads(4);torch.set_num_interop_threads(1);assert not torch.cuda.is_available()
 REPORT.mkdir(parents=True,exist_ok=True);WORK.mkdir(parents=True,exist_ok=True)
 store=ShardedDraftStore(os.environ['QWEN3_RELEASE_ID']);assert store.release['tag_name'].startswith('aaip2-qwen3-ultimate-')
 stage=os.environ.get('ULTIMATE_STAGE','core_sft');assert stage in STAGES
 meta=json.loads((DATA/'manifest.json').read_text());kind='pairs' if stage.endswith('dpo') else ('critic' if stage=='critic_sft' else 'core')
 path=DATA/(kind+'.jsonl');assert sha256(path)==meta['files'][kind]
 data=IndexedJSONL(path);assert len(data)==meta['counts'][kind];is_dpo=stage.endswith('dpo')
 # All acquired SFT rows once; all available offline pairs once. No artificial pilot cap.
 accum=1 if is_dpo else 4;total=math.ceil(len(data)/accum)
 identity=hashlib.sha256(json.dumps({'stage':stage,'data_sha':meta['files'][kind],'total':total,'accum':accum,'recipe':'ultimate-cpu-v1'},sort_keys=True).encode()).hexdigest()
 ckinfo=latest(store,stage);start=0;state=None
 if ckinfo:
  start,name=ckinfo;store.restore_directory(name,WORK);ck=WORK/f'{stage}-{start}';state=torch.load(ck/'training_state.pt',map_location='cpu',weights_only=False);assert state['identity']==identity
 tok=AutoTokenizer.from_pretrained(MODEL,revision=REV)
 if stage=='core_sft':base_id=MODEL;base_kw={'revision':REV}
 else:
  merged='core_sft_merged' if stage=='core_dpo' else 'core_final_merged'
  store.restore_directory(merged+'.tar',WORK);base_id=str(WORK/merged);base_kw={}
 base=AutoModelForCausalLM.from_pretrained(base_id,**base_kw,dtype=torch.float32,attn_implementation='eager')
 reference_path=None
 if state:
  model=PeftModel.from_pretrained(base,ck,is_trainable=True)
  if is_dpo:reference_path=ck/'reference_initial'
 elif stage=='core_sft':
  # Warm continuation of the user's trained Qwen3 weights; fresh optimizer because
  # the curriculum identity changed. The historical checkpoint remains untouched.
  old=DraftStore('470898202');old.restore_directory('checkpoint-step-0064.tar',WORK)
  model=PeftModel.from_pretrained(base,WORK/'checkpoint-64',is_trainable=True)
 elif stage=='critic_dpo':
  store.restore_directory('critic_sft_final.tar',WORK)
  model=PeftModel.from_pretrained(base,WORK/'critic_sft_final',is_trainable=True)
 else:
  targets=['q_proj','k_proj','v_proj','o_proj'] if stage.startswith('critic') else ['q_proj','k_proj','v_proj','o_proj','gate_proj','up_proj','down_proj']
  model=get_peft_model(base,LoraConfig(r=4 if stage.startswith('critic') else 8,lora_alpha=8 if stage.startswith('critic') else 16,lora_dropout=0.,target_modules=targets,task_type='CAUSAL_LM'))
 if is_dpo:
  if reference_path is None:
   reference_path=WORK/(stage+'-reference');model.save_pretrained(reference_path)
  # A tiny frozen adapter snapshot is the SFT reference, never a second full model.
  stable_reference=WORK/(stage+'-reference-stable')
  shutil.copytree(reference_path,stable_reference,dirs_exist_ok=True);reference_path=stable_reference
  model.load_adapter(str(reference_path),adapter_name='reference',is_trainable=False);model.set_adapter('default')
 model.config.use_cache=False;model.gradient_checkpointing_enable(gradient_checkpointing_kwargs={'use_reentrant':False});model.enable_input_require_grads()
 params=[p for n,p in model.named_parameters() if p.requires_grad and '.reference.' not in n]
 lr=5e-6 if is_dpo else 6e-5;opt=torch.optim.AdamW(params,lr=lr,weight_decay=.01)
 if state:
  opt.load_state_dict(state['optimizer']);torch.set_rng_state(state['torch_rng']);random.setstate(state['python_rng'])
 plan={'stage':stage,'rows':len(data),'total_updates':total,'start_step':start,'identity':identity,'accumulation':accum,'lr':lr,'cpu_only':True,'evaluations_requested':False,'base':base_id,'reference':'frozen initial adapter' if is_dpo else None,'curriculum':meta['counts'],'quality_certified':False,'final_core_quantization_target':'Q4_K_M','critic_rank':4,'recipe':'offline DPO, not on-policy DPO'}
 write(REPORT/(stage+'-plan.json'),plan);print('ULTIMATE_TRAIN_BEGIN',json.dumps(plan),flush=True)
 clock=time.monotonic();budget=float(os.environ.get('ULTIMATE_SEGMENT_SECONDS','6600'));trace=[];end=start
 def logprob(f):
  pos=[j for j,v in enumerate(f['labels']) if j>0 and v!=-100];assert pos
  ids=torch.tensor([f['input_ids'][:max(pos)+1]])
  logits=model(input_ids=ids,attention_mask=torch.ones_like(ids),logits_to_keep=torch.tensor([j-1 for j in pos]),use_cache=False).logits
  labels=torch.tensor([f['labels'][j] for j in pos]);return -F.cross_entropy(logits[0].float(),labels,reduction='sum'),len(pos)
 def persist(step):
  folder=WORK/f'{stage}-{step}';model.set_adapter('default');model.save_pretrained(folder,selected_adapters=['default']);tok.save_pretrained(folder)
  if is_dpo:shutil.copytree(reference_path,folder/'reference_initial',dirs_exist_ok=True)
  torch.save({'identity':identity,'stage':stage,'step':step,'optimizer':opt.state_dict(),'torch_rng':torch.get_rng_state(),'python_rng':random.getstate()},folder/'training_state.pt');write(folder/'plan.json',plan)
  store.upload_directory(folder,f'{stage}-{step:06d}.tar')
  # Bound local disk; durable historical checkpoints are never deleted remotely.
  for old in WORK.glob(stage+'-[0-9]*'):
   if old.is_dir() and old!=folder:shutil.rmtree(old)
  print('ULTIMATE_DURABLE',stage,step,total,flush=True)
 for step in range(start,total):
  opt.zero_grad(set_to_none=True);model.set_adapter('default');model.train();losses=[]
  batch=data[step*accum:min((step+1)*accum,len(data))]
  for row in batch:
   if is_dpo:
    model.set_adapter('reference');model.eval()
    with torch.no_grad():rc,_=logprob(row['chosen']);rr,_=logprob(row['rejected']);ref=float(rc-rr)
    model.set_adapter('default');model.train()
    # Sequential backward avoids keeping both 150k-vocabulary graphs in RAM.
    pc,_=logprob(row['chosen']);pc_value=float(pc.detach())
    with torch.no_grad():pr_value=float(logprob(row['rejected'])[0])
    z=.1*(pc_value-pr_value-ref);coeff=-.1/(1+math.exp(max(-60.,min(60.,z))))
    (pc*coeff).backward();del pc
    pr,_=logprob(row['rejected']);(pr*(-coeff)).backward()
    loss_value=float(F.softplus(torch.tensor(-z)));del pr
   else:
    lp,n=logprob(row['features']);loss=-lp/n;assert torch.isfinite(loss)
    (loss/len(batch)).backward();loss_value=float(loss.detach());del lp,loss
   losses.append(loss_value)
  grad=float(torch.nn.utils.clip_grad_norm_(params,1.));assert math.isfinite(grad)
  opt.step();end=step+1
  trace.append({'step':end,'losses':losses,'gradient_norm':grad,'seconds':time.monotonic()-clock});write(REPORT/(stage+'-trace.json'),trace);print('ULTIMATE_UPDATE',stage,end,total,losses,grad,flush=True)
  stopping=time.monotonic()-clock>budget
  if end==1 or end%8==0 or end==total or stopping:persist(end)
  if stopping:break
 result={'stage':stage,'start_step':start,'end_step':end,'total_updates':total,'updates_this_segment':end-start,'stage_complete':end==total,'quality_certified':False};write(REPORT/(stage+'-result.json'),result)
 if end==total:
  model.set_adapter('default')
  if stage in ('core_sft','core_dpo'):
   if is_dpo:model.delete_adapter('reference')
   merged=model.merge_and_unload();merged.half();name='core_sft_merged' if stage=='core_sft' else 'core_final_merged';folder=WORK/name
   merged.save_pretrained(folder,max_shard_size='1GB');tok.save_pretrained(folder);store.upload_directory(folder,name+'.tar')
  else:
   folder=WORK/(stage+'_final');model.save_pretrained(folder,selected_adapters=['default']);tok.save_pretrained(folder);store.upload_directory(folder,stage+'_final.tar')
  nextstage=STAGES[STAGES.index(stage)+1] if stage!=STAGES[-1] else None
 else:nextstage=stage
 write(REPORT/'next.json',{'stage':nextstage,'previous_result':result,'release_id':store.release_id})
 print('ULTIMATE_SEGMENT_DONE',json.dumps(result),'NEXT',nextstage,flush=True)
if __name__=='__main__':main()
