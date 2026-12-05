from aaip2_contract_diagnostic import route_diagnostics,schema_diagnostic

def test_schema_preserves_contract_not_descriptions():
 d=schema_diagnostic();assert d['names_required_enums_preserved'];assert d['tool_descriptions_compact']==0;assert d['tool_descriptions_full']>0

def test_multi_call_is_not_semantic_pass():
 call={'name':'web_search','arguments':{'query':'heat stress','engine_group':'scholar'}}
 r={'item':{'kind':'route','language':'fa','engine':'scholar','query_aliases':[['heat','stress']]},'calls':[call,call],'passed':False}
 d=route_diagnostics([r])['fa']['counts'];assert d['both']==0 and d['neither_or_invalid']==1

def test_engine_correct_does_not_imply_query_correct():
 r={'item':{'kind':'route','language':'en','engine':'scholar','query_aliases':[['heat','stress']]},'calls':[{'name':'web_search','arguments':{'query':'unrelated','engine_group':'scholar'}}],'passed':False}
 d=route_diagnostics([r])['en']['counts'];assert d['engine_only']==1 and d['query_matches']==0
