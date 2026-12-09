# 와이드 바지 엉덩이 뒤 각진 상자 모양 펴기(2026-12-08 K 의상 18)
# 엉덩이 뒤 윤곽이 y 0.3~1.9에서 평평한 판(z -1.17)이고 위아래가 꺾여 옆에서 상자처럼 보였다.
# 뒤쪽 점의 z만 이웃 평균으로 다듬고(Taubin, 줄어듦 없이) 몸 뒤 면 - GAP 보다 안으로 못 들어가게 막는다.
# 사용: IT=40 GAP=0.12 python3 pants_back_round.py base.json 입력.json 출력.json
import json,sys,os,numpy as np
base,src,out=sys.argv[1:4]
IT=int(os.environ.get('IT','40'));GAP=float(os.environ.get('GAP','0.12'))
Y0,Y1=float(os.environ.get('Y0','-0.4')),float(os.environ.get('Y1','2.1'))
LA,MU=float(os.environ.get('LA','0.5')),float(os.environ.get('MU','-0.53'))
B=np.array(json.load(open(base))['meshes'][0]['pos']).reshape(-1,3)
d=json.load(open(src));m=d['meshes'][0];P=np.array(m['pos'],float).reshape(-1,3);I=np.array(m['idx']).reshape(-1,3)
key={};g=np.array([key.setdefault(tuple(np.round(p,4)),len(key)) for p in P]);G=len(key)
W=np.zeros((G,3));W[g]=P
E=np.concatenate([I[:,[0,1]],I[:,[1,2]],I[:,[2,0]]]);E=g[E];E=E[E[:,0]!=E[:,1]];E=np.unique(np.sort(E,1),axis=0)
deg=np.bincount(E.ravel(),minlength=G).astype(float)
# 몸 뒤 면: 점 둘레(xy 반경 R) 몸 점 중 가장 뒤 z
R=float(os.environ.get('R','0.2'));Bb=B[B[:,2]<0.3]
reg=(W[:,1]>Y0-0.4)&(W[:,1]<Y1+0.4)&(abs(W[:,0])<2.2)
zb=np.full(G,np.nan)
for i in np.where(reg)[0]:
  s=np.sum((Bb[:,:2]-W[i,:2])**2,1)<R*R
  if s.any(): zb[i]=Bb[s,2].min()
zc=np.interp(W[:,1],*zip(*[(y,B[(abs(B[:,1]-y)<0.1)&(abs(B[:,0])<2),2].mean()) for y in np.arange(-1,3,0.1)]))
wy=np.clip(np.minimum((W[:,1]-(Y0-0.4))/0.4,(Y1+0.4-W[:,1])/0.4),0,1)
wz=np.clip((zc-W[:,2]-0.25)/0.3,0,1)          # 뒤쪽 면만(옆·앞은 그대로)
w=wy*wz*reg;z=W[:,2].copy();lim=np.where(np.isnan(zb),np.inf,zb-GAP)
def step(z,a):
  s=np.zeros(G);np.add.at(s,E[:,0],z[E[:,1]]);np.add.at(s,E[:,1],z[E[:,0]])
  L=s/np.maximum(deg,1)-z;return z+a*w*L
for _ in range(IT):
  z=step(z,LA);z=step(z,MU);z=np.minimum(z,np.maximum(lim,W[:,2]) )  # 원래보다 안쪽 한계는 몸-GAP(원래가 더 안이면 원래)
dz=z-W[:,2];print('움직인 점',(abs(dz)>1e-4).sum(),'안으로 최대',dz.max().round(3),'밖으로 최대',(-dz).max().round(3))
for y in np.arange(0.1,2.25,0.2):
  s=(abs(W[:,1]-y)<0.1)&(abs(W[:,0])<1.6)
  print(f'y{y:.1f} 전 {W[s,2].min():.2f} 후 {z[s].min():.2f}')
Q=P.copy();Q[:,2]=z[g]
mv=np.abs(Q[:,2]-P[:,2])>1e-6
fn=np.cross(Q[I[:,1]]-Q[I[:,0]],Q[I[:,2]]-Q[I[:,0]]);N=np.zeros((G,3))
for c in range(3): np.add.at(N,g[I[:,c]],fn)
N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-12
n=np.array(m['n'],float).reshape(-1,3);ch=np.zeros(G,bool);ch[g[mv]]=True;upd=ch[g]
on=n[upd];nn=N[g[upd]];nn=np.where((np.sum(on*nn,1)<0)[:,None],-nn,nn);n[upd]=nn
m['pos']=[round(v,5) for v in Q.ravel()];m['n']=[round(v,4) for v in n.ravel()]
json.dump(d,open(out,'w'),separators=(',',':'))
