"""Token-span diagnostics only. No new loss objective or training."""
import re

def field_positions(text,offsets,assistant_spans,field):
 matches=[m for m in re.finditer(r'"'+re.escape(field)+r'"\s*:\s*"([^"\\]*(?:\\.[^"\\]*)*)"',text) if any(a<=m.start()<b for a,b in assistant_spans)]
 if len(matches)!=1:raise ValueError('expected one assistant field: '+field)
 start,end=matches[0].span(1)
 positions=[i for i,(s,e) in enumerate(offsets) if e>s and s<end and e>start]
 if not positions or positions[0]==0:raise ValueError('no causal field tokens')
 return positions,(start,end)

def selected_cross_entropy(logits,ids,positions):
 import torch
 targets=torch.tensor([ids[i] for i in positions],device=logits.device,dtype=torch.long)
 return torch.nn.functional.cross_entropy(logits[0].float(),targets,reduction='none')
