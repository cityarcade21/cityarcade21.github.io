# 잠옷 윗옷 등 뒤 불룩함 줄이기(2026-12-08 K 의상 17): 허리 뒤로 9cm쯤 튀어나온 등판을
# 어깨뼈 → 엉덩이로 곧게 떨어지는 선(몸 뒤 윤곽의 볼록 껍질 + GAP)까지 당긴다.
# 사용: GAP=0.15 python3 pajama_back.py base.json pajama.json 출력.json
import json,sys,os,numpy as np
base,src,out=sys.argv[1:4];GAP=float(os.environ.get('GAP','0.15'))
B=np.array(json.load(open(base))['meshes'][0]['pos']).reshape(-1,3)
d=json.load(open(src));m=d['meshes'][0];P=np.array(m['pos'],float).reshape(-1,3)
Y0,Y1=float(os.environ.get('Y0','1.9')),float(os.environ.get('Y1','4.5'))
ys=np.arange(Y0-0.5,Y1+0.51,0.1)
def back(A,y,w=1.3):
  s=(abs(A[:,1]-y)<0.13)&(abs(A[:,0])<w)&(A[:,2]<0.6);return np.percentile(A[s,2],3) if s.sum()>3 else np.nan
bb=np.array([back(B,y) for y in ys]);pb=np.array([back(P,y) for y in ys])
# 몸 뒤 윤곽(z 최소)의 볼록 껍질: 천은 튀어나온 곳(어깨뼈·엉덩이) 사이를 곧게 건너간다
pts=[(y,z) for y,z in zip(ys,bb) if not np.isnan(z)]
hull=[]
for p in pts:
  while len(hull)>=2:
    (y1,z1),(y2,z2)=hull[-2],hull[-1]
    if (y2-y1)*(p[1]-z1)-(z2-z1)*(p[0]-y1)>=0: hull.pop()   # 뒤(z 작은 쪽)로 볼록하게
    else: break
  hull.append(p)
hy,hz=zip(*hull);tb=np.interp(ys,hy,hz)-GAP
sl=lambda y:(abs(B[:,1]-y)<0.13)&(abs(B[:,0])<2.0)
zc=np.array([B[sl(y),2].mean() if sl(y).any() else 0.9 for y in ys])
pb=np.where(np.isnan(pb),tb,pb);f=np.where(pb<tb,(tb-zc)/(pb-zc),1.0);f=np.clip(f,0.3,1.0)
w=np.clip(np.minimum((ys-(Y0-0.4))/0.4,(Y1+0.4-ys)/0.4),0,1);f=1-(1-f)*w
f=np.convolve(np.pad(f,3,mode='edge'),np.ones(7)/7,'valid')
for y,a,b2,c in zip(ys,bb,pb,f):
  if c<0.995: print(f'y{y:.1f} 몸 {a:.2f} 옷 {b2:.2f} → 배율 {c:.2f}')
fy=np.interp(P[:,1],ys,f);zcv=np.interp(P[:,1],ys,zc)
wx=np.clip((3.0-abs(P[:,0]))/0.8,0,1);fy=1-(1-fy)*wx   # 소매(옆)는 그대로
bk=P[:,2]<zcv;P[bk,2]=zcv[bk]+(P[bk,2]-zcv[bk])*fy[bk]
I=np.array(m['idx']).reshape(-1,3)
# 등판 가로 줄(물결) 펴기: 등 쪽 몸통만 Taubin 다듬기(줄어들지 않게 λ/μ 번갈아)
IT=int(os.environ.get('SMOOTH','0'))
if IT:
  # 같은 자리 점(솔기·UV 경계)은 하나로 묶어 함께 움직인다(안 묶으면 등 가운데가 갈라짐)
  _,G=np.unique(np.round(P,4),axis=0,return_inverse=True);G=G.ravel();ng=G.max()+1
  Q=np.zeros((ng,3));np.add.at(Q,G,P);Q/=np.bincount(G,minlength=ng)[:,None]
  WV=np.zeros(ng);np.maximum.at(WV,G,0)
  I0=I;I=G[I0]
  e=np.vstack([I[:,[0,1]],I[:,[1,2]],I[:,[2,0]]]);e=e[e[:,0]!=e[:,1]];e=np.sort(e,1);e=np.unique(e,axis=0);e=np.vstack([e,e[:,::-1]])
  deg=np.bincount(e[:,0],minlength=ng)+1e-9
  def Aat(X):
    R=np.zeros_like(X);np.add.at(R,e[:,0],X[e[:,1]]);return R
  zcv=np.interp(P[:,1],ys,zc)
  wy=np.clip(np.minimum((P[:,1]-1.5)/0.4,(5.9-P[:,1])/0.4),0,1)
  wv=wy*np.clip((2.9-abs(P[:,0]))/0.6,0,1)*np.clip((zcv+0.1-P[:,2])/0.3,0,1)
  np.maximum.at(WV,G,wv)
  for k in range(IT):
    for lam in (0.5,-0.53):
      L=Aat(Q)/deg[:,None]-Q;Q=Q+lam*L*WV[:,None]
  P=Q[G];I=I0
# 법선 다시 계산
N=np.zeros_like(P)
fn=np.cross(P[I[:,1]]-P[I[:,0]],P[I[:,2]]-P[I[:,0]])
for k in range(3):np.add.at(N,I[:,k],fn)
On=np.array(m['n'],float).reshape(-1,3);N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-12
N[np.sum(N*On,1)<0]*=-1
m['pos']=[round(v,5) for v in P.ravel().tolist()];m['n']=[round(v,4) for v in N.ravel().tolist()]
json.dump(d,open(out,'w'),separators=(',',':'))
