"""Merge isolated pilot and evaluate the unchanged full Golden-250 on CPU Q4."""
import json,os,subprocess,sys,time,urllib.request,gc
import torch
from transformers import AutoModelForCausalLM,AutoTokenizer
from peft import PeftModel
import aaip2_run as p
from aaip.training.durable import DraftStore
from aaip.eval.golden_250_runner import _generate_via_openai_endpoint,evaluate_golden_250_predictions,EPISTEMIC_CORE_SYSTEM_PROMPT
from aaip.eval.golden_eval_250 import load_golden_eval_250

def main():
 torch.set_num_threads(4)
 rid=os.environ['PILOT_RELEASE_ID'];assert rid!='468938755'
 store=DraftStore(rid);original=DraftStore('468938755');work=p.WORK/'pilot-full-eval';work.mkdir(parents=True,exist_ok=True)
 original.restore_directory('merged-fp16.tar',work);store.restore_directory('adapter-pilot.tar',work)
 tok=AutoTokenizer.from_pretrained(work/'merged_fp16')
 base=AutoModelForCausalLM.from_pretrained(work/'merged_fp16',dtype=torch.float32,attn_implementation='eager')
 model=PeftModel.from_pretrained(base,work/'adapter-pilot').merge_and_unload(safe_merge=True)
 model.to(torch.float16);model.config.use_cache=True;model.save_pretrained(work/'pilot-merged',safe_serialization=True);tok.save_pretrained(work/'pilot-merged');del model,base;gc.collect()
 original.restore_directory('llama-binaries.tar',p.LLAMA/'build')
 for name in ['llama-server','llama-quantize']:(p.LLAMA/'build/bin'/name).chmod(0o755)
 source=work/'converter-source';p.run('git','clone','--filter=blob:none','https://github.com/ggml-org/llama.cpp.git',str(source));p.run('git','-C',str(source),'checkout',p.LLAMA_REVISION)
 f16=work/'pilot-f16.gguf';q4=work/'pilot-Q4_K_M.gguf'
 p.run(sys.executable,str(source/'convert_hf_to_gguf.py'),str(work/'pilot-merged'),'--outtype','f16','--outfile',str(f16))
 p.run(str(p.LLAMA/'build/bin/llama-quantize'),str(f16),str(q4),'Q4_K_M')
 store.upload(f16);store.upload(q4)
 log=(work/'server.log').open('w');proc=subprocess.Popen([str(p.LLAMA/'build/bin/llama-server'),'-m',str(q4),'--host','127.0.0.1','--port','8097','-c','4096','--parallel','1','-t','4','--no-webui','-ngl','0','--jinja'],stdout=log,stderr=subprocess.STDOUT)
 try:
  for i in range(120):
   if proc.poll() is not None:raise RuntimeError('server exited')
   try:
    with urllib.request.urlopen('http://127.0.0.1:8097/health',timeout=2) as r:
     if r.status==200:break
   except Exception:time.sleep(1)
  else:raise TimeoutError('server health')
  items=load_golden_eval_250();assert len(items)==250
  private=work/'records';private.mkdir(exist_ok=True)
  raw=private/'raw-predictions.jsonl';assert not raw.exists(),'must start fresh, no prediction reuse'
  preds=_generate_via_openai_endpoint(items,base_url='http://127.0.0.1:8097',model_name='pilot',system_prompt=EPISTEMIC_CORE_SYSTEM_PROMPT,cache_path=raw)
  report=evaluate_golden_250_predictions(items,preds,stage='phase6_core',verify_locks=True)
  report['model_variant']='isolated-bilingual-pilot-Q4';report['comparison_baseline_overall']=0.248
  (private/'report.json').write_text(json.dumps(report,ensure_ascii=False,indent=2))
  store.upload_directory(private,'pilot-full-250-evaluation.tar')
  public=p.ROOT/'public_reports';public.mkdir(exist_ok=True);(public/'pilot-golden-250.json').write_text(json.dumps(report,ensure_ascii=False,indent=2))
  print('PILOT_FULL_250_COMPLETE',json.dumps(report['metrics']), 'APPROVED',report['approved_for_release'],flush=True)
  if not report['approved_for_release']:raise SystemExit('PILOT_MODEL_BLOCKED_BY_UNCHANGED_FULL_250_GATE')
 finally:proc.terminate();proc.wait(timeout=30);log.close()
if __name__=='__main__':main()
