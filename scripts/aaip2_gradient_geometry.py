"""Local first-order geometry only, not an Adam update or causal diagnosis."""
import math

def geometry(gram,weights=(.25,.25,.5)):
 n=len(weights);assert len(gram)==n and all(len(r)==n for r in gram)
 assert all(math.isfinite(x) for r in gram for x in r)
 norms=[math.sqrt(max(0.,gram[i][i])) for i in range(n)]
 cos=[[gram[i][j]/(norms[i]*norms[j]) if norms[i]*norms[j]>0 else None for j in range(n)] for i in range(n)]
 dots=[sum(weights[j]*gram[i][j] for j in range(n)) for i in range(n)]
 return {'norms':norms,'cosines':cos,'dot_with_weighted_mixture':dots,'first_order_loss_change_sign_for_negative_mixture':['increase' if x<0 else 'decrease' if x>0 else 'stationary' for x in dots],'weights':weights}
