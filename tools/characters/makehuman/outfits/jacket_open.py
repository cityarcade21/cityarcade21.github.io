# 재킷 앞을 매끈한 선으로 잘라 열기: python3 cutjk.py in.json out.json W Ytop
import json,sys,numpy as np
d=json.load(open(sys.argv[1]));m=d['meshes'][0];W=float(sys.argv[3]);YT=float(sys.argv[4])
P=np.array(m['pos'],float);UV=np.array(m['uv'],float);N=np.array(m['n'],float).reshape(-1,3)
SI=np.array(m['skinIndex']).reshape(-1,4);SW=np.array(m['skinWeight'],float).reshape(-1,4);F=np.array(m['idx']).reshape(-1,3)
import os
DR=os.environ.get('DRAPE')   # 열린 앞판을 가슴 꼭짓점에서 아래로 곧게 떨어뜨림(몸 따라 안으로 말려 들지 않게): 기울기(z/높이)
if DR is not None:
  YA=float(os.environ.get('YA',4.25));fr=(P[:,2]>0.2)&(P[:,1]<YA)
  xb=np.linspace(0,1.4,15);za=[P[(np.abs(np.abs(P[:,0])-xx)<0.12)&(np.abs(P[:,1]-YA)<0.2)&(P[:,2]>0),2].max(initial=0) for xx in xb]
  zt=np.interp(np.abs(P[:,0]),xb,za)-float(DR)*(YA-P[:,1])
  fade=np.clip((1.25-np.abs(P[:,0]))/0.35,0,1)*np.clip((YA-P[:,1])/0.25,0,1)**0.5
  nz=np.where(fr,P[:,2]+np.maximum(zt-P[:,2],0)*fade,P[:,2]);print('moved',(nz>P[:,2]+1e-4).sum());P[:,2]=nz
w=np.interp(P[:,1],[0,YT-0.5,YT],[W,W,0.0])
s=np.where((P[:,2]>0.15)&(P[:,1]<YT),np.abs(P[:,0])-w,1.0)  # >0 남김
s[np.abs(s)<1e-4]=1e-4
pos=list(P);uv=list(UV);n=list(N);si=list(SI);sw=list(SW);cache={}
def cut(a,b):
  k=(min(a,b),max(a,b))
  if k not in cache:
    t=s[a]/(s[a]-s[b]);pos.append(P[a]+(P[b]-P[a])*t);uv.append(UV[a]+(UV[b]-UV[a])*t);n.append(N[a]+(N[b]-N[a])*t)
    src=a if s[a]>0 else b;si.append(SI[src]);sw.append(SW[src]);cache[k]=len(pos)-1
  return cache[k]
out=[]
for f in F:
  S=s[f]
  if (S>0).all(): out.append(list(f));continue
  if (S<=0).all(): continue
  poly=[]
  for k in range(3):
    i,j=f[k],f[(k+1)%3]
    if s[i]>0: poly.append(i)
    if (s[i]>0)!=(s[j]>0): poly.append(cut(i,j))
  for k in range(1,len(poly)-1): out.append([poly[0],poly[k],poly[k+1]])
used=np.unique(np.array(out));mp=-np.ones(len(pos),int);mp[used]=np.arange(len(used))
m['pos']=np.round(np.array(pos)[used],5).tolist();m['uv']=np.round(np.array(uv)[used],5).tolist()
m['n']=np.round(np.array(n)[used],4).ravel().tolist();m['skinIndex']=np.array(si)[used].ravel().tolist();m['skinWeight']=np.round(np.array(sw)[used],4).ravel().tolist()
m['idx']=mp[np.array(out)].ravel().tolist();json.dump(d,open(sys.argv[2],'w'),separators=(',',':'));print('tris',len(out))
