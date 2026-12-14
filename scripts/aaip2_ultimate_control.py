"""Prepare the full authorized curriculum, dispatch sequential durable stages,
and export compact weights. No model tests or benchmark runs are performed.
"""
import os,sys,json,subprocess
from pathlib import Path
from aaip.training.durable import DraftStore,sha256
from aaip.training.sharded import ShardedDraftStore
from aaip2_qwen3_prepare import ROOT,WORK

def run(*args):subprocess.run(list(args),check=True,cwd=ROOT)
def main():
 store=ShardedDraftStore(os.environ['QWEN3_RELEASE_ID']);mode=sys.argv[1]
 if mode=='prepare':
  if not any(a['name']=='ultimate-data.tar.sha256' for a in store.assets()):run(sys.executable,'scripts/aaip2_qwen3_prepare.py')
  run(sys.executable,'scripts/aaip2_ultimate_data.py')
 elif mode=='next':
  p=ROOT/'public_reports/ultimate/next.json';d=json.loads(p.read_text());stage=d['stage']
  if stage is None:stage='export'
  store.json_request('POST','/actions/workflows/aaip2_qwen3_ultimate.yml/dispatches',json={'ref':'main','inputs':{'release_id':store.release_id,'stage':stage}})
  print('ULTIMATE_SUCCESSOR_DISPATCHED',stage,flush=True)
 elif mode=='export':
  store.restore_directory('core_final_merged.tar',WORK);store.restore_directory('critic_dpo_final.tar',WORK)
  from aaip2_run import LLAMA_REVISION
  source=WORK/'llama.cpp';run('git','clone','--filter=blob:none','https://github.com/ggml-org/llama.cpp.git',str(source));run('git','-C',str(source),'checkout',LLAMA_REVISION)
  run('cmake','-S',str(source),'-B',str(source/'build'),'-DGGML_CUDA=OFF','-DLLAMA_CURL=OFF','-DLLAMA_BUILD_TESTS=OFF','-DLLAMA_BUILD_EXAMPLES=ON')
  run('cmake','--build',str(source/'build'),'--config','Release','--target','llama-quantize','-j','2')
  out=WORK/'compact-deliverable';out.mkdir(parents=True,exist_ok=True);f16=WORK/'core-f16.gguf'
  run(sys.executable,str(source/'convert_hf_to_gguf.py'),str(WORK/'core_final_merged'),'--outfile',str(f16),'--outtype','f16')
  run(str(source/'build/bin/llama-quantize'),str(f16),str(out/'AAIP2-Qwen3-Core-Q4_K_M.gguf'),'Q4_K_M')
  run(sys.executable,str(source/'convert_lora_to_gguf.py'),str(WORK/'critic_dpo_final'),'--base',str(WORK/'core_final_merged'),'--outfile',str(out/'AAIP2-Critic-r4.gguf'),'--outtype','f16')
  manifest={'model':'Qwen/Qwen3-0.6B','critic_rank':4,'llama_cpp_revision':LLAMA_REVISION,'files':{p.name:{'bytes':p.stat().st_size,'sha256':sha256(p)} for p in out.glob('*.gguf')},'quality_certified':False,'target_32bit_measured':False,'evaluations_performed':False,'vault_write_policy':'arbiter only, runtime dry-run remains enabled'}
  (out/'manifest.json').write_text(json.dumps(manifest,indent=2));store.upload_directory(out,'compact-deliverable.tar')
  public=ROOT/'public_reports/ultimate';public.mkdir(parents=True,exist_ok=True);(public/'final-export.json').write_text(json.dumps(manifest,indent=2));print('ULTIMATE_EXPORT_COMPLETE',json.dumps(manifest),flush=True)
 else:raise ValueError(mode)
if __name__=='__main__':main()
