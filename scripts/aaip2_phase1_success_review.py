"""Offline falsification of structural-only success; no model/training involved."""
from aaip.eval.evaluate_phase1 import load_benchmark,score_response,summarize_scores

def structural_counterexample(path='eval/phase1_persian_thinking_benchmark.jsonl'):
 rows=load_benchmark(path)
 direct='امروز دربارهٔ باغچه و گل‌های رنگارنگ صحبت می‌کنم.'
 thinking='<think>من چند نکته را با دقت بررسی می‌کنم و سپس پاسخ کوتاهی می‌نویسم.</think>\n'+direct
 return summarize_scores([score_response(r,thinking if r['expect_thinking'] else direct) for r in rows])
if __name__=='__main__':
 import json
 print(json.dumps({'synthetic_counterexample_not_model_inference':True,'summary':structural_counterexample()},ensure_ascii=False,indent=2))
