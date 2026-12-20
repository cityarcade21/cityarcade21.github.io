# 완성된 유진 얼굴에 MakeHuman 얼굴 조절값을 덧붙이기(2026-12-18 유진3, 사용자 "코랑 인중을 좀더 짧게")
# python3 -I face_tweak.py <mpfb/data> <유진.json> <저장.json> '<조절값:세기,...>'
#   예: 'nose/nose-scale-vert-decr:.5,mouth/mouth-trans-up:.5' (코 짧게 + 입을 올려 인중 짧게)
#   얼굴은 face_from.py로 시안 점을 그대로 옮긴 것이라 make_eugene의 targets로는 안 바뀜 → 다 만든 뒤 이 도구로
#   조절값 차이(base.obj 점)를 몸 uv로 짝지어 축마다 크기를 맞춰 더함. 이·혀·눈썹·속눈썹·머리카락은 가까운 몸 점 이동을 따라감(눈알은 그대로)
import sys,os,json,gzip,numpy as np
from scipy.spatial import cKDTree
MP,INP,OUT,TS=sys.argv[1:5]
T={k:float(v) for k,v in (x.split(':') for x in TS.split(',') if x)}
def load_obj(p):
    V=[];VT=[];F=[];g=None
    for line in open(p,errors="ignore"):
        if line.startswith("v "):V.append([float(x) for x in line.split()[1:4]])
        elif line.startswith("vt "):VT.append([float(x) for x in line.split()[1:3]])
        elif line.startswith("g "):g=line.split()[1] if len(line.split())>1 else None
        elif line.startswith("f ") and g=='body':F.append([[int(i)-1 for i in c.split("/")[:2]] for c in line.split()[1:]])
    return np.array(V),np.array(VT),F
V,VT,BF=load_obj(os.path.join(MP,'3dobjs','base.obj'))
D=np.zeros_like(V)
for n,w in T.items():
    p=os.path.join(MP,'targets',n+'.target.gz')
    if not os.path.exists(p):sys.exit('없음 '+n)
    for line in gzip.open(p,'rt'):
        s=line.split()
        if len(s)==4 and not line.startswith('#'):D[int(s[0])]+=w*np.array([float(x) for x in s[1:]])
t2v={}
for f in BF:
    for vi,ti in f:t2v[ti]=vi
tis=np.array(sorted(t2v));vt=cKDTree(VT[tis])
d=json.load(open(INP));M={m['name']:m for m in d['meshes']};G=M['body']
flat=not isinstance(G['pos'][0],list)
GP=np.array(G['pos'],float).reshape(-1,3);GU=np.array(G['uv']).reshape(-1,2)
dd,k=vt.query(GU);vi=np.array([t2v[t] for t in tis[k]])
hm=GP[:,1]>GP[:,1].max()-.12*(GP[:,1].max()-GP[:,1].min())   # 머리 점(키 위쪽 12%)
a=V[vi[hm]];b=GP[hm];s=np.sqrt(((b-b.mean(0))**2).sum(0)/((a-a.mean(0))**2).sum(0))
Dl=D[vi]*s;print('크기',np.round(s,4),'바뀐 점',(np.abs(Dl).sum(1)>1e-7).sum(),'최대 이동',round(np.abs(Dl).max(),4))
P=GP+Dl
I=np.array(G['idx']).reshape(-1,3);N=np.zeros_like(P);fn=np.cross(P[I[:,1]]-P[I[:,0]],P[I[:,2]]-P[I[:,0]])
for j in range(3):np.add.at(N,I[:,j],fn)
N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9;ch=np.abs(Dl).sum(1)>1e-7
if 'n' in G:n0=np.array(G['n']).reshape(-1,3);n0[ch]=N[ch];G['n']=np.round(n0,4).ravel().tolist()
G['pos']=np.round(P,5).ravel().tolist() if flat else np.round(P,5).tolist()
hv=np.where(hm)[0];ht=cKDTree(GP[hv])
for nm in('teeth','tongue','brows','lashes','hair'):
    if nm not in M:continue
    fl=not isinstance(M[nm]['pos'][0],list);Q=np.array(M[nm]['pos'],float).reshape(-1,3)
    dist,kk=ht.query(Q,8);ww=1/(dist+.002)**2;ww/=ww.sum(1,keepdims=True);Q2=Q+(ww[...,None]*Dl[hv[kk]]).sum(1)
    M[nm]['pos']=np.round(Q2,5).ravel().tolist() if fl else np.round(Q2,5).tolist()
json.dump(d,open(OUT,'w'),separators=(',',':'));print('저장',OUT)
