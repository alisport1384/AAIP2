"""Full-vocabulary CE, partitioned by assistant output field, not class restricted."""
def field_balanced_loss(token_losses, engine_indices, query_indices):
    import torch
    if token_losses.ndim != 1 or not torch.isfinite(token_losses).all():
        raise ValueError('expected finite vector of valid shifted assistant token losses')
    n = len(token_losses)
    engine = list(engine_indices)
    query = list(query_indices)
    if not engine or not query:
        raise ValueError('engine and query must both contain supervised tokens')
    if len(set(engine)) != len(engine) or len(set(query)) != len(query):
        raise ValueError('duplicate field token index')
    if set(engine) & set(query) or any(i < 0 or i >= n for i in engine + query):
        raise ValueError('overlap or invalid field index')
    rest = [i for i in range(n) if i not in set(engine + query)]
    if not rest:
        raise ValueError('remaining assistant structure/EOS must be supervised')
    parts = [token_losses[engine].mean(), token_losses[query].mean(), token_losses[rest].mean()]
    return .5 * parts[0] + .25 * parts[1] + .25 * parts[2]
