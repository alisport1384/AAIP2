"""Offline host correctness checks; no assertion of model answer quality."""
import unittest
from unittest.mock import patch
import server
class ToolTests(unittest.TestCase):
 def test_safe_links(self):
  self.assertEqual(server.normalize([{'url':'javascript:alert(1)','snippet':'bad'}],'test'),[])
 def test_reasoning_filter(self):
  self.assertEqual(server.clean('<think>private</think>final'),'final')
  self.assertEqual(server.clean('<think>private'),'')
 def test_refuses_without_evidence(self):
  with patch.object(server,'search',return_value={'query':'x','sources':[],'attempts':[],'cached':False}),patch.object(server,'complete',side_effect=AssertionError('must not generate')):
   self.assertEqual(server.answer(server.Chat(message='x'))['review']['status'],'not_run_no_evidence')
if __name__=='__main__':unittest.main()
