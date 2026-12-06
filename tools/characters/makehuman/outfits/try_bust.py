# 가슴 키우고 가운데로 모아 맞닿게(시안용 몸 base 만들기)
# python3 bust.py base.json 출력.json   SZ: 앞으로 크기, SXY: 옆·위아래 크기, K: 안쪽으로 옮길 거리
import json,os,sys,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from garment import Body
from scipy.interpolate import RBFInterpolator
E=lambda k,d: float(os.environ.get(k,d))
M=json.load(open(sys.argv[1])); B=Body(M); P=B.P.copy()
ap=P[(np.abs(P[:,0])<1.6)&(P[:,1]>3.3)&(P[:,1]<5.0)&~B.isarm]; ap=ap[np.argmax(ap[:,2])]; BX,BY=abs(ap[0]),ap[1]
SZ,SXY,K,UP=E('SZ',1.3),E('SXY',1.12),E('K',0.3),E('UP',0.08)
u=np.abs(P[:,0]); sg=np.where(P[:,0]>=0,1.,-1.)
fr=~B.isarm&~B.ishead&(P[:,2]>0.0)
MX,MYU,MYD=E('MX',0.8),E('MYU',0.9),E('MYD',0.75)
ell=((u-BX)/MX)**2+((P[:,1]-BY)/np.where(P[:,1]>BY,MYU,MYD))**2
kn=fr&(ell>1.2)&(u<2.0)&(P[:,1]>2.8)&(P[:,1]<6.0)
kx=np.stack([u[kn],P[kn,1]],1); _,ki=np.unique(np.round(kx,3),axis=0,return_index=True)
base=RBFInterpolator(kx[ki],P[kn,2][ki],kernel='thin_plate_spline',smoothing=0.002)
z0=base(np.stack([u,P[:,1]],1)); h=np.where(fr,np.maximum(P[:,2]-z0,0),0)
w=np.clip(1.4-ell,0,1)/1.4*0+np.clip((1.6-ell)/0.8,0,1); w=w*w*(3-2*w)*(~B.isarm&~B.ishead)*np.clip(P[:,2]/E('ZF',0.6),0,1)   # 가슴 안쪽 1, 바깥 링에서 0으로
wm=np.clip(h/E('HM',0.25),0,1); wm=wm*wm*(3-2*wm); w=w*np.maximum(wm,np.clip(1-ell,0,1))   # 살이 솟은 곳(봉우리)만
# 크기: 꼭지 중심으로 (u,y) 넓히고 높이 키움
nu=u+(u-BX)*(SXY-1)*w; ny=P[:,1]+(P[:,1]-BY)*(SXY-1)*w
nz=P[:,2]+h*(SZ-1)*w
# 모으기: 안쪽·위로
nu=nu-K*w; ny=ny+UP*w
# 가운데 선 넘으면 가운데에 붙임(맞닿는 골)
clampd=nu<E('GAP',0.012); nu=np.where(w>0,np.maximum(nu,E('GAP',0.012)),nu)
P2=P.copy(); P2[:,0]=sg*nu; P2[:,1]=ny; P2[:,2]=nz
print('BX',round(BX,2),'moved',int((w>0.01).sum()),'touch',int((clampd&(w>0)).sum()))
b=B.mesh; b['pos']=np.round(P2,5).tolist(); F=B.F
fn=np.cross(P2[F[:,1]]-P2[F[:,0]],P2[F[:,2]]-P2[F[:,0]]); N=np.zeros_like(P2)
for i in range(3): np.add.at(N,F[:,i],fn)
g=np.unique(np.round(P,4),axis=0,return_inverse=True)[1].ravel(); a=np.zeros((g.max()+1,3)); np.add.at(a,g,N); N=a[g]; N/=np.linalg.norm(N,axis=1)[:,None]+1e-12
N0=np.array(b['n'],float).reshape(-1,3); s=np.clip(w/0.05,0,1)[:,None]; Nn=N0*(1-s)+N*s; Nn/=np.linalg.norm(Nn,axis=1)[:,None]
b['n']=np.round(Nn,3).ravel().tolist()
json.dump(M,open(sys.argv[2],'w'),separators=(',',':'))
