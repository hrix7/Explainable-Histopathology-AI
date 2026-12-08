"""Synthetic RGB tiles and occlusion sensitivity of a fixed density feature."""
import math,random
from .common import classify
DESCRIPTION='Synthetic RGB cell-density classification with train-only centroids and block occlusion sensitivity. Not histological cancer detection, Grad-CAM or a causal explanation.'
def features(data):
 if len(data)!=24 or any(len(row)!=24 for row in data) or any(len(p)!=3 or any(type(v)!=int or not 0<=v<=255 for v in p) for row in data for p in row):raise ValueError('24 by 24 RGB byte tile required')
 pixels=[p for row in data for p in row];return [sum(p[c] for p in pixels)/len(pixels)/255 for c in range(3)]+[sum(p[0]<110 for p in pixels)/len(pixels)]
def generate(seed):
 rng=random.Random(seed);rows=[]
 for slide in range(15):
  for label,density in enumerate([.15,.4]):
   tile=[[[rng.randrange(50,105),rng.randrange(30,85),rng.randrange(100,160)] if rng.random()<density else [rng.randrange(180,240),rng.randrange(140,210),rng.randrange(170,240)] for x in range(24)] for y in range(24)]
   rows.append({'id':f'slide{slide}-tile{label}','group':f'slide-{slide}','split':['train','train','train','validation','test'][slide%5],'label':label,'data':tile})
 return rows
def occlusion(tile):
 features(tile);base=features(tile)[3];out=[]
 for y in range(0,24,6):
  for x in range(0,24,6):
   masked=[[([220,180,210] if x<=i<x+6 and y<=j<y+6 else p[:]) for i,p in enumerate(row)] for j,row in enumerate(tile)]
   out.append({'x':x,'y':y,'size':6,'density_score_drop':base-features(masked)[3]})
 return out
def evaluate(rows):
 out=classify(rows,features,2);out['occlusion_example']=occlusion(next(r['data'] for r in rows if r['split']=='test'));return out
