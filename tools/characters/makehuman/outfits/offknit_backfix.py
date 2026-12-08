# 오프숄더 니트 등 허리 들뜸 고침: 이미 포장된 offknit.json의 몸판 뒤쪽만 살 쪽으로 당긴다(목선·소매·hide 그대로)
# python3 backfix.py base.json offknit.json 출력.json   (GAP: 살과 남길 거리, Y0~Y1 고칠 높이)
import json,os,sys,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from garment import Body,hull_radius,ARMB
E=lambda k,d: float(os.environ.get(k,d))
GAP=E('GAP',0.2); Y0=E('Y0',2.3); Y1=E('Y1',4.3); RAMP=E('RAMP',0.35)
B=Body(json.load(open(sys.argv[1]))); d=json.load(open(sys.argv[2])); m=d['meshes'][0]
P=np.array(m['pos'],float); F=np.array(m['idx']).reshape(-1,3)
I=np.array(m['skinIndex']).reshape(-1,4); W=np.array(m['skinWeight']).reshape(-1,4)
armb=np.array([any(n.startswith(p) for p in ARMB) for n in B.bn]); armw=(W*armb[I]).sum(1)
ys=np.arange(Y0-0.1,Y1+0.15,0.05); TH=np.linspace(-np.pi,np.pi,73)
cz=np.array([np.median(B.section(y)[:,1]) for y in ys])
RB=np.array([hull_radius(B.section(y),np.array([0,c]),TH) for y,c in zip(ys,cz)])
y=P[:,1]; z0=np.interp(y,ys,cz); th=np.arctan2(P[:,0],P[:,2]-z0); r=np.hypot(P[:,0],P[:,2]-z0)
ti=(th+np.pi)/(2*np.pi)*72; a=np.clip(np.floor(ti).astype(int),0,71); f=ti-a
yi=np.clip((y-ys[0])/0.05,0,len(ys)-1.001); b=np.floor(yi).astype(int); g=yi-b
rb=(1-g)*((1-f)*RB[b,a]+f*RB[b,a+1])+g*((1-f)*RB[b+1,a]+f*RB[b+1,a+1])
wy=np.clip((y-Y0)/RAMP,0,1)*np.clip((Y1-y)/RAMP,0,1); wy=wy*wy*(3-2*wy)
phi=np.abs(th)                                     # 0=앞, π=등
wp=np.clip((phi-0.45*np.pi)/(0.3*np.pi),0,1); wp=wp*wp*(3-2*wp)
w=wy*wp*(armw<0.3)*(y>Y0-0.2)*(y<Y1+0.2)
dr=np.where(r>rb+GAP,(rb+GAP)-r,0)*w
# 이웃 평균으로 3번 부드럽게(골지 결이 울지 않게)
nb=[set() for _ in P]
for t in F:
    for i in range(3): nb[t[i]].update((t[(i+1)%3],t[(i+2)%3]))
nb=[np.array(list(s)) for s in nb]
G=np.unique(np.round(P,4),axis=0,return_inverse=True)[1].ravel()
def weld(v):
    a=np.zeros(G.max()+1); c=np.zeros(G.max()+1); np.add.at(a,G,v); np.add.at(c,G,1); return (a/c)[G]
# 같은 자리 점(이음선)끼리 이웃을 합침
ng={}
for i,n in enumerate(nb): ng.setdefault(G[i],set()).update(n.tolist())
nb=[np.array(sorted(ng[G[i]])) for i in range(len(P))]
dr=weld(dr)
for _ in range(int(E('SMOOTH',4))):
    dr=np.array([0.5*dr[i]+0.5*dr[n].mean() if len(n) and w[i]>0 else dr[i] for i,n in enumerate(nb)]); dr=weld(dr)
k=r>1e-6; dirv=np.zeros_like(P); dirv[k,0]=P[k,0]/r[k]; dirv[k,2]=(P[k,2]-z0[k])/r[k]
P2=P+dirv*dr[:,None]
print('moved',int((np.abs(dr)>1e-3).sum()),'max pull',round(float(-dr.min()),3))
# 법선 다시(움직인 점만 바꿈)
fn=np.cross(P2[F[:,1]]-P2[F[:,0]],P2[F[:,2]]-P2[F[:,0]]); N=np.zeros_like(P2)
for i in range(3): np.add.at(N,F[:,i],fn)
gi=np.unique(np.round(P2,4),axis=0,return_inverse=True)[1].ravel(); acc=np.zeros((gi.max()+1,3)); np.add.at(acc,gi,N); N=acc[gi]
N/=np.linalg.norm(N,axis=1)[:,None]+1e-12
N0=np.array(m['n'],float).reshape(-1,3); s=np.clip(np.abs(dr)/0.02,0,1)[:,None]
Nn=N0*(1-s)+N*s; Nn/=np.linalg.norm(Nn,axis=1)[:,None]+1e-12
m['pos']=np.round(P2,5).tolist(); m['n']=np.round(Nn,2).ravel().tolist()
json.dump(d,open(sys.argv[3],'w'),separators=(',',':')); print('size',os.path.getsize(sys.argv[3]))
