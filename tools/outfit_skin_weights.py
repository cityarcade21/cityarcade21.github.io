#!/usr/bin/env python3
"""몸에 붙는 옷(스타킹·반바지 등)의 뼈 무게를 바로 밑 살의 무게로 바꿈(2026-12-23 페이블36).
서 있을 때는 안 뚫는데 춤 자세에서만 살이 옷을 뚫는 까닭: 옷 점과 그 밑 살 점의 뼈 무게가 달라(예: 스타킹 윗단 허벅지 .95 / 살 .77) 굽힐 때 서로 다르게 움직임.
쓰는 법: python3 tools/outfit_skin_weights.py <옷 json> <조각 이름[,조각…]> [--src 살 조각 이름(기본 skin, 없으면 base 파일의 body)] [--k 4] [--ymin v] [--ymax v] [--low 몫] [--write]
 - 옷 점마다 가장 가까운 살 점 k개의 무게를 거리 거꾸로 섞어 넣음(가장 큰 4개만 남겨 합 1). --ymin/--ymax: 그 높이 범위 점만(가장자리 .3은 부드럽게 섞음)
 - --write 없으면 얼마나 달라지는지만 말함
"""
import json,sys,os,numpy as np
from scipy.spatial import cKDTree
a=sys.argv[1:];f=a[0];parts=a[1].split(',');opt=lambda k,d=None:(a[a.index(k)+1] if k in a else d)
d=json.load(open(f));K=int(opt('--k',4));y0=opt('--ymin');y1=opt('--ymax');src=opt('--src','skin')
def dense(m,nb):
    P=np.array(m['pos'],float).reshape(-1,3);si=np.array(m['skinIndex']).reshape(-1,4);sw=np.array(m['skinWeight'],float).reshape(-1,4)
    D=np.zeros((len(P),nb))
    for k in range(4):np.add.at(D,(np.arange(len(P)),si[:,k]),sw[:,k])
    return P,D
S=[m for m in d['meshes'] if m['name']==src]
if not S:
    b=json.load(open(os.path.join(os.path.dirname(os.path.dirname(f)),d.get('base') or opt('--base'))));S=[m for m in b['meshes'] if m['name']=='body']
nb=int(max(max(m['skinIndex']) for m in d['meshes']+S if 'skinIndex' in m))+1
SP,SW=dense(S[0],nb);T=cKDTree(SP)
for m in d['meshes']:
    if m['name'] not in parts:continue
    P,D=dense(m,nb);dist,j=T.query(P,k=K);w=1/(dist+1e-4)**2;w/=w.sum(1,keepdims=True);N=(SW[j]*w[...,None]).sum(1)
    mix=np.ones(len(P));lo=opt('--low')
    if lo is not None:mix*=np.clip((P[:,1]-(P[:,1].min()+float(lo)*(P[:,1].max()-P[:,1].min())))/.3,0,1)   # --low F: 조각 높이의 아래 F 몫(발·종아리)은 그대로
    if y0 is not None:mix*=np.clip((P[:,1]-float(y0))/.3,0,1)
    if y1 is not None:mix*=np.clip((float(y1)-P[:,1])/.3,0,1)
    N=D*(1-mix[:,None])+N*mix[:,None]
    o=np.argsort(-N,1)[:,:4];v=np.take_along_axis(N,o,1);v/=v.sum(1,keepdims=True)
    print(m['name'],'점 %d, 무게 차이 평균 %.3f 최대 %.3f'%(len(P),(abs(N-D).sum(1)/2).mean(),(abs(N-D).sum(1)/2).max()))
    m['skinIndex']=[int(x) for x in o.ravel()];m['skinWeight']=[round(float(x),4) for x in v.ravel()]
if '--write' in a:json.dump(d,open(f,'w'),separators=(',',':'),ensure_ascii=False);print('저장',f)
