import json,sys,numpy as np,os
src,dst,name=sys.argv[1],sys.argv[2],sys.argv[3]; GAP=float(os.environ.get('GAP',0.012)); KEEP=float(os.environ.get('KEEP',0.25))
M=json.load(open(src)); d={m['name']:m for m in M['meshes']}
B=np.array(d['body']['pos'],float).reshape(-1,3); S=np.array(d[name]['pos'],float).reshape(-1,3)
def hull(p):
  p=sorted(map(tuple,p));
  if len(p)<3: return np.array(p)
  def cr(o,a,b): return (a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0])
  lo=[];up=[]
  for q in p:
    while len(lo)>=2 and cr(lo[-2],lo[-1],q)<=0: lo.pop()
    lo.append(q)
  for q in reversed(p):
    while len(up)>=2 and cr(up[-2],up[-1],q)<=0: up.pop()
    up.append(q)
  return np.array(lo[:-1]+up[:-1])
def ray(h,c,u):
  best=None
  for i in range(len(h)):
    a=h[i]-c;b=h[(i+1)%len(h)]-c;e=b-a;den=u[0]*(-e[1])-u[1]*(-e[0])
    if abs(den)<1e-9: continue
    t=(a[0]*(-e[1])-a[1]*(-e[0]))/den; s=(u[0]*a[1]-u[1]*a[0])/den
    if t>0 and -1e-6<=s<=1+1e-6: best=t if best is None else max(best,t)
  return best
ytop=S[:,1].max(); cache={}
xw=float(os.environ.get('XW',0.22))
for i,v in enumerate(S):
  if v[1]>ytop-0.6: continue  # 허리띠 근처는 그대로
  k=round(v[1]/0.1)
  if k not in cache:
    sl=B[(abs(B[:,1]-k*0.1)<0.12)&(abs(B[:,0])<xw)][:,[0,2]]
    cache[k]=(hull(sl),sl.mean(0)) if len(sl)>5 else None
  if cache[k] is None: continue
  h,c=cache[k]; p=v[[0,2]]-c; r=np.linalg.norm(p)
  if r<1e-6: continue
  u=p/r; rb=ray(h,np.zeros(2),u) if False else ray(h-c+c, c, u)
  if rb is None: continue
  # ray computed relative to c
  tgt=rb+GAP
  if r>tgt: S[i,[0,2]]=c+u*(tgt+(r-tgt)*KEEP)
d[name]['pos']=[round(x,5) for x in S.ravel().tolist()] if not isinstance(d[name]['pos'][0],list) else S.round(5).tolist()
json.dump(M,open(dst,'w'),separators=(',',':'))
print('ok',len(cache))
