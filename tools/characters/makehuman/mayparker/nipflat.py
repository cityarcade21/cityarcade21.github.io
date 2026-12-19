# 옷 입은 모델에서만 꼭지 끝 평평하게(2026-12-17 어려운 일 25, 메이파커 셔츠 겉으로 꼭지가 비침): python3 -I mayparker/nipflat.py <모델.json> <출력.json>
# 브라를 입은 것처럼 꼭지 둘레(NR, 0.1m 단위) 살을 둘레 매끈한 면으로 당김. 맨몸 모델(nude.sh)에는 쓰지 않음. 꼭지는 피부 그림 자리(UV)로 찾음(nipshift.py와 같음)
import json,sys,os,numpy as np
NR=float(os.environ.get('NR',.6));IT=int(os.environ.get('IT',40))
M=json.load(open(sys.argv[1]));m=[m for m in M['meshes'] if m['name']=='body'][0];P=np.array(m['pos'],float).reshape(-1,3);UV=np.array(m['uv']).reshape(-1,2);F=np.array(m['idx']).reshape(-1,3)
sm=lambda t:np.clip(t,0,1)**2*(3-2*np.clip(t,0,1))
_,g=np.unique(np.round(P,5),axis=0,return_inverse=True);g=g.ravel();ng=g.max()+1
E_=np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]);E_=np.unique(np.sort(g[E_],1),axis=0);E_=E_[E_[:,0]!=E_[:,1]];deg=np.bincount(E_.ravel(),minlength=ng).astype(float)
G=np.zeros((ng,3));np.add.at(G,g,P);G/=np.bincount(g,minlength=ng)[:,None]
w=np.zeros(ng)
for uv in ((0.4341,0.6979),(0.3269,0.6979)):
  n=g[int(np.argmin(np.linalg.norm(UV-uv,axis=1)))];d=np.linalg.norm(G-G[n],axis=1);w=np.maximum(w,sm(1-d/NR))
S=G.copy()
for _ in range(IT):
  A=np.zeros_like(S);np.add.at(A,E_[:,0],S[E_[:,1]]);np.add.at(A,E_[:,1],S[E_[:,0]]);S=np.where((w>0)[:,None],0.5*S+0.5*A/np.maximum(deg,1)[:,None],S)
G2=G+w[:,None]*(S-G);P=G2[g]
m['pos']=P.round(5).tolist();json.dump(M,open(sys.argv[2],'w'));print('꼭지 펴기',int((w>.01).sum()),'점')
