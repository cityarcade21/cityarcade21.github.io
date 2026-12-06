# 가슴 모으기 시안: 몸(body) 가슴 점을 가운데 쪽(·살짝 위)으로 옮긴 base를 만든다
# python3 gather.py base.json 출력.json  (K: 안쪽으로 옮길 거리, UP: 위로, RAD: 영향 반지름)
import json,os,sys,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from garment import Body
E=lambda k,d: float(os.environ.get(k,d))
M=json.load(open(sys.argv[1])); B=Body(M); P=B.P
ap=P[(np.abs(P[:,0])<1.6)&(P[:,1]>3.3)&(P[:,1]<5.0)&~B.isarm]; ap=ap[np.argmax(ap[:,2])]; BX,BY=abs(ap[0]),ap[1]
K,UP,RAD=E('K',0.2),E('UP',0.05),E('RAD',1.0)
u=np.abs(P[:,0]); sg=np.sign(P[:,0])
d=np.hypot(u-BX,(P[:,1]-BY)/1.1); w=np.clip(1-d/RAD,0,1); w=w*w*(3-2*w)
w=w*(P[:,2]>0.2)*~B.isarm*np.clip(u/0.4,0,1)          # 앞쪽만, 가운데 선은 고정
P2=P.copy(); P2[:,0]-=sg*K*w; P2[:,1]+=UP*w
print('BX',round(BX,2),'BY',round(BY,2),'moved',int((w>0.01).sum()))
b=B.mesh; b['pos']=np.round(P2,5).tolist()
if 'n' in b:
    F=B.F; fn=np.cross(P2[F[:,1]]-P2[F[:,0]],P2[F[:,2]]-P2[F[:,0]]); N=np.zeros_like(P2)
    for i in range(3): np.add.at(N,F[:,i],fn)
    g=np.unique(np.round(P,4),axis=0,return_inverse=True)[1].ravel(); a=np.zeros((g.max()+1,3)); np.add.at(a,g,N); N=a[g]; N/=np.linalg.norm(N,axis=1)[:,None]+1e-12
    N0=np.array(b['n'],float).reshape(-1,3); s=np.clip(w/0.05,0,1)[:,None]; Nn=N0*(1-s)+N*s; Nn/=np.linalg.norm(Nn,axis=1)[:,None]
    b['n']=np.round(Nn,3).ravel().tolist()
json.dump(M,open(sys.argv[2],'w'),separators=(',',':'))
