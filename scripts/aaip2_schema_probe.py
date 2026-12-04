"""Fixed-weight diagnostic only: description x output budget; never certify release."""
import copy,json,os
import torch
from transformers import AutoModelForCausalLM,AutoTokenizer,set_seed
import aaip2_run as p
from aaip.training.durable import DraftStore
from aaip2_bilingual_pilot import TOOLS,SYSTEM
from aaip2_replay_pilot import routing_controls
from aaip.eval.golden_250_runner import _extract_tool_calls
from aaip.tools.contracts import validate_tool_call_arguments

def main():
 set_seed(42);torch.set_num_threads(4);torch.set_num_interop_threads(1)
 work=p.WORK/'schema-probe';work.mkdir(parents=True,exist_ok=True)
 DraftStore('468938755').restore_directory('merged-fp16.tar',work)
 tok=AutoTokenizer.from_pretrained(work/'merged_fp16')
 model=AutoModelForCausalLM.from_pretrained(work/'merged_fp16',dtype=torch.float32,attn_implementation='eager').eval()
 enriched=copy.deepcopy(TOOLS)
 for t in enriched:
  if t['function']['name']=='web_search':
   t['function']['parameters']['properties']['engine_group']['description']='Choose by source type: general_web for official websites and general web; arxiv for preprints; pubmed for biomedical studies and clinical trials; code for GitHub repositories and issues; scholar for scholarly citations and Crossref; news_wiki for news and encyclopedia articles.'
 records=[]
 paired=os.environ.get('PROBE_MODE')=='explicit_pairs'
 conditions=[('semantic',TOOLS),('explicit',TOOLS)] if paired else [('compact',TOOLS),('engine_description',enriched)]
 for name,tools in conditions:
  for budget in ([192] if paired else [80,192]):
   for source_item in routing_controls():
    item=copy.deepcopy(source_item)
    if name=='explicit':item['q']+=(' از گروه موتور '+item['engine']+' استفاده کن.' if item['language']=='fa' else ' Use engine_group '+item['engine']+'.')
    ids=tok.apply_chat_template([{'role':'system','content':SYSTEM},{'role':'user','content':item['q']}],tools=tools,tokenize=True,add_generation_prompt=True,return_tensors='pt')
    with torch.inference_mode():out=model.generate(ids,attention_mask=torch.ones_like(ids),max_new_tokens=budget,do_sample=False,use_cache=True,pad_token_id=tok.pad_token_id)
    new=out[0,ids.shape[1]:];text=tok.decode(new,skip_special_tokens=True).strip();calls=_extract_tool_calls(text)
    valid=[c for c in calls if c.get('name')=='web_search' and validate_tool_call_arguments('web_search',c.get('arguments',{}))[0]]
    engine=any(c['arguments']['engine_group']==item['engine'] for c in valid)
    strict=any(c['arguments']['engine_group']==item['engine'] and all(t in c['arguments']['query'].lower() for t in item['query_terms']) for c in valid)
    hit=len(new)>=budget
    records.append({'condition':name,'budget':budget,'item':item,'prompt_tokens':ids.shape[1],'new_tokens':len(new),'cap_hit':hit,'last_token_id':int(new[-1]),'output':text,'calls':calls,'valid_call':bool(valid),'engine_correct':engine,'strict_pass':strict and not hit})
    print('SCHEMA_PROBE',name,budget,item['id'],engine,strict,hit,flush=True)
    public=p.ROOT/'public_reports';public.mkdir(exist_ok=True)
    (public/'schema-probe.json').write_text(json.dumps({'diagnostic_only':True,'release_approved':False,'base_release':'468938755','probe_mode':os.environ.get('PROBE_MODE','schema_budget'),'records':records},ensure_ascii=False,indent=2))
if __name__=='__main__':main()
