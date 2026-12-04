import pytest

def test_unequal_lengths_do_not_change_branch_coefficients():
    torch=pytest.importorskip('torch');F=torch.nn.functional
    from aaip.training.paired_objective import backward_equal_pair
    w=torch.tensor(0.,requires_grad=True)
    def new():return F.cross_entropy(torch.stack((w,-w)).reshape(1,2),torch.zeros(1,dtype=torch.long))
    def replay():return F.cross_entropy(torch.stack((-w,w)).reshape(1,2).repeat(9,1),torch.zeros(9,dtype=torch.long))
    backward_equal_pair(new,replay)
    assert abs(w.grad.item())<1e-7
    w.grad=None
    (new()/10+replay()*9/10).backward()
    assert abs(w.grad.item()-0.8)<1e-6

def test_pair_matches_reference_gradient_with_ignored_padding():
    torch=pytest.importorskip('torch');F=torch.nn.functional
    from aaip.training.paired_objective import backward_equal_pair
    w=torch.tensor(.3,requires_grad=True)
    def branch(sign,padding):
        logits=torch.stack((sign*w,-sign*w)).reshape(1,2).repeat(3+padding,1)
        labels=torch.tensor([0,1,0]+[-100]*padding)
        return F.cross_entropy(logits,labels,ignore_index=-100)
    backward_equal_pair(lambda:branch(1,5),lambda:branch(-1,1));actual=w.grad.clone();w.grad=None
    ((branch(1,0)+branch(-1,0))/2).backward()
    assert torch.allclose(actual,w.grad,atol=1e-7)

def test_qwen_single_sequence_loss_is_shifted_valid_token_mean():
    torch=pytest.importorskip('torch');pytest.importorskip('transformers')
    from transformers import Qwen2Config,Qwen2ForCausalLM
    torch.manual_seed(3)
    model=Qwen2ForCausalLM(Qwen2Config(vocab_size=23,hidden_size=16,intermediate_size=32,num_hidden_layers=1,num_attention_heads=2,num_key_value_heads=2))
    ids=torch.tensor([[1,2,3,4,5,6]])
    labels=torch.tensor([[-100,-100,-100,4,5,-100]])
    output=model(input_ids=ids,labels=labels)
    reference=torch.nn.functional.cross_entropy(output.logits[:,:-1,:].reshape(-1,23),labels[:,1:].reshape(-1),ignore_index=-100)
    assert torch.allclose(output.loss,reference,atol=1e-7)
