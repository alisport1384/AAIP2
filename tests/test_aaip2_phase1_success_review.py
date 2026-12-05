from aaip2_phase1_success_review import structural_counterexample

def test_structural_metric_is_not_task_correctness():
 # Documents the current metric's limitation, NOT a semantic-gate fix.
 r=structural_counterexample()
 assert r['count']==30 and r['structural_pass_rate']==1.0
