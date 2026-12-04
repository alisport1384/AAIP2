import json
from aaip.eval.golden_250_runner import _generate_via_openai_endpoint

def test_native_continuation_uses_tool_role_and_honest_unavailable(monkeypatch):
    requests=[]
    call={'id':'orig','type':'function','function':{'name':'web_search','arguments':'{"query":"q","engine_group":"general_web"}'}}
    replies=[{'content':'','tool_calls':[call]}, {'content':'اطلاعات ابزار در دسترس نیست.'}]
    class Response:
        def __enter__(self):return self
        def __exit__(self,*args):pass
        def read(self):
            msg=replies.pop(0)
            return json.dumps({'choices':[{'message':msg,'finish_reason':'tool_calls' if msg.get('tool_calls') else 'stop'}]}).encode()
    def request(req,**kwargs):requests.append(json.loads(req.data));return Response()
    monkeypatch.setattr('urllib.request.urlopen',request)
    items=[{'id':'probe','bucket':'false_premise','prompt':'یک ادعا را بررسی کن'}]
    pred=_generate_via_openai_endpoint(items,base_url='http://unused',model_name='test',system_prompt='test',native_continuation=True)
    assert len(requests)==2
    history=requests[1]['messages']
    assert history[-1]['role']=='tool'
    assert history[-2]['tool_calls'][0]['id']==history[-1]['tool_call_id']
    assert json.loads(history[-1]['content'])['status']=='unavailable'
    assert 'اطلاعات' in pred['probe']['output']
    assert len(pred['probe']['tool_calls'])==1

def test_default_and_routing_never_gain_diagnostic_continuation(monkeypatch):
    count=[]
    class Response:
        def __enter__(self):return self
        def __exit__(self,*args):pass
        def read(self):return json.dumps({'choices':[{'message':{'content':'','tool_calls':[{'function':{'name':'kb_list_categories','arguments':'{}'}}]},'finish_reason':'tool_calls'}]}).encode()
    def request(*args,**kwargs):count.append(1);return Response()
    monkeypatch.setattr('urllib.request.urlopen',request)
    for bucket,enabled in [('false_premise',False),('multi_engine_and_bash',True)]:
        _generate_via_openai_endpoint([{'id':'p','bucket':bucket,'prompt':'آزمون'}],base_url='http://unused',model_name='t',system_prompt='t',native_continuation=enabled)
    assert len(count)==2
