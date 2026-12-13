# 가슴 바깥 위·겨드랑이 앞 혹 펴기(2026-12-13 감독14, 사용자 "세리나 가슴과 겨드랑이 사이 튀어나온 것"). 원래 몸(ember)부터 (±1.40, 4.92, 0.76)에 뾰족한 점이 있음
# python3 axilla_smooth.py <in.json> <out.json>   값: CX(1.38) CY(4.95) CZ(0.72) R(0.45) N(25) LAM(0.5)
# 둘레 R 안(가장자리로 갈수록 약하게)의 몸통 점만 라플라스로 편다(팔 점은 그대로). 점 번호·뼈 무게 그대로, 노멀 다시 계산
import json,os,sys,numpy as np
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','outfits'))
from garment import Body
E=lambda k,d: float(os.environ.get(k,d))
M=json.load(open(sys.argv[1])); B=Body(M); b=B.mesh; P=B.P.copy(); F=B.F
trunk=~B.isarm&~B.ishead
c=np.array([E('CX',1.38),E('CY',4.95),E('CZ',0.72)]); Q=np.stack([np.abs(P[:,0]),P[:,1],P[:,2]],1)
R=E('R',0.45); d=np.linalg.norm(Q-c,axis=1); w=np.clip(1-d/R,0,1); w=w*w*(3-2*w); w[~trunk]=0
g=np.unique(np.round(P,4),axis=0,return_inverse=True)[1].ravel(); G=g.max()+1
X=np.zeros((G,3)); cnt=np.zeros(G); np.add.at(X,g,P); np.add.at(cnt,g,1); X/=cnt[:,None]
Wg=np.ones(G); np.minimum.at(Wg,g,w)   # 이음매 한쪽이라도 팔이면 고정
e=np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]); e=g[e]; e=np.unique(np.sort(e,1),axis=0); e=e[e[:,0]!=e[:,1]]
deg=np.zeros(G); np.add.at(deg,e[:,0],1); np.add.at(deg,e[:,1],1)
for it in range(int(E('N',25))):
    s=np.zeros_like(X); np.add.at(s,e[:,0],X[e[:,1]]); np.add.at(s,e[:,1],X[e[:,0]]); X=X+E('LAM',0.5)*Wg[:,None]*(s/np.maximum(deg,1)[:,None]-X)
P2=X[g]; mv=np.linalg.norm(P2-P,axis=1)
b['pos']=[[round(x,5) for x in p] for p in P2.tolist()] if isinstance(b['pos'][0],list) else [round(x,5) for x in P2.ravel().tolist()]
if 'n' in b:
    fn=np.cross(P2[F[:,1]]-P2[F[:,0]],P2[F[:,2]]-P2[F[:,0]]); N=np.zeros_like(P2)
    for k in range(3): np.add.at(N,F[:,k],fn)
    acc=np.zeros((G,3)); np.add.at(acc,g,N); N=acc[g]; N/=np.linalg.norm(N,axis=1)[:,None]+1e-12
    b['n']=[round(x,4) for x in N.ravel().tolist()] if not isinstance(b['n'][0],list) else [[round(x,4) for x in n] for n in N.tolist()]
json.dump(M,open(sys.argv[2],'w')); print('moved',int((mv>1e-4).sum()),'max',round(float(mv.max()),3))
