"""Equal-example paired objective, independent of Trainer/token-count normalization."""
def backward_equal_pair(new_forward, replay_forward):
    import torch
    values=[]
    for forward in (new_forward,replay_forward):
        loss=forward()
        if loss.ndim!=0 or not torch.isfinite(loss):
            raise ValueError('each branch must yield a finite scalar mean-token loss')
        values.append(float(loss.detach()))
        (loss*0.5).backward()
    return values
