# 옷.json 조각이름 ymin 몸.json 출력.json : 연결 조각 중 평균 높이 > ymin 만 남기고, hide는 몸 면 중심 y > ymin 만
import json,sys,numpy as np
sys.path.insert(0,sys.argv[6]);from garment import runs
O=json.load(open(sys.argv[1]));nm=sys.argv[2];ym=float(sys.argv[3]);M=json.load(open(sys.argv[4]))
m=[m for m in O['meshes'] if m['name']==nm][0]
flat=not isinstance(m['pos'][0],list)
P=np.array(m['pos'],float).reshape(-1,3);F=np.array(m['idx']).reshape(-1,3);n=len(P)
par=list(range(n))
def f(a):
    while par[a]!=a: par[a]=par[par[a]];a=par[a]
    return a
for a,b,c in F: par[f(a)]=f(b);par[f(c)]=f(b)
r=np.array([f(i) for i in range(n)]);keep=np.zeros(n,bool)
for c in np.unique(r):
    s=r==c
    if P[s,1].mean()>ym: keep[s]=1
print('keep',keep.sum(),'/',n)
new=-np.ones(n,int);new[keep]=np.arange(keep.sum());Fk=F[keep[F].all(1)]

for key in list(m):
    v=m[key]
    if key=='idx': m[key]=new[Fk].ravel().tolist()
    elif isinstance(v,list) and len(v) and key!='idx':
        tot=np.array(v).size
        if tot%n==0 and tot>=n:
            k=tot//n;a=np.array(v).reshape(n,k)[keep];m[key]=a.tolist() if isinstance(v[0],list) else a.ravel().tolist()
for key in ('mat',):
    if key in m and isinstance(m[key].get('col'),list) and len(m[key]['col'])==n: m[key]['col']=np.array(m[key]['col'])[keep].tolist()
b=next(x for x in M['meshes'] if x['name']=='body');BP=np.array(b['pos'],float).reshape(-1,3);BF=np.array(b['idx']).reshape(-1,3)
cy=BP[BF,1].mean(1);h=O['hide'];H=[i for k in range(0,len(h),2) for i in range(h[k],h[k]+h[k+1]) if cy[i]>ym]
O['meshes']=[m];O['hide']=runs(sorted(H));json.dump(O,open(sys.argv[5],'w'),separators=(',',':'))
