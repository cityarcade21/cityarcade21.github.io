# 귀밑 턱 모서리를 매끈하게: python3 -I jawsmooth.py <입력 m.json> <출력.json> [세기 0.5] [횟수 12] [반지름 배율 1.0]
# earlow.py를 먼저 돌린 모델에 쓴다. 귓불 바로 아래 점(양쪽)을 중심으로 반지름 안의 몸 꼭짓점만 이웃 평균 쪽으로 당긴다(가장자리로 갈수록 약하게). 귀 위쪽과 얼굴 앞쪽은 건드리지 않는다.
import sys,json,numpy as np
M=json.load(open(sys.argv[1])); dst=sys.argv[2]; lam=float(sys.argv[3]) if len(sys.argv)>3 else .5; it=int(sys.argv[4]) if len(sys.argv)>4 else 12; rk=float(sys.argv[5]) if len(sys.argv)>5 else 1.0
ms={m['name']:m for m in M['meshes']}; b=ms['body']; hi=[x['name'] for x in M['bones']].index('head')
P=np.array(b['pos']).reshape(-1,3); si=np.array(b['skinIndex']).reshape(-1,4); sw=np.array(b['skinWeight']).reshape(-1,4); hw=(sw*(si==hi)).sum(1)
ey=np.array(ms['eyes']['pos']).reshape(-1,3); H=P[hw>0.9]; hh=H[:,1].max()-H[:,1].min(); R=0.2*hh*rk
# 같은 자리 꼭짓점(UV 이음매)은 하나로 묶어 이웃을 구한다
key={}; grp=np.zeros(len(P),int)
for i,p in enumerate(np.round(P,5)): grp[i]=key.setdefault(tuple(p),len(key))
I=np.array(b['idx']).reshape(-1,3); G=grp[I]; n=len(key); Pg=np.zeros((n,3)); Pg[grp]=P
ed=np.concatenate([G[:,[0,1]],G[:,[1,2]],G[:,[2,0]],G[:,[1,0]],G[:,[2,1]],G[:,[0,2]]])
ed=np.unique(ed,axis=0); cnt=np.bincount(ed[:,0],minlength=n).astype(float)
w=np.zeros(n)
for c in M['_earlow']:   # earlow.py가 적어 둔 귓불 자리
    c=np.array(c)-[0,0.03*hh,0]; r=np.linalg.norm(Pg-c,axis=1)/R; x=np.clip(1-r,0,1); w=np.maximum(w,x*x*(3-2*x))
for _ in range(it):
    S=np.zeros((n,3)); np.add.at(S,ed[:,0],Pg[ed[:,1]]); avg=S/np.maximum(cnt,1)[:,None]; Pg=Pg+(avg-Pg)*(lam*w)[:,None]
sh=np.array(b['pos']).shape; b['pos']=Pg[grp].reshape(sh).tolist(); json.dump(M,open(dst,'w')); print('smoothed',int((w>0.05).sum()))
