"""Isolated balanced-loss replay pilot; no changes to release gates or main weights."""
import json,os,time,random
import torch
from transformers import AutoModelForCausalLM,AutoTokenizer,set_seed,get_linear_schedule_with_warmup
from peft import LoraConfig,get_peft_model
import aaip2_run as p
from aaip.training.durable import DraftStore
from aaip.training.loss_masking import build_masked_example
from aaip.training.paired_objective import backward_equal_pair
from aaip2_replay_plan import build,prompt
from aaip2_bilingual_pilot import tests,evaluate,TOOLS,SYSTEM
from aaip2_prompt_probe import PROBES

def routing_controls():
    rows=[
      ('fa','نشانی رسمی وبگاه سازمان WIPO را پیدا کن.','general_web',['wipo']),
      ('fa','پیش‌چاپ‌های تازه درباره diffusion transformers را پیدا کن.','arxiv',['diffusion','transformer']),
      ('fa','کارآزمایی بالینی درباره asthma inhaler را پیدا کن.','pubmed',['asthma','inhaler']),
      ('fa','issueهای GitHub درباره Rust borrowing را پیدا کن.','code',['rust','borrowing']),
      ('fa','مقاله‌های پراستناد Crossref درباره retrieval practice را پیدا کن.','scholar',['retrieval','practice']),
      ('fa','صفحه دانشنامه‌ای درباره James Webb telescope را پیدا کن.','news_wiki',['webb','telescope']),
      ('en','Find the official website of CERN.','general_web',['cern']),
      ('en','Find recent preprints on protein language models.','arxiv',['protein','language']),
      ('en','Find clinical trials on migraine prevention.','pubmed',['migraine','prevention']),
      ('en','Find GitHub issues on TypeScript decorators.','code',['typescript','decorator']),
      ('en','Find highly cited Crossref papers on urban mobility.','scholar',['urban','mobility']),
      ('en','Find an encyclopedia article on Voyager mission.','news_wiki',['voyager']),
    ]
    return [{'id':f'route-control-{i}','language':lang,'q':q,'engine':engine,'query_terms':terms} for i,(lang,q,engine,terms) in enumerate(rows)]

def main():
    set_seed(42);torch.set_num_threads(4);torch.set_num_interop_threads(1)
    rid=os.environ['REPLAY_RELEASE_ID'];assert rid not in ('468938755','469261493')
    store=DraftStore(rid);original=DraftStore('468938755');old=DraftStore('469261493')
    work=p.WORK/'replay-pilot';work.mkdir(parents=True,exist_ok=True)
    original.restore_directory('merged-fp16.tar',work);original.restore_directory('data.tar',work);old.restore_directory('bilingual-pilot-evidence.tar',work/'old')
    load=lambda file:[json.loads(l) for l in file.read_text().splitlines() if l.strip()]
    dev=tests();control=routing_controls();blocked={x['prompt'] for x in load(p.ROOT/'eval/golden_eval_250.jsonl')}|{x['q'] for x in dev+control}|{v for r in PROBES for v in [r['fa'],r['en']]}
    rows,plan=build(load(work/'data/core_sft_train.jsonl'),load(work/'old/evidence/train.jsonl'),blocked)
    tok=AutoTokenizer.from_pretrained(work/'merged_fp16')
    features=[build_masked_example(r['messages'],tok,tools=TOOLS,max_length=1600,verify_against_template=True) for r in rows]
    assert all(f is not None for f in features)
    assert [r['replay_role'] for r in rows]==['new','replay']*32
    model=AutoModelForCausalLM.from_pretrained(work/'merged_fp16',dtype=torch.float32,attn_implementation='eager');model.config.use_cache=False
    before={'dev':evaluate(model,tok,dev),'control':evaluate(model,tok,control)}
    before['control']['per_language_total']=6
    evidence=work/'evidence';evidence.mkdir(exist_ok=True)
    (evidence/'candidate-train.jsonl').write_text('\n'.join(json.dumps(r,ensure_ascii=False) for r in rows)+'\n')
    (evidence/'before.json').write_text(json.dumps(before,ensure_ascii=False,indent=2))
    (evidence/'plan.json').write_text(json.dumps(plan,indent=2));(evidence/'controls.json').write_text(json.dumps(control,ensure_ascii=False,indent=2))
    store.upload_directory(evidence,'replay-before-evidence.tar')
    print('REPLAY_BEFORE',json.dumps({k:v['counts'] for k,v in before.items()}),flush=True)
    model=get_peft_model(model,LoraConfig(r=8,lora_alpha=16,lora_dropout=0.,target_modules=['q_proj','v_proj'],task_type='CAUSAL_LM'))
    optimizer=torch.optim.AdamW([x for x in model.parameters() if x.requires_grad],lr=5e-5,weight_decay=.01)
    scheduler=get_linear_schedule_with_warmup(optimizer,num_warmup_steps=2,num_training_steps=32)
    losses=[];start=time.monotonic()
    def forward(index):
        feat=features[index];batch={k:torch.tensor([feat[k]],dtype=torch.long) for k in ['input_ids','attention_mask','labels']}
        # One sequence: HF's loss is the mean over valid shifted assistant labels.
        return model(**batch,use_cache=False).loss
    for step in range(32):
        model.train();optimizer.zero_grad(set_to_none=True)
        pair=backward_equal_pair(lambda:forward(2*step),lambda:forward(2*step+1))
        torch.nn.utils.clip_grad_norm_([x for x in model.parameters() if x.requires_grad],1.)
        optimizer.step();scheduler.step();losses.append(pair)
        print('REPLAY_STEP',step+1,'new/replay_mean_losses',pair,flush=True)
        if step==15:
            checkpoint=work/'midpoint';model.save_pretrained(checkpoint)
            torch.save({'step':16,'optimizer':optimizer.state_dict(),'scheduler':scheduler.state_dict(),'torch_rng':torch.get_rng_state()},checkpoint/'training_state.pt')
            store.upload_directory(checkpoint,'replay-midpoint.tar')
    train_seconds=time.monotonic()-start
    after={'dev':evaluate(model,tok,dev),'control':evaluate(model,tok,control)}
    after['control']['per_language_total']=6
    a=after['dev']['counts'];b=before['dev']['counts'];ca=after['control']['counts'];cb=before['control']['counts']
    passed=a['fa']>=b['fa']+2 and a['en']>=b['en'] and a['routing']>=b['routing'] and ca['routing']>=max(6,cb['routing'])
    report={'before':before,'after':after,'pilot_gate_passed':passed,'release_approved':False,'steps':32,'train_seconds':train_seconds,'losses':losses,'objective':'0.5 mean(valid shifted tokens in new example) + 0.5 mean(valid shifted tokens in replay example)','base_release':'468938755','gate':'dev fa+2, no en/dev-routing decline; new routing controls at least 6/12 and no decline; not release certification','old_dev_is_not_fresh_holdout':True}
    model.save_pretrained(work/'adapter-pilot');tok.save_pretrained(work/'adapter-pilot')
    (evidence/'report.json').write_text(json.dumps(report,ensure_ascii=False,indent=2));store.upload_directory(evidence,'replay-pilot-evidence.tar');store.upload_directory(work/'adapter-pilot','adapter-pilot.tar')
    public=p.ROOT/'public_reports';public.mkdir(exist_ok=True)
    aggregate={k:v for k,v in report.items() if k not in ['before','after','losses']};aggregate['before']={k:v['counts'] for k,v in before.items()};aggregate['after']={k:v['counts'] for k,v in after.items()}
    (public/'replay-pilot.json').write_text(json.dumps(aggregate,indent=2));print('REPLAY_PILOT_COMPLETE',json.dumps(aggregate),flush=True)
    if not passed:raise SystemExit('REPLAY_PILOT_BLOCKED: no full-run expansion')
if __name__=='__main__':main()
