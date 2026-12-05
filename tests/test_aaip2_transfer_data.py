import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from aaip2_transfer_data import transfer_rows,query_match

def test_transfer_matrix():
 rows=transfer_rows();assert len(rows)==36 and len({r['q'] for r in rows})==36
 assert sum(r['slice']=='new_topic' for r in rows)==24

def test_query_aliases_reject_memorized_topic():
 a=[['coral','bleaching'],['سفیدشدگی','مرجان']]
 assert query_match('coral bleaching review',a)
 assert query_match('سفیدشدگی مرجان ها',a)
 assert not query_match('air pollution',a)
 assert not query_match('coral ecology',a)
