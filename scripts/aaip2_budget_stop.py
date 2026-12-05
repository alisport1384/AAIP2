"""Budget guard: checkpoint the last completed update before controlled failure."""
def enforce_budget(elapsed,limit,completed_steps,persist):
 if elapsed<=limit:return False
 if completed_steps<0:raise ValueError('negative completed step count')
 persist(completed_steps)  # Never suppress persistence errors or pretend success.
 raise TimeoutError(f'training budget exceeded after {completed_steps} completed updates; stop state persisted')
