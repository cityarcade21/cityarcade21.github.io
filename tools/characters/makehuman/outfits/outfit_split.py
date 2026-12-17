# python3 split.py 옷.json 조각이름 ymax 출력.json hide_ymax : 연결 조각 중 평균 높이 < ymax 만 남기고, hide는 몸 면 중심 y < hide_ymax 만
import json,sys,numpy as np
sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)));from garment import runs
O=json.load(open(sys.argv[1]));nm=sys.argv[2];ym=float(sys.argv[3]);hy=float(sys.argv[5])
m=[m for m in O['meshes'] if m['name']==nm][0]
P=np.array(m['pos'],float);F=np.array(m['idx']).reshape(-1,3);n=len(P)
par=list(range(n))
def f(a):
  while par[a]!=a: par[a]=par[par[a]];a=par[a]
  return a
g=np.unique(np.round(P,4),axis=0,return_inverse=True)[1].ravel()
first={}
for i,k in enumerate(g):
  if k in first: par[f(i)]=f(first[k])
  else: first[k]=i
for a,b,c in F: par[f(a)]=f(b);par[f(b)]=f(c)
r=np.array([f(i) for i in range(n)])
keep=np.zeros(n,bool)
for c in np.unique(r):
  sel=r==c; print('comp',sel.sum(),round(P[sel,1].mean(),2))
  if P[sel,1].mean()<ym: keep|=sel
mp=-np.ones(n,int);mp[keep]=np.arange(keep.sum())
F2=F[keep[F].all(1)];m['idx']=mp[F2].ravel().tolist()
m['pos']=P[keep].tolist();m['uv']=np.array(m['uv'])[keep].tolist()
for k,w in (('skinIndex',4),('skinWeight',4),('n',3)): m[k]=np.array(m[k]).reshape(-1,w)[keep].ravel().tolist()
for k in ('col',):
  if k in m: m[k]=np.array(m[k])[keep].tolist()
O['meshes']=[m]
B=json.load(open('../../../../room1009/outfits/base.json'))['meshes'][0];BP=np.array(B['pos']);BF=np.array(B['idx']).reshape(-1,3)
ex=lambda rr:[i for k in range(0,len(rr),2) for i in range(rr[k],rr[k]+rr[k+1])]
h=[i for i in ex(O['hide']) if BP[BF[i]].mean(0)[1]<hy];O['hide']=runs(h)
O.pop('morph',None) if len(sys.argv)<7 else None
json.dump(O,open(sys.argv[4],'w'),separators=(',',':'));print('kept',keep.sum(),'hide',len(h))
