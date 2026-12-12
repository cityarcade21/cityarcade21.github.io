# 가슴 둘레 각진 주름 펴기(2026-12-12 촬영5, 세리나 가슴 밑선이 각져 보여서). 부피는 거의 그대로(Taubin 다듬기)
# python3 bust_smooth.py <bust_subdiv로 나눈 모델.json> <출력.json>   값: N 반복(20) R 가슴 중심 둘레 반지름(1.15) LAM(0.5) MU(-0.53)
# 가슴 밑면 중심 c(좌우 두 곳)에서 R 안은 다 다듬고, R~R*1.35 사이는 점점 덜 다듬는다. 점 번호·뼈 무게는 그대로, 노멀만 새로 계산
import json,os,sys,numpy as np
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','outfits'))
from garment import Body
E=lambda k,d: float(os.environ.get(k,d))
M=json.load(open(sys.argv[1])); B=Body(M); b=B.mesh; P=B.P.copy(); F=B.F
trunk=~B.isarm&~B.ishead
ap=P[(np.abs(P[:,0])<1.6)&(P[:,1]>3.3)&(P[:,1]<5.0)&trunk]; ap=ap[np.argmax(ap[:,2])]
c=np.array([abs(ap[0]),ap[1],ap[2]-0.45]); Q=np.stack([np.abs(P[:,0]),P[:,1],P[:,2]],1)
R=E('R',1.15); d=np.linalg.norm(Q-c,axis=1)
w=np.clip((R*1.35-d)/(R*0.35),0,1); w=w*w*(3-2*w); w[~trunk]=0; w[P[:,2]<0.3]=0
# 같은 자리 점(이음매)을 하나로 묶어 다듬기
g=np.unique(np.round(P,4),axis=0,return_inverse=True)[1].ravel(); G=g.max()+1
X=np.zeros((G,3)); cnt=np.zeros(G); np.add.at(X,g,P); np.add.at(cnt,g,1); X/=cnt[:,None]
Wg=np.zeros(G); np.maximum.at(Wg,g,w)
e=np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]); e=g[e]; e=np.unique(np.sort(e,1),axis=0); e=e[e[:,0]!=e[:,1]]
deg=np.zeros(G); np.add.at(deg,e[:,0],1); np.add.at(deg,e[:,1],1)
def lap(X):
    s=np.zeros_like(X); np.add.at(s,e[:,0],X[e[:,1]]); np.add.at(s,e[:,1],X[e[:,0]]); return s/np.maximum(deg,1)[:,None]-X
for it in range(int(E('N',20))):
    X=X+E('LAM',0.5)*Wg[:,None]*lap(X); X=X+E('MU',-0.53)*Wg[:,None]*lap(X)
P2=X[g]; mv=np.linalg.norm(P2-P,axis=1)
fn=np.cross(P2[F[:,1]]-P2[F[:,0]],P2[F[:,2]]-P2[F[:,0]]); N=np.zeros_like(P2)
for k in range(3): np.add.at(N,F[:,k],fn)
acc=np.zeros((G,3)); np.add.at(acc,g,N); N=acc[g]; N/=np.linalg.norm(N,axis=1)[:,None]+1e-12
b['pos']=[[round(x,5) for x in p] for p in P2.tolist()]
sel=w>0
if 'n' in b:   # 노멀이 저장된 모델만(없으면 그리는 쪽이 계산)
    on=np.array(b['n'],float).reshape(-1,3); on[sel]=N[sel]; b['n']=[round(x,3) for x in on.ravel().tolist()]
json.dump(M,open(sys.argv[2],'w'),separators=(',',':'))
print('smoothed verts',int(sel.sum()),'max move',round(float(mv.max()),3),'mean move',round(float(mv[sel].mean()),4))
