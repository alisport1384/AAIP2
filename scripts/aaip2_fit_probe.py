"""Read-only fixed-weight train-fit and field-NLL audit. Never certifies model."""
import json,hashlib
from collections import defaultdict
import torch
from transformers import AutoModelForCausalLM,AutoTokenizer,set_seed
from peft import PeftModel
import aaip2_run as p
from aaip.training.durable import DraftStore
from aaip.training.loss_masking import build_masked_example,render_qwen_chatml_with_spans
from aaip2_bilingual_pilot import SYSTEM,TOOLS
from aaip2_semantic_data import build,ENGINES
from aaip2_semantic_pilot import evaluate
from aaip2_fit_metrics import field_positions,selected_cross_entropy

def teacher_forced(model,tok,rows,path):
 model.eval();records=[]
 for r in rows:
  content='<tool_call>\n'+json.dumps({'name':'web_search','arguments':{'query':' '.join(r['query_terms']),'engine_group':r['engine']}})+'\n</tool_call>'
  messages=r.get('messages',[{'role':'system','content':SYSTEM},{'role':'user','content':r['q']},{'role':'assistant','content':content}])
  text,spans=render_qwen_chatml_with_spans(messages,tools=TOOLS)
  encoded=tok(text,add_special_tokens=False,return_offsets_mapping=True)
  feat=build_masked_example(messages,tok,tools=TOOLS,max_length=1600,verify_against_template=True)
  assert feat is not None and feat['input_ids']==encoded['input_ids']
  ids=feat['input_ids'];positions=[i for i in range(1,len(ids)) if feat['labels'][i]!=-100]
  engine,span=field_positions(text,encoded['offset_mapping'],spans,'engine_group');query,_=field_positions(text,encoded['offset_mapping'],spans,'query');assert set(engine+query)<=set(positions)
  first=engine[0];candidate_ids={}
  for e in ENGINES:
   variant=text[:span[0]]+e+text[span[1]:];v=tok(variant,add_special_tokens=False,return_offsets_mapping=True)
   ee,_=field_positions(variant,v['offset_mapping'],[(spans[0][0],len(variant))],'engine_group')
   assert ee[0]==first and v['input_ids'][:first]==ids[:first], 'unstable candidate boundary'
   candidate_ids[e]=v['input_ids'][first]
  assert len(set(candidate_ids.values()))==6,'first token not distinctive; cannot use first-token proxy'
  inputs=torch.tensor([ids]);select=torch.tensor([i-1 for i in positions])
  with torch.inference_mode():
   logits=model(input_ids=inputs,attention_mask=torch.ones_like(inputs),logits_to_keep=select,use_cache=False).logits
   losses=selected_cross_entropy(logits,ids,positions)
   bypos={i:float(v) for i,v in zip(positions,losses)};first_logits=logits[0,positions.index(first)].float()
   scores={e:float(first_logits[tid]) for e,tid in candidate_ids.items()};best=max(scores,key=scores.get);margin=scores[r['engine']]-max(v for e,v in scores.items() if e!=r['engine'])
  avg=lambda pp:sum(bypos[i] for i in pp)/len(pp)
  other=[i for i in positions if i not in engine]
  records.append({'id':r['id'],'language':r['language'],'engine':r['engine'],'assistant_tokens':len(positions),'engine_tokens':len(engine),'query_tokens':len(query),'engine_token_fraction':len(engine)/len(positions),'assistant_mean_nll':avg(positions),'engine_mean_nll':avg(engine),'query_mean_nll':avg(query),'non_engine_mean_nll':avg(other),'first_engine_token_correct':best==r['engine'],'first_engine_token_choice':best,'first_engine_token_margin':margin,'first_engine_token_scores':scores,'teacher_forced_reference_query':' '.join(r['query_terms'])})
  path.write_text(json.dumps({'records':records},ensure_ascii=False,indent=2));print('FIT_TF',path.stem,r['id'],avg(engine),margin,flush=True)
 return records

def main():
 set_seed(42);torch.set_num_threads(4);torch.set_num_interop_threads(1);assert not torch.cuda.is_available()
 work=p.WORK/'fit-probe';work.mkdir(parents=True,exist_ok=True)
 evidence=p.ROOT/'public_reports/fit-probe';evidence.mkdir(parents=True,exist_ok=True)
 base=DraftStore('468938755');candidate=DraftStore('469571396')
 base.restore_directory('merged-fp16.tar',work);candidate.restore_directory('semantic-adapter.tar',work);candidate.restore_directory('semantic-evidence.tar',work/'previous')
 previous=json.loads((work/'previous/semantic-pilot/report.json').read_text())
 train,control=build();assert control==json.loads((work/'previous/semantic-pilot/controls.json').read_text())
 actual=[json.loads(l) for l in (work/'previous/semantic-pilot/train.jsonl').read_text().splitlines()]
 assert [r['id'] for r in actual if r['replay_role']=='new']==[r['id'] for r in train]
 for expected,found in zip(train,[r for r in actual if r['replay_role']=='new']):assert expected['messages']==found['messages']
 tok=AutoTokenizer.from_pretrained(work/'merged_fp16');model=AutoModelForCausalLM.from_pretrained(work/'merged_fp16',dtype=torch.float32,attn_implementation='eager')
 provenance={'diagnostic_only':True,'release_approved':False,'training_steps':0,'base_release':'468938755','adapter_release':'469571396','previous_report_sha256':hashlib.sha256((work/'previous/semantic-pilot/report.json').read_bytes()).hexdigest(),'caveat':'First-token margin ranks six distinct first tokens, not full multi-token engine probabilities. TF conditions on correct query/prefix; not deployment accuracy. Controls already observed; no new holdout claim.'}
 (evidence/'provenance.json').write_text(json.dumps(provenance,indent=2))
 result={}
 for condition in ['base','adapter']:
  if condition=='adapter':model=PeftModel.from_pretrained(model,work/'semantic-adapter',is_trainable=False)
  result[condition]={'train_free':evaluate(model,tok,train,evidence,condition+'-train-free'),'train_tf':teacher_forced(model,tok,train,evidence/(condition+'-train-tf.json')),'control_tf':teacher_forced(model,tok,control,evidence/(condition+'-control-tf.json'))}
  result[condition]['control_free_previous']=previous['before' if condition=='base' else 'after']['control']
  (evidence/'report.json').write_text(json.dumps({'provenance':provenance,'results':result},ensure_ascii=False,indent=2))
 print('FIT_PROBE_COMPLETE',flush=True)
if __name__=='__main__':main()
