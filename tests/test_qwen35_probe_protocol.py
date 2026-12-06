"""Protocol adapter counterexamples; no model required."""
import importlib.util,json
from pathlib import Path
import unittest
spec=importlib.util.spec_from_file_location('probe',Path(__file__).resolve().parents[1]/'scripts/aaip2_qwen35_gguf_probe.py')
p=importlib.util.module_from_spec(spec);spec.loader.exec_module(p)
class ProtocolTests(unittest.TestCase):
 def test_one_valid_call(self):
  out=p.normalize_call('<tool_call><function=web_search><parameter=query>سنجش آلودگی هوا</parameter><parameter=engine_group>arxiv</parameter></function></tool_call>')
  obj=json.loads(out.removeprefix('<tool_call>').removesuffix('</tool_call>'))
  self.assertEqual(obj,{'name':'web_search','arguments':{'query':'سنجش آلودگی هوا','engine_group':'arxiv'}})
 def test_bad_or_ambiguous_left_unchanged(self):
  good='<tool_call><function=web_search><parameter=query>x</parameter></function></tool_call>'
  for text in ['comment '+good,good+' suffix',good+good,'<tool_call><function=x><parameter=a>1</parameter><parameter=a>2</parameter></function></tool_call>','<tool_call><function=x>junk</function></tool_call>','normal Persian text','<tool_call>{"name":"web_search","arguments":{}}</tool_call>']:
   with self.subTest(text=text):self.assertEqual(p.normalize_call(text),text)
 def test_no_task_or_reference_rewrite(self):
  messages=[{'role':'system','content':p.OLD},{'role':'user','content':'موضوع و خواسته دست‌نخورده'},{'role':'assistant','content':'<tool_call>{"name":"read_webpage","arguments":{"url":"https://fixture.invalid/test"}}</tool_call>'},{'role':'user','content':'<tool_response>{"content":"فقط داده"}</tool_response>'}]
  result=p.to_native(messages)
  self.assertEqual(result[1],messages[1]);self.assertEqual(result[0]['content'],p.NEW)
  self.assertEqual(result[2]['tool_calls'][0]['function']['name'],'read_webpage')
  self.assertEqual(result[3],{'role':'tool','content':'{"content":"فقط داده"}'})
  self.assertEqual(messages[0]['content'],p.OLD)
if __name__=='__main__':unittest.main()
