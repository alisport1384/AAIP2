import requests,hashlib,json
from pathlib import Path
out=Path('/home/user/AAIP2/experiments/qwen35_official_v1');out.mkdir(exist_ok=True,parents=True)
rev='1c0b5292de5ccd62235595d1557c0d70d46c3d9d';base='https://huggingface.co/ggml-org/Qwen3.5-0.8B-GGUF'
meta=requests.get('https://huggingface.co/api/models/ggml-org/Qwen3.5-0.8B-GGUF/revision/'+rev+'?blobs=true');meta.raise_for_status();data=meta.json();file=next(x for x in data['siblings'] if x['rfilename']=='Qwen3.5-0.8B-Q4_0.gguf')
path=Path('/home/user/qwen35-runtime/.cache/model.gguf');path.parent.mkdir(exist_ok=True);r=requests.get(base+'/resolve/'+rev+'/'+file['rfilename'],stream=True);r.raise_for_status();h=hashlib.sha256()
with path.open('wb') as f:
 for b in r.iter_content(4*1024*1024):f.write(b);h.update(b)
assert h.hexdigest()==file['lfs']['sha256'];src=requests.get(base+'/raw/'+rev+'/.src_sha');src.raise_for_status()
(out/'model-provenance.json').write_text(json.dumps({'repo':'ggml-org/Qwen3.5-0.8B-GGUF','revision':rev,'file':file,'download_sha256':h.hexdigest(),'source_revision_file':src.text,'license':'Apache-2.0','kind':'Converted official post-trained model; not Persian-Agent','target_model_changed':False},indent=2)+'\n');print('MODEL_DOWNLOADED_AND_SHA_VERIFIED',file,flush=True)
for name in ['config.json','tokenizer_config.json','chat_template.jinja']:
 r=requests.get('https://huggingface.co/Qwen/Qwen3.5-0.8B/resolve/2fc06364715b967f1860aea9cf38778875588b17/'+name);r.raise_for_status();(out/name).write_text(r.text)
