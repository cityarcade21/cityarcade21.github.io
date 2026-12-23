#!/usr/bin/env python3
"""몸에 딱 붙는 옷(비치는 스타킹 등)과 살 사이 틈을 최소 G로 벌림(2026-12-23 페이블36): 틈이 너무 좁으면 춤 자세에서 살 점이 옷 밖으로 비침.
쓰는 법: python3 tools/outfit_gap.py <옷 json> <조각 이름> [--gap .06] [--low 몫(아래쪽 그 몫은 그대로, 발·구두 속)] [--src skin|body] [--write]
 - 옷 점마다 면 법선(바깥쪽)을 구하고, 가장 가까운 살 점까지 법선 방향 거리가 G보다 작으면 모자란 만큼 바깥으로 밂. 살이 skin 조각이 없으면 base 파일의 body.
"""
import json,sys,os,numpy as np
from scipy.spatial import cKDTree
a=sys.argv[1:];f=a[0];part=a[1];opt=lambda k,d=None:(a[a.index(k)+1] if k in a else d)
G=float(opt('--gap',.06));lo=float(opt('--low',0));src=opt('--src','skin');d=json.load(open(f))
arr=lambda m:np.array(m['pos'],float).reshape(-1,3)
S=[m for m in d['meshes'] if m['name']==src]
if not S:S=[m for m in json.load(open(os.path.join(os.path.dirname(os.path.dirname(f)),d['base'])))['meshes'] if m['name']=='body']
SP=arr(S[0]);T=cKDTree(SP)
m=[x for x in d['meshes'] if x['name']==part][0];P=arr(m);I=np.array(m['idx']).reshape(-1,3)
# 같은 자리 점은 한 점으로 보고 법선을 구함(솔기에서 벌어지지 않게)
key={};rep=np.zeros(len(P),int)
for i,p in enumerate(np.round(P,3)):rep[i]=key.setdefault(tuple(p),i)
fn=np.cross(P[I[:,1]]-P[I[:,0]],P[I[:,2]]-P[I[:,0]]);N=np.zeros_like(P)
for k in range(3):np.add.at(N,rep[I[:,k]],fn)
N=N[rep];N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9
dist,j=T.query(P);out=((P-SP[j])*N).sum(1)
if np.median(out)<0:N=-N;out=-out          # 면이 안쪽을 보게 감긴 옷
mix=np.clip((P[:,1]-(P[:,1].min()+lo*(P[:,1].max()-P[:,1].min())))/.3,0,1) if lo>0 else np.ones(len(P))
push=np.clip(G-out,0,G*1.5)*mix
# 같은 자리 점은 같은 만큼
mx=np.zeros(len(P));np.maximum.at(mx,rep,push);push=mx[rep]
print(part,'점 %d, 틈 가운데값 %.3f, 벌린 점 %d개(평균 %.3f)'%(len(P),np.median(out),(push>1e-4).sum(),push[push>1e-4].mean() if (push>1e-4).any() else 0))
if '--write' in a:
    Q=P+N*push[:,None];nested=isinstance(m['pos'][0],list)
    m['pos']=[[round(float(x),4) for x in q] for q in Q] if nested else [round(float(x),4) for x in Q.ravel()]
    json.dump(d,open(f,'w'),separators=(',',':'),ensure_ascii=False)
