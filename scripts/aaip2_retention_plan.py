"""Locked practical candidate, not a single-variable ablation."""
import random
from collections import Counter

def plan():
 rng=random.Random(42);streams={}
 for kind,size,repeats in [('route',48,3),('direct',24,2),('retention',64,2)]:
  streams[kind]=[]
  for _ in range(repeats):
   ids=list(range(size));rng.shuffle(ids);streams[kind]+=ids
 # 96 of 128 retention indices consumed: one full epoch + half epoch.
 return [{k:streams[k][i*n:(i+1)*n] for k,n in [('route',6),('direct',2),('retention',4)]} for i in range(24)]

def retention_gates(before,after):
 lost=[x['item']['id'] for x,y in zip(before['records'],after['records']) if x['exact'] and not y['exact']]
 slices=after['slices'];return {'retention_floor':all(v['exact']>=6 for v in slices.values()),'retention_no_lost_base':not lost},lost
