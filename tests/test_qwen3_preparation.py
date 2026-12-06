"""Native assistant-only masking counterexamples without model weights."""
import unittest
from tokenizers import Tokenizer,models,pre_tokenizers,trainers
from aaip2_qwen3_prepare import native_features,norm
TEMPLATE='{% for m in messages %}{{ "<|im_start|>"+m.role+"\n"+m.content+"<|im_end|>\n" }}{% endfor %}'
class Preparation(unittest.TestCase):
 def setUp(self):
  self.tok=Tokenizer(models.BPE(unk_token='[UNK]'));self.tok.pre_tokenizer=pre_tokenizers.ByteLevel(add_prefix_space=False)
  self.tok.train_from_iterator(['user assistant system tool secret q a masked evidence first second'],trainers.BpeTrainer(vocab_size=300,special_tokens=['[UNK]','<|im_start|>','<|im_end|>']))
 def test_user_and_tool_masked(self):
  msgs=[{'role':'system','content':'secret'},{'role':'user','content':'q'},{'role':'assistant','content':'first'},{'role':'tool','content':'masked evidence'},{'role':'assistant','content':'second'}]
  f=native_features(msgs,TEMPLATE,self.tok)
  text=''.join(self.tok.decode([x],skip_special_tokens=False) for x in f['labels'] if x!=-100)
  self.assertIn('first',text);self.assertIn('second',text);self.assertNotIn('secret',text);self.assertNotIn('evidence',text)
 def test_never_truncate(self):
  self.assertIsNone(native_features([{'role':'user','content':'q '*100},{'role':'assistant','content':'a'}],TEMPLATE,self.tok,max_length=5))
 def test_persian_normalization(self):self.assertEqual(norm('يك\u200c چیز'),norm('یک چیز'))
if __name__=='__main__':unittest.main()
