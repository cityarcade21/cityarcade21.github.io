# 머리카락 가장자리 다듬기(2026-12-13 어려운 일 17, 촬영10-2가 넘김): 겹 끝(열린 가장자리)이 톱니처럼 각져 조각으로 보이는 것을 줄인다.
# 열린 가장자리 점을 가장자리 선을 따라 고르게 펴고(N번, 세기 K), 바로 안쪽 이웃 고리도 절반만큼 따라 움직인다. 면·무게·그림 자리는 그대로.
# python3 hair_edge.py <in.json> <out.json>   환경 변수 N(12) K(0.5)
import json,sys,os
import numpy as np
inp,out=sys.argv[1:3]; N=int(os.environ.get('N',12)); K=float(os.environ.get('K',0.5))
d=json.load(open(inp)); h=[m for m in d['meshes'] if m['name']=='hair'][0]
flat=not isinstance(h['pos'][0],list); P=np.array(h['pos'],float).reshape(-1,3); F=np.array(h['idx']).reshape(-1,3)
key=np.round(P*1e4).astype(np.int64); _,grp=np.unique(key,axis=0,return_inverse=True); grp=grp.ravel(); G=grp.max()+1
Pg=np.zeros((G,3)); Pg[grp]=P; Fg=grp[F]
E=np.sort(np.concatenate([Fg[:,[0,1]],Fg[:,[1,2]],Fg[:,[2,0]]]),1); u,c=np.unique(E,axis=0,return_counts=True)
B=u[c==1]; B2=np.concatenate([B,B[:,::-1]]); A=np.concatenate([u,u[:,::-1]]); isb=np.zeros(G,bool); isb[B.ravel()]=True
X=Pg.copy(); deg=np.bincount(B2[:,0],minlength=G).astype(float)
for it in range(N):
  acc=np.zeros_like(X); np.add.at(acc,B2[:,0],X[B2[:,1]]); X[isb]+=K*(acc[isb]/deg[isb][:,None]-X[isb])
disp=X-Pg; src=isb[A[:,1]]&~isb[A[:,0]]; acc=np.zeros((G,3)); cnt=np.zeros(G); np.add.at(acc,A[src,0],disp[A[src,1]]); np.add.at(cnt,A[src,0],1)
in1=cnt>0; disp[in1]=acc[in1]/cnt[in1][:,None]*0.5
P2=P+disp[grp]; h['pos']=np.round(P2,5).ravel().tolist() if flat else np.round(P2,5).tolist(); h.pop('n',None)
print('edge verts',int(isb.sum()),'max move %.3f'%np.linalg.norm(disp,axis=1).max())
json.dump(d,open(out,'w'))
