# 게임 모델 옷 조각을 그 인물 몸(body) 면에 붙임(2026-12-13 세리나 회색 비키니: 가는 끈이 살에 묻힘·목끈 가장자리 울퉁불퉁)
#  ① 옷 점마다 가장 가까운 몸 삼각형 위의 점을 찾아, 몸 겉에서 EPS보다 안쪽이면 몸 법선 쪽으로 EPS까지 밀어 냄(서 있는 자세에서 이미 묻힌 끈)
#  ② 뼈 무게를 그 삼각형 세 꼭짓점 무게를 섞은 값으로 바꿈(가까운 몸 '점' 평균이 아니라 닿는 '면' 자리 그대로 → 춤출 때 살과 똑같이 움직여 묻히지 않음)
#     몸에서 R0보다 멀면 덜 섞고 R1부터는 원래 무게(엉덩이 골 위에 뜬 천, 몸 면을 지운 옷 속)
#  구역을 주면 그 안에서만 함(가장자리 0.15 안쪽부터 다 적용). 몸 면을 지운 옷 속(팬티 앞판 등)은 가까운 면이 엉뚱한 허벅지 면이 되므로 끈 구역만 줄 것
# python3 game_cloth_hug.py <게임 모델.json> <조각> [EPS=0.03] [R0=0.08] [R1=0.2] [구역 'x0,x1,y0,y1,z0,z1;...' x는 |x|] [SMAX]   단위 0.1m. SMAX를 주면 몸 겉에서 SMAX보다 뜬 점도 SMAX까지 눌러 붙임(옆으로 삐져나온 매듭 꼬리). 뒤에 game_weld_normals.py로 법선을 다시 넣을 것
import json,sys,numpy as np
from scipy.spatial import cKDTree
a=sys.argv;src,name=a[1],a[2];d=['0.03','0.08','0.2'];EPS,R0,R1=[float(x) for x in (a[3:6]+d[len(a[3:6]):])]
M=json.load(open(src));NB=len(M['bones']);m=[x for x in M['meshes'] if x['name']==name][0];b=[x for x in M['meshes'] if x['name']=='body'][0]
def dense(x):
  S=np.array(x['skinIndex']).reshape(-1,4);W=np.array(x['skinWeight'],float).reshape(-1,4);D=np.zeros((len(S),NB))
  for k in range(4):np.add.at(D,(np.arange(len(S)),S[:,k]),W[:,k])
  return D
BP=np.array(b['pos'],float);BI=np.array(b['idx']).reshape(-1,3);BD=dense(b);P=np.array(m['pos'],float);D=dense(m)
# 몸 점 법선(같은 자리 점끼리 묶어 넓이 무게 평균)
_,inv=np.unique(np.round(BP*500).astype(int),axis=0,return_inverse=True);inv=inv.ravel()
fn=np.cross(BP[BI[:,1]]-BP[BI[:,0]],BP[BI[:,2]]-BP[BI[:,0]]);acc=np.zeros((inv.max()+1,3))
for k in range(3):np.add.at(acc,inv[BI[:,k]],fn)
BN=acc[inv];BN/=np.linalg.norm(BN,axis=1,keepdims=True)+1e-12
A,B,C=BP[BI[:,0]],BP[BI[:,1]],BP[BI[:,2]];tree=cKDTree((A+B+C)/3)
def closest(P,K=32):
  """점마다 가장 가까운 몸 삼각형과 그 위의 자리(무게 세 개)"""
  _,J=tree.query(P,k=K);p=P[:,None,:];a,b,c=A[J],B[J],C[J];ab,ac,ap=b-a,c-a,p-a
  d1=(ab*ap).sum(-1);d2=(ac*ap).sum(-1);bp=p-b;d3=(ab*bp).sum(-1);d4=(ac*bp).sum(-1);cp=p-c;d5=(ab*cp).sum(-1);d6=(ac*cp).sum(-1)
  vc=d1*d4-d3*d2;vb=d5*d2-d1*d6;va=d3*d6-d5*d4;den=va+vb+vc;den=np.where(np.abs(den)<1e-20,1e-20,den)
  v=vb/den;w=vc/den;u=1-v-w                                   # 면 안쪽
  def S(cond,U,V,W):
    nonlocal u,v,w;u=np.where(cond,U,u);v=np.where(cond,V,v);w=np.where(cond,W,w)
  z=np.zeros_like(d1);o=z+1;cl=lambda x:np.clip(x,0,1)
  t=cl((d4-d3)/np.where(np.abs((d4-d3)+(d5-d6))<1e-20,1e-20,(d4-d3)+(d5-d6)));S((va<=0)&((d4-d3)>=0)&((d5-d6)>=0),z,1-t,t)
  t=cl(d2/np.where(np.abs(d2-d6)<1e-20,1e-20,d2-d6));S((vb<=0)&(d2>=0)&(d6<=0),1-t,z,t)
  t=cl(d1/np.where(np.abs(d1-d3)<1e-20,1e-20,d1-d3));S((vc<=0)&(d1>=0)&(d3<=0),1-t,t,z)
  S((d6>=0)&(d5<=d6),z,z,o);S((d3>=0)&(d4<=d3),z,o,z);S((d1<=0)&(d2<=0),o,z,z)
  q=u[...,None]*a+v[...,None]*b+w[...,None]*c;dist=np.linalg.norm(q-p,axis=-1);k=dist.argmin(1);r=np.arange(len(P))
  return J[r,k],np.stack([u[r,k],v[r,k],w[r,k]],1),q[r,k],dist[r,k]
RG=np.ones(len(P))
if len(a)>6:
  RG=np.zeros(len(P));Q=np.stack([np.abs(P[:,0]),P[:,1],P[:,2]],1)
  for bx in a[6].split(';'):
    v=np.array(bx.split(','),float);lo,hi=v[0::2],v[1::2];RG=np.maximum(RG,np.clip(np.minimum(Q-lo,hi-Q).min(1)/0.15,0,1))
n=0
for it in range(3):                                           # 밀어 내기(면이 바뀔 수 있어 몇 번)
  T,UVW,Qc,dist=closest(P);N=(BN[BI[T]]*UVW[...,None]).sum(1);N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-12
  s=((P-Qc)*N).sum(1);mv=(s<EPS)&(dist<R1)&(RG>0);P[mv]+=N[mv]*((EPS-s[mv])*RG[mv])[:,None]
  if len(a)>7:
    SM=float(a[7]);fl=(s>SM)&(RG>0)&(dist<1);P[fl]-=N[fl]*((s[fl]-SM)*RG[fl])[:,None]
  if it==0:n=mv.sum();mx=(EPS-s[mv]).max() if n else 0
T,UVW,Qc,dist=closest(P);W3=(BD[BI[T]]*UVW[...,None]).sum(1)
al=(RG*np.clip((R1-dist)/(R1-R0),0,1))[:,None];D=al*W3+(1-al)*D
o=np.argsort(-D,1)[:,:4];W=np.take_along_axis(D,o,1);W/=W.sum(1,keepdims=True)
m['pos']=np.round(P,4).tolist();m['skinIndex']=o.ravel().tolist();m['skinWeight']=np.round(W,4).ravel().tolist();m.pop('n',None)
json.dump(M,open(src,'w'),separators=(',',':'));print('밀어 낸 점',int(n),'가장 많이(0.1m)',round(float(mx),3),'/ 몸 면 무게 쓴 점(반 넘게)',int((al[:,0]>.5).sum()),'/',len(P))
