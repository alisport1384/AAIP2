import importlib.util
from pathlib import Path
import pytest
ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('fit_metrics',ROOT/'scripts/aaip2_fit_metrics.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)

def test_field_span_excludes_user_and_json_key():
 text='user {"engine_group": "code"}\nassistant {"engine_group": "general_web"}'
 a=text.index('assistant');offsets=[(i,i+1) for i in range(len(text))]
 positions,span=m.field_positions(text,offsets,[(a,len(text))],'engine_group')
 assert ''.join(text[i] for i in positions)=='general_web'
 with pytest.raises(ValueError):m.field_positions(text,offsets,[(0,len(text))],'engine_group')

def test_no_empty_or_noncausal_field():
 with pytest.raises(ValueError):m.field_positions('{"engine_group": ""}',[(0,1)],[(0,20)],'engine_group')

def test_selected_logits_match_shifted_full_reference():
 torch=pytest.importorskip('torch');pytest.importorskip('transformers')
 from transformers import Qwen2Config,Qwen2ForCausalLM
 torch.manual_seed(3)
 model=Qwen2ForCausalLM(Qwen2Config(vocab_size=23,hidden_size=16,intermediate_size=32,num_hidden_layers=1,num_attention_heads=2,num_key_value_heads=2)).eval()
 ids=[1,2,3,4,5,6];positions=[2,4,5];inputs=torch.tensor([ids])
 with torch.inference_mode():
  full=model(input_ids=inputs).logits
  selected=model(input_ids=inputs,logits_to_keep=torch.tensor([i-1 for i in positions])).logits
  actual=m.selected_cross_entropy(selected,ids,positions)
  reference=torch.nn.functional.cross_entropy(full[0,torch.tensor(positions)-1],inputs[0,positions],reduction='none')
 assert torch.allclose(actual,reference,atol=1e-6)
