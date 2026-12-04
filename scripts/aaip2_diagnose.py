"""No-training matched diagnostic. Private raw outputs; never a release certificate."""
import argparse,json,os,subprocess,sys,time,urllib.request
from pathlib import Path
import aaip2_run as p
from aaip.training.durable import DraftStore
from aaip.eval.golden_250_runner import _generate_via_openai_endpoint,evaluate_golden_250_predictions,EPISTEMIC_CORE_SYSTEM_PROMPT
from aaip.eval.golden_eval_250 import load_golden_eval_250

def main():
 ap=argparse.ArgumentParser();ap.add_argument('--tools-probe',action='store_true');ap.add_argument('--ablation',action='store_true');ap.add_argument('--native-continuation',action='store_true');ap.add_argument('--variant',choices=['source-f16','final-f16','final-q4','stock-f16'],required=True);a=ap.parse_args()
 tag=a.variant+('-native-continuation' if a.native_continuation else '');store=DraftStore();work=p.WORK/'diagnostics'/tag;work.mkdir(parents=True,exist_ok=True)
 store.restore_directory('llama-binaries.tar',p.LLAMA/'build');server=p.LLAMA/'build/bin/llama-server';server.chmod(0o755)
 if a.variant in ('source-f16','stock-f16'):
  if a.variant=='source-f16':
   store.restore_directory('base-hf.tar',p.WORK)
   hf_path=p.BASE
  else:
   from huggingface_hub import snapshot_download
   hf_path=Path(snapshot_download('Qwen/Qwen2.5-0.5B-Instruct',revision=p.MODEL_REVISION,allow_patterns=['*.json','*.safetensors','*.txt','*.model','*.jinja']))
  # Fetch the exact pinned converter and build dependencies through the shared setup.
  converter=work/'converter-source'
  p.run('git','clone','--filter=blob:none','https://github.com/ggml-org/llama.cpp.git',str(converter))
  p.run('git','-C',str(converter),'checkout',p.LLAMA_REVISION)
  model=work/'source-f16.gguf'
  p.run(sys.executable,str(converter/'convert_hf_to_gguf.py'),str(hf_path),'--outtype','f16','--outfile',str(model))
 else:
  name='aaip2-core-0.5b-'+('f16' if a.variant=='final-f16' else 'Q4_K_M')+'.gguf'
  model=store.download(name,work/name)
 log=(work/'server.log').open('w')
 proc=subprocess.Popen([str(server),'-m',str(model),'--host','127.0.0.1','--port','8097','-c','4096','--parallel','1','-t','4','--no-webui','-ngl','0','--jinja'],stdout=log,stderr=subprocess.STDOUT)
 try:
  for i in range(120):
   if proc.poll() is not None:raise RuntimeError('server exited; see private log')
   try:
    with urllib.request.urlopen('http://127.0.0.1:8097/health',timeout=2) as r:
     if r.status==200:break
   except Exception:time.sleep(1)
  else:raise TimeoutError('server health')
  if a.ablation:
   from aaip2_prompt_probe import run_probe
   run_probe(work,a.variant,store,p.ROOT,tools_probe=a.tools_probe)
   return
  allitems=load_golden_eval_250();counts={};items=[]
  for it in allitems:
   b=it['bucket'];counts[b]=counts.get(b,0)+1
   if counts[b]<=5:items.append(it)
  preds=_generate_via_openai_endpoint(items,base_url='http://127.0.0.1:8097',model_name='diagnostic',system_prompt=EPISTEMIC_CORE_SYSTEM_PROMPT,cache_path=work/'raw-predictions.jsonl',native_continuation=a.native_continuation)
  report=evaluate_golden_250_predictions(items,preds,stage='phase6_core',verify_locks=True)
  report['diagnostic_variant']=tag;report['not_release_evaluation']=True
  (work/'report.json').write_text(json.dumps(report,ensure_ascii=False,indent=2))
  # Keep complete records privately, only aggregate reports in public artifact.
  record=work/'records';record.mkdir(exist_ok=True)
  for name in ['raw-predictions.jsonl','report.json']:(record/name).write_bytes((work/name).read_bytes())
  store.upload_directory(record,'diagnostic-'+tag+'.tar')
  public=p.ROOT/'public_reports';public.mkdir(exist_ok=True)
  (public/('diagnostic-'+tag+'.json')).write_text(json.dumps({k:v for k,v in report.items() if k!='failures_sample'},ensure_ascii=False,indent=2))
  print('DIAGNOSTIC_COMPLETE',a.variant,json.dumps(report['metrics']),flush=True)
 finally:
  proc.terminate();proc.wait(timeout=30);log.close()
if __name__=='__main__':main()
