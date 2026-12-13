# 원뿔처럼 뾰족한 가슴을 둥글게(2026-12-13 촬영8, 세리나: 옆에서 위 비탈이 곧은 직선이라 원뿔처럼 보임)
# python3 bust_round.py <모델.json> <출력.json>   값: K 둥글게(0 그대로, 1 가장 둥글게) T 꼭대기 높이 배(1 그대로) H 솟은 높이(가슴 밑판에서 꼭지까지, 0.8) R 가슴 둘레 반지름(1.25)
# 앞으로 솟은 높이 h(밑판 z0 = 꼭지 z - H 기준)를 u=h/H 로 두고 h' = T*H*(u + K*u*(1-u)): 밑은 그대로, 중간은 차오르고, 꼭대기 비탈은 완만해짐. 좌우 간격(모은 상태)은 그대로
import json,os,sys,numpy as np
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','outfits'))
from garment import Body
E=lambda k,d: float(os.environ.get(k,d))
M=json.load(open(sys.argv[1])); B=Body(M); b=B.mesh; P=B.P.copy()
trunk=~B.isarm&~B.ishead
ap=P[(np.abs(P[:,0])<1.6)&(P[:,1]>3.3)&(P[:,1]<5.0)&trunk]; ap=ap[np.argmax(ap[:,2])]
H=E('H',0.8); K=E('K',0.5); T=E('T',1.0); R=E('R',1.25); z0=ap[2]-H
c=np.array([abs(ap[0]),ap[1]]); d=np.hypot(np.abs(P[:,0])-c[0],P[:,1]-c[1])
w=np.clip((R-d)/(R*0.3),0,1); w=w*w*(3-2*w); w[~trunk]=0
h=P[:,2]-z0; sel=(w>0)&(h>0)
u=np.clip(h/H,0,1.2); hn=T*H*(u+K*u*(1-np.minimum(u,1)))
P2=P.copy(); P2[sel,2]=z0+h[sel]+w[sel]*(hn[sel]-h[sel])
b['pos']=[[round(x,5) for x in p] for p in P2.tolist()]
if 'n' in b: b.pop('n')
json.dump(M,open(sys.argv[2],'w')); print('moved',int(sel.sum()),'max',round(float(np.abs(P2-P).max()),3))
