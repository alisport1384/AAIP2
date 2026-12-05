import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from aaip2_gradient_geometry import geometry

def test_negative_pair_is_not_causal_or_mixture_failure():
 # FA=(1,0), EN=(-1,2), direct=(2,2): FA.EN<0, but all tasks descend under -mixture.
 g=geometry([[1,-1,2],[-1,5,2],[2,2,8]])
 assert g['cosines'][0][1]<0
 assert g['first_order_loss_change_sign_for_negative_mixture']==['decrease']*3

def test_zero_gradient_cosine_is_undefined():
 assert geometry([[0,0,0],[0,1,0],[0,0,1]])['cosines'][0][1] is None
