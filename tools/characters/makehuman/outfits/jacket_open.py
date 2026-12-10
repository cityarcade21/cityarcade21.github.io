# 재킷 앞을 매끈한 선으로 잘라 열기: python3 cutjk.py in.json out.json W Ytop
import json,sys,numpy as np
d=json.load(open(sys.argv[1]));m=d['meshes'][0];W=float(sys.argv[3]);YT=float(sys.argv[4])
P=np.array(m['pos'],float);UV=np.array(m['uv'],float);N=np.array(m['n'],float).reshape(-1,3)
SI=np.array(m['skinIndex']).reshape(-1,4);SW=np.array(m['skinWeight'],float).reshape(-1,4);F=np.array(m['idx']).reshape(-1,3)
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
