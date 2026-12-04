import pytest

def test_field_coefficients_do_not_follow_field_lengths():
 torch=pytest.importorskip('torch')
 from aaip.training.field_objective import field_balanced_loss
 losses=torch.arange(13,dtype=torch.float32,requires_grad=True)
 field_balanced_loss(losses,[0],[1,2,3,4]).backward()
 assert torch.allclose(losses.grad[0],torch.tensor(.5))
 assert torch.allclose(losses.grad[1:5],torch.full((4,),.25/4))
 assert torch.allclose(losses.grad[5:],torch.full((8,),.25/8))

def test_invalid_field_partitions_are_rejected():
 torch=pytest.importorskip('torch')
 from aaip.training.field_objective import field_balanced_loss
 for losses,e,q in [(torch.ones(4),[],[1]),(torch.ones(4),[1],[1]),(torch.ones(4),[0,0],[1]),(torch.ones(4),[0],[-1]),(torch.ones(2),[0],[1]),(torch.tensor([1.,float('nan'),2.]),[0],[1])]:
  with pytest.raises(ValueError):field_balanced_loss(losses,e,q)

def test_field_loss_and_gradient_equal_full_qwen_reference():
 torch=pytest.importorskip('torch');pytest.importorskip('transformers')
 from transformers import Qwen2Config,Qwen2ForCausalLM
 from aaip.training.field_objective import field_balanced_loss
 torch.manual_seed(7)
 model=Qwen2ForCausalLM(Qwen2Config(vocab_size=23,hidden_size=16,intermediate_size=32,num_hidden_layers=1,num_attention_heads=2,num_key_value_heads=2)).eval()
 ids=torch.tensor([[1,2,3,4,5,6,7,8]]);labels=torch.tensor([[-100,-100,3,4,5,6,7,8]])
 positions=torch.where(labels[0,1:]!=-100)[0]+1
 out=model(input_ids=ids,logits_to_keep=positions-1).logits
 loss=field_balanced_loss(torch.nn.functional.cross_entropy(out[0],labels[0,positions],reduction='none'),[2],[0,1]);loss.backward()
 grad=model.lm_head.weight.grad.clone();model.zero_grad(set_to_none=True)
 full=model(input_ids=ids).logits
 v=torch.nn.functional.cross_entropy(full[0,:-1],labels[0,1:],ignore_index=-100,reduction='none')[positions-1]
 ref=.5*v[2]+.25*v[:2].mean()+.25*v[3:].mean();ref.backward()
 assert torch.allclose(loss,ref,atol=1e-6)
 assert torch.allclose(grad,model.lm_head.weight.grad,atol=1e-6)

def test_balanced_field_loss_is_not_a_guarantee_of_each_field_improving():
 # Counterexample: total objective can improve while query loss worsens.
 torch=pytest.importorskip('torch')
 from aaip.training.field_objective import field_balanced_loss
 before=field_balanced_loss(torch.tensor([4.,1.,1.]),[0],[1])
 after=field_balanced_loss(torch.tensor([1.,3.,1.]),[0],[1])
 assert after<before # Query worsened 1 -> 3 despite lower weighted objective.
