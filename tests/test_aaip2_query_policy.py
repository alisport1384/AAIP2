import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from aaip2_query_policy import policy_rows,NATIVE,ENGLISH

def test_policy_only_appends_generic_instruction():
 f=[{'id':'f','q':'موضوع فارسی','language':'fa','engine':'pubmed'}];e=[{'id':'e','q':'English topic','language':'en'}];c=[{'id':'c','q':'1+1','language':'en'}]
 r=policy_rows(f,e,c);assert len(r)==5
 assert [x['q'] for x in r[:3]]==['موضوع فارسی','موضوع فارسی'+NATIVE,'موضوع فارسی'+ENGLISH]
 assert [x['q'] for x in r[3:]]==['English topic','1+1']
 assert 'pubmed' not in NATIVE+ENGLISH and 'موضوع فارسی' not in NATIVE+ENGLISH
 assert len({x['id'] for x in r})==5
