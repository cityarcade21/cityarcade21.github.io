# 와이드 바지 → 곧은 슬랙스: 다리마다 높이별 중심으로 앞뒤·좌우 폭을 f배로(허벅지 위는 그대로)  python3 slim.py in out f
import json,sys,numpy as np
d=json.load(open(sys.argv[1]));m=d['meshes'][0];f=float(sys.argv[3])
P=np.array(m['pos'],float);N=np.array(m['n'],float).reshape(-1,3)
bn=[b['name'] for b in json.load(open('/home/user/cityarcade21.github.io/room1009/outfits/base.json'))['bones']]
SI=np.array(m['skinIndex']).reshape(-1,4);SWt=np.array(m['skinWeight']).reshape(-1,4)
L=np.array([[w if bn[i].endswith('_l') else 0 for i,w in zip(a,b)] for a,b in zip(SI,SWt)]).sum(1)
R=np.array([[w if bn[i].endswith('_r') else 0 for i,w in zip(a,b)] for a,b in zip(SI,SWt)]).sum(1)
side=np.where(np.abs(P[:,0])>0.02,np.sign(P[:,0]),np.where(L>R,1,-1));side[side==0]=1
# 다리 통이 서로 떨어진 두 조각이면(knitwide: 허리까지 따로인 통 둘이 가운데서 겹쳐 있음) 조각으로 왼·오른을 나눈다(2026-12-10 어려운 일 13).
# x 부호로 나누면 가운데 선을 넘어간 안쪽 벽이 반대쪽 다리로 끌려가 두 다리 사이에 늘어진 천이 생기고, 그걸 지우면 안쪽 벽에 구멍이 남아 앉을 때 주름·띠로 보였다.
g=np.unique(np.round(P,4),axis=0,return_inverse=True)[1].ravel();par=list(range(g.max()+1))
def fd(a):
  while par[a]!=a: par[a]=par[par[a]];a=par[a]
  return a
for t in g[np.array(m['idx']).reshape(-1,3)]: par[fd(t[0])]=fd(t[1]);par[fd(t[1])]=fd(t[2])
r=np.array([fd(i) for i in g]);u=np.unique(r);TUBE=len(u)==2 and P[r==u[0],0].mean()*P[r==u[1],0].mean()<0
if TUBE: side=np.where(r==u[0],np.sign(P[r==u[0],0].mean()),np.sign(P[r==u[1],0].mean()))
print('left x>0?',(P[side==1,0]).mean(),'통 둘' if TUBE else 'x 부호')
k=np.interp(P[:,1],[-6.5,-0.3,1.0,1.6],[f,f,1.0,1.0])
for sd in (-1,1):
  q=np.where(side==sd)[0];ys=P[q,1];yb=np.arange(-7,2.6,0.25);cx=[];cz=[];yy=[]
  for y0 in yb:
    t=q[np.abs(ys-y0)<0.3]
    if len(t)>20: yy.append(y0);cx.append((P[t,0].min()+P[t,0].max())/2);cz.append((P[t,2].min()+P[t,2].max())/2)
  X=np.interp(P[q,1],yy,cx);Z=np.interp(P[q,1],yy,cz)
  P[q,0]=X+(P[q,0]-X)*k[q];P[q,2]=Z+(P[q,2]-Z)*k[q]
if TUBE:
  # 좁힌 통의 안쪽 벽이 몸 허벅지 안쪽보다 바깥이면(가랑이~허벅지 중간) 다리 사이로 뒤가 비쳐 보인다 → 안쪽 절반만 몸 안쪽 선-MG까지 넓힘
  BP=np.array(json.load(open('/home/user/cityarcade21.github.io/room1009/outfits/base.json'))['meshes'][0]['pos'],float).reshape(-1,3)
  MG=float(__import__('os').environ.get('MG',0.1));yb=np.arange(-3.4,0.61,0.1)
  bi=np.array([np.abs(BP[(np.abs(BP[:,1]-y)<0.12)&(np.abs(BP[:,0])<1.2),0]).min() for y in yb])
  bi=np.array([bi[max(0,i-2):i+3].min() for i in range(len(bi))]);bi=np.convolve(np.pad(bi,2,mode='edge'),np.ones(5)/5,'valid')
  bi=bi-0.2*np.clip((yb+2.4)/1.0,0,1)   # 허벅지 위쪽은 두 통이 가운데서 살짝 겹치게(선 자세에서 가랑이 밑 마름모 틈 없앰)
  for sd in (-1,1):
    q=np.where(side==sd)[0];u=sd*P[q,0];y=P[q,1]
    um=np.array([u[np.abs(y-t)<0.15].min() for t in yb]);uc=np.array([(u[np.abs(y-t)<0.15].min()+u[np.abs(y-t)<0.15].max())/2 for t in yb])
    g=np.where(bi-MG<um,(uc-(bi-MG))/(uc-um),1.0);G=np.interp(y,yb,g,left=1,right=1);C=np.interp(y,yb,uc)
    P[q,0]=sd*np.where(u<C,C-(C-u)*G,u)
  print('안쪽 벽 넓힘 최대',round(float(g.max()),2))
m['pos']=np.round(P,5).tolist();json.dump(d,open(sys.argv[2],'w'),separators=(',',':'))
# 두 다리를 잇던 가랑이 천(와이드라 낮게 내려와 있음) 중 가랑이 아래 것은 지움
F=np.array(m['idx']).reshape(-1,3);sd=side[F];c=P[F].mean(1)
YC=float(sys.argv[4]) if len(sys.argv)>4 else 0.3
keep=~((sd.min(1)<0)&(sd.max(1)>0)&(c[:,1]<YC))
if TUBE: keep[:]=True;m['idx']=F[keep].ravel().tolist()
json.dump(d,open(sys.argv[2],'w'),separators=(',',':'));print('removed crotch',(~keep).sum())
