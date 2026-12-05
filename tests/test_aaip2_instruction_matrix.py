import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from aaip2_instruction_matrix import build,score

def test_matrix_and_scoring_do_not_equate_contains_with_exact():
 r=build();assert len(r)==24
 s=score('موضوع اصلی کمبود آب است','کمبود آب',False);assert s['contains'] and not s['exact']
 assert score('«کمبود آب»','کمبود آب',False)['exact']
 assert not score('کمبود آب','کمبود آب',True)['exact']

def test_pairing():
 r=build()
 assert all(sum(x['language']==lang and x['task']==task for x in r)==4 for lang in ['fa','en'] for task in ['echo','marked','unmarked'])
