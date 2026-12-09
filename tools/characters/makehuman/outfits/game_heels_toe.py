# 게임 옷 하이힐 앞쪽(발끝) 다시 짜기(2026-12-09 어려운 일 12).
# 구두 앞쪽이 윗단에서 발끝까지 가늘고 긴 삼각형으로 엉켜 있어 옆면에 세로 주름선·뾰족한 조각이 보였다.
# 몸통을 z=ZC에서 자르고, 그 앞은 단면(바깥 껍질)을 따라 고른 격자로 새로 만든다. 굽·뒤꿈치·ZC 뒤 윗단은 그대로.
# 발 넣는 구멍 앞 끝은 ZT에서 둥글게 닫는다. 새 점은 발(foot) 뼈에만 묶는다(게임은 발끝 뼈를 돌리지 않음).
# python3 game_heels_toe.py 옷.json [출력.json]   (환경값 ZC 자르는 자리, ZT 구멍 앞 끝, M 둘레 점 수, SG 앞뒤 고르기 폭)
import json,sys,os,numpy as np
p=sys.argv[1];out=sys.argv[2] if len(sys.argv)>2 else p
ZC=float(os.environ.get('ZC',0.25));M=int(os.environ.get('M',40));SG=float(os.environ.get('SG',0.12));ZT=os.environ.get('ZT')
NO,NC=int(os.environ.get('NO',10)),int(os.environ.get('NC',11))
O=json.load(open(p));m=next(x for x in O['meshes'] if x['name']=='heels')
P=np.array(m['pos'],float).reshape(-1,3);UV=np.array(m['uv'],float).reshape(-1,2);I=np.array(m['idx']).reshape(-1,3)
SI=np.array(m['skinIndex']).reshape(-1,4);SW=np.array(m['skinWeight'],float).reshape(-1,4)
def comps(n,I):
  par=list(range(n))
  def f(a):
    while par[a]!=a:par[a]=par[par[a]];a=par[a]
    return a
  for t in I:par[f(t[0])]=f(t[1]);par[f(t[1])]=f(t[2])
  return np.array([f(i) for i in range(n)])
def slice_z(T,z):
  S=[]
  for t in T:
    q=P[t];d=q[:,2]-z
    if (d>0).all() or (d<=0).all():continue
    pts=[q[a]+d[a]/(d[a]-d[b])*(q[b]-q[a]) for a,b in ((0,1),(1,2),(2,0)) if (d[a]>0)!=(d[b]>0)]
    if len(pts)==2:S.append((pts[0][:2],pts[1][:2]))
  return np.array(S)
def ray(S,c,th):   # 위(+y)에서 +x 쪽으로 도는 각도 th. 가장 바깥에서 맞는 거리(없으면 nan)
  d=np.stack([np.sin(th),np.cos(th)],-1);a=S[:,0]-c;e=S[:,1]-S[:,0];r=np.full(len(th),np.nan)
  for k in range(len(th)):
    den=d[k,0]*e[:,1]-d[k,1]*e[:,0]
    with np.errstate(divide='ignore',invalid='ignore'):
      t=(a[:,0]*e[:,1]-a[:,1]*e[:,0])/den;u=(a[:,0]*d[k,1]-a[:,1]*d[k,0])/den
    ok=(np.abs(den)>1e-12)&(t>0)&(u>=-1e-6)&(u<=1+1e-6)
    if ok.any():r[k]=t[ok].max()
  return r
def fill(r):   # 빈 각도는 가까운 값으로 메움(돌아가며)
  n=len(r);ok=~np.isnan(r)
  if ok.all():return r
  ix=np.where(ok)[0];x=np.concatenate([ix-n,ix,ix+n]);y=np.tile(r[ix],3)
  return np.interp(np.arange(n),x,y)
cp=comps(len(P),I);ids,cnt=np.unique(cp,return_counts=True)
nP,nUV,nSI,nSW,nI=[],[],[],[],[]
def add(q,uv,si,sw):nP.append(np.asarray(q,float));nUV.append(uv);nSI.append(si);nSW.append(sw);return len(nP)-1
N=720;TH=np.arange(N)*2*np.pi/N
for cid,c in zip(ids,cnt):
  if c<3:continue                                  # 잘라 내고 남은 외톨이 점은 버림
  vs=np.where(cp==cid)[0];T=I[cp[I[:,0]]==cid];mp={}
  def keep(v):
    if v not in mp:mp[v]=add(P[v],UV[v],SI[v],SW[v])
    return mp[v]
  if P[vs,1].min()<P[:,1].min()+0.3:                        # 굽: 그대로
    for t in T:nI.append([keep(v) for v in t])
    continue
  foot=int(SI[vs[np.argmin(P[vs,2])]][np.argmax(SW[vs[np.argmin(P[vs,2])]])]);fsi=[foot,0,0,0];fsw=[1.,0,0,0]
  zmax=P[vs,2].max()
  # 1) ZC 뒤쪽만 남김(걸친 삼각형은 자름)
  ev={};B=[]
  def cut(a,b):
    k=(min(a,b),max(a,b))
    if k not in ev:
      u=(ZC-P[a,2])/(P[b,2]-P[a,2]);ev[k]=add(P[a]+u*(P[b]-P[a]),UV[a]+u*(UV[b]-UV[a]),fsi,fsw);B.append(ev[k])
    return ev[k]
  for t in T:
    ins=[P[v,2]<=ZC for v in t]
    if all(ins):nI.append([keep(v) for v in t]);continue
    if not any(ins):continue
    poly=[]
    for i in range(3):
      a,b=t[i],t[(i+1)%3]
      if ins[i]:poly.append(keep(a))
      if ins[i]!=ins[(i+1)%3]:poly.append(cut(a,b))
    for i in range(1,len(poly)-1):nI.append([poly[0],poly[i],poly[i+1]])
  # 원래 면이 바깥을 보는지(감는 방향 맞추기)
  S0=slice_z(T,ZC);c0=np.array([(S0[...,0].min()+S0[...,0].max())/2,(S0[...,1].min()+S0[...,1].max())/2])
  sgn=0
  for t in T:
    q=P[t];
    if q[:,2].max()>ZC:continue
    nrm=np.cross(q[1]-q[0],q[2]-q[0]);sgn+=np.sign(nrm[:2]@(q.mean(0)[:2]-c0))
  outw=sgn>=0
  # 2) 단면 줄: 구멍 각도(위쪽 빈 구간)와 중심
  def cen(z):
    S=slice_z(T,z);return S,np.array([(S[...,0].min()+S[...,0].max())/2,(S[...,1].min()+S[...,1].max())/2])
  r0=ray(S0,c0,TH);miss=np.isnan(r0);a=0
  while miss[a]:a+=1
  b=N-1
  while miss[b]:b-=1
  tL0,tR0=TH[a],2*np.pi-TH[b]
  if ZT:zt=float(ZT)
  else:                                              # 원래 구멍 앞 끝: 맨 위로 쏜 줄이 처음 맞는 z
    zt=ZC
    for z in np.arange(ZC,zmax,0.01):
      S,c=cen(z)
      if not np.isnan(ray(S,c,np.array([0.]))[0]):zt=z;break
  zs=list(ZC+(zt-ZC)*(1-(1-np.arange(1,NO+1)/NO)**1.5))+list(zt+(zmax-0.004-zt)*np.sin(np.arange(1,NC+1)/NC*np.pi/2))
  # 줄마다 중심을 따로 잡으면 고를 때 어긋나 띠가 생긴다 → 자른 자리 중심에서 발끝 중심까지 곧은 선
  ze=zmax-0.08;ce=cen(ze)[1];cs=np.array([c0]+[c0+(ce-c0)*(z-ZC)/(ze-ZC) for z in zs])
  R=[]
  for i,z in enumerate(zs):
    S,_=cen(z);r=ray(S,cs[i+1],TH)
    if z<zt-1e-9:                                    # 열린 줄: 위쪽 빈 구간 말고 다른 빈 곳(옆 틈)만 메움
      f=fill(r)
    else:f=fill(r)
    R.append(f)
  R=np.array(R)
  # 앞뒤 방향으로 고르게(z 거리 기준 가우스). 자른 자리(ZC)와 발끝 가까이는 덜 고르게 해서 이어지게 한다
  Ra=np.vstack([fill(r0)[None],R]);za=np.array([ZC]+zs);dz=np.gradient(za);Rs=Ra.copy()
  for i in range(1,len(za)):
    sg=SG*min(1,(za[i]-ZC)/0.15,(zmax-za[i])/0.2)
    if sg<1e-3:continue
    w=np.exp(-(za-za[i])**2/(2*sg*sg))*dz;Rs[i]=(w[:,None]*Ra).sum(0)/w.sum()
  R=Rs[1:]
  tj=np.arange(M)/(M-1);grid=[]
  for i,z in enumerate(zs):
    u=min(1,(z-ZC)/max(zt-ZC,1e-6));k=np.sqrt(max(0,1-u*u));tL,tR=tL0*k,tR0*k
    th=tL+tj*(2*np.pi-tL-tR);rr=np.interp(th,np.concatenate([TH,[2*np.pi]]),np.concatenate([R[i],R[i][:1]]))
    closed=k<1e-6;row=[]
    for j in range(M):
      if closed and j==M-1:row.append(row[0]);continue
      q=np.array([cs[i+1][0]+rr[j]*np.sin(th[j]),cs[i+1][1]+rr[j]*np.cos(th[j]),z])
      src=vs[np.argmin(((P[vs]-q)**2).sum(1))];row.append(add(q,UV[src],fsi,fsw))
    grid.append(row)
  def tri(a,b,c):
    if len({a,b,c})==3:nI.append([a,b,c] if outw else [a,c,b])
  # 3) 자른 가장자리 ↔ 첫 줄 잇기(각도 순서로 지퍼)
  def ang(v):
    q=nP[v][:2]-c0;return (np.arctan2(q[0],q[1])%(2*np.pi)-tL0)/(2*np.pi-tL0-tR0)
  B=sorted(set(B),key=ang);tb=[ang(v) for v in B];g=grid[0];i=j=0
  while i<len(B)-1 or j<M-1:
    if j==M-1 or (i<len(B)-1 and tb[i+1]<=tj[j+1]):tri(B[i],g[j],B[i+1]);i+=1
    else:tri(B[i],g[j],g[j+1]);j+=1
  for a,b in zip(grid[:-1],grid[1:]):
    for j in range(M-1):tri(a[j],b[j],b[j+1]);tri(a[j],b[j+1],a[j+1])
  last=grid[-1];tip=add(np.array([*np.mean([nP[v][:2] for v in last[:-1]],0),zmax]),nUV[last[0]],fsi,fsw)
  for j in range(M-1):tri(last[j],tip,last[j+1])
  print('한 짝: 가장자리 점',len(B),'구멍 끝 z',round(float(zt),3),'구멍 각도',round(float(np.degrees(tL0))),round(float(np.degrees(tR0))),'바깥 방향',bool(outw))
m['pos']=[[round(float(v),5) for v in q] for q in nP];m['uv']=[[round(float(v),4) for v in q] for q in nUV]
m['idx']=[int(v) for t in nI for v in t];m['skinIndex']=[int(v) for q in nSI for v in q];m['skinWeight']=[round(float(v),4) for q in nSW for v in q]
m.pop('n',None)
print('점',len(P),'→',len(nP),'삼각형',len(I),'→',len(nI))
json.dump(O,open(out,'w'),separators=(',',':'))
