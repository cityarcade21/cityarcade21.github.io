# 와이드 바지 → 곧은 슬랙스: 다리마다 높이별 중심으로 앞뒤·좌우 폭을 f배로(허벅지 위는 그대로)  python3 slim.py in out f
import json,sys,numpy as np
d=json.load(open(sys.argv[1]));m=d['meshes'][0];f=float(sys.argv[3])
P=np.array(m['pos'],float);N=np.array(m['n'],float).reshape(-1,3)
bn=[b['name'] for b in json.load(open('/home/user/cityarcade21.github.io/room1009/outfits/base.json'))['bones']]
SI=np.array(m['skinIndex']).reshape(-1,4);SWt=np.array(m['skinWeight']).reshape(-1,4)
L=np.array([[w if bn[i].endswith('_l') else 0 for i,w in zip(a,b)] for a,b in zip(SI,SWt)]).sum(1)
R=np.array([[w if bn[i].endswith('_r') else 0 for i,w in zip(a,b)] for a,b in zip(SI,SWt)]).sum(1)
side=np.where(np.abs(P[:,0])>0.02,np.sign(P[:,0]),np.where(L>R,1,-1));side[side==0]=1
print('left x>0?',(P[side==1,0]).mean())
k=np.interp(P[:,1],[-6.5,-0.3,1.0,1.6],[f,f,1.0,1.0])
for sd in (-1,1):
  q=np.where(side==sd)[0];ys=P[q,1];yb=np.arange(-7,2.6,0.25);cx=[];cz=[];yy=[]
  for y0 in yb:
    t=q[np.abs(ys-y0)<0.3]
    if len(t)>20: yy.append(y0);cx.append((P[t,0].min()+P[t,0].max())/2);cz.append((P[t,2].min()+P[t,2].max())/2)
  X=np.interp(P[q,1],yy,cx);Z=np.interp(P[q,1],yy,cz)
  P[q,0]=X+(P[q,0]-X)*k[q];P[q,2]=Z+(P[q,2]-Z)*k[q]
m['pos']=np.round(P,5).tolist();json.dump(d,open(sys.argv[2],'w'),separators=(',',':'))
# 두 다리를 잇던 가랑이 천(와이드라 낮게 내려와 있음) 중 가랑이 아래 것은 지움
F=np.array(m['idx']).reshape(-1,3);sd=side[F];c=P[F].mean(1)
YC=float(sys.argv[4]) if len(sys.argv)>4 else 0.3
keep=~((sd.min(1)<0)&(sd.max(1)>0)&(c[:,1]<YC));m['idx']=F[keep].ravel().tolist()
json.dump(d,open(sys.argv[2],'w'),separators=(',',':'));print('removed crotch',(~keep).sum())
