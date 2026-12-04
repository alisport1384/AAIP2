import ast,copy
from pathlib import Path
import pytest
ROOT=Path(__file__).resolve().parents[1]

def test_micro_gate_rejects_conditional_only_and_wrong_queries():
 node=next(x for x in ast.parse((ROOT/'scripts/aaip2_microfit.py').read_text()).body if isinstance(x,ast.FunctionDef) and x.name=='micro_gate');ns={};exec(compile(ast.Module(body=[node],type_ignores=[]),'gate','exec'),ns)
 tf=[{'first_engine_token_correct':True,'engine_mean_nll':.05} for _ in range(6)];free={'records':[{'engine_correct':True,'passed':True,'cap_hit':False} for _ in range(6)]}
 assert ns['micro_gate'](tf,free)['sanity_passed']
 bad=copy.deepcopy(free);bad['records'][0]['passed']=False;assert ns['micro_gate'](tf,bad)['conditional_fit_passed'];assert not ns['micro_gate'](tf,bad)['sanity_passed']
 bad=copy.deepcopy(tf);bad[0]['engine_mean_nll']=2.;assert not ns['micro_gate'](bad,free)['sanity_passed']
 assert not ns['micro_gate'](tf[:1],free)['sanity_passed']

def test_zero_lora_A_gradient_at_initial_B_zero_is_not_broken_flow():
 torch=pytest.importorskip('torch')
 A=torch.tensor([[.2,.4]],requires_grad=True);B=torch.zeros(2,1,requires_grad=True);x=torch.tensor([1.,2.])
 opt=torch.optim.SGD([A,B],lr=.1)
 loss=((B@A@x)-torch.tensor([1.,-1.])).square().mean();loss.backward()
 assert torch.count_nonzero(A.grad)==0 and torch.count_nonzero(B.grad)>0
 opt.step();opt.zero_grad(set_to_none=True)
 ((B@A@x)-torch.tensor([1.,-1.])).square().mean().backward()
 assert torch.count_nonzero(A.grad)>0 and torch.count_nonzero(B.grad)>0
