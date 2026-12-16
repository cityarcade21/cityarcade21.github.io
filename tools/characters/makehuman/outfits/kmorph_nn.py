# kmorph.py와 같지만 가슴을 잘게 나눠 점이 더 붙은 몸(K 기본 몸 room1009/outfits/base.json과 그걸로 만든 베스 등)에도 얹는다(2026-12-17 가슴 스킬 2)
# MPFB_DATA=<mpfb/data> python3 kmorph_nn.py <몸.json> <출력.json> '<targets json 또는 파일>'
# 앞 14,517개 점은 MakeHuman 기본 몸 순서 그대로라 바로 옮기고, 뒤에 붙은 점은 가까운 앞 점 4개의 옮김을 거리로 섞는다
import json,sys,gzip,numpy as np,os
from scipy.spatial import cKDTree
MP=os.environ.get('MPFB_DATA','mh/mpfb/mpfb/data')
def load_obj(p,group=None):
    V=[];VT=[];F=[];g=None
    for l in open(p):
        t=l.split()
        if not t: continue
        if t[0]=='v': V.append([float(x) for x in t[1:4]])
        elif t[0]=='g': g=t[1]
        elif t[0]=='f' and (group is None or g==group):
            F.append([(int(c.split('/')[0])-1,int(c.split('/')[1])-1 if len(c.split('/'))>1 and c.split('/')[1] else -1) for c in t[1:]])
    return np.array(V),F
V,BF=load_obj(MP+'/3dobjs/base.obj','body')
key={};SRC=[]
for f in BF:
    for vi,ti in f:
        if (vi,ti) not in key: key[(vi,ti)]=len(SRC); SRC.append(vi)
SRC=np.array(SRC);N=len(SRC)
M=json.load(open(sys.argv[1])); m=[m for m in M['meshes'] if m['name']=='body'][0]
P=np.array(m['pos'],float).reshape(-1,3); assert len(P)>=N,(len(P),N)
B=V[SRC]; s=(P[:N,1].max()-P[:N,1].min())/(B[:,1].max()-B[:,1].min())
D=np.zeros_like(V)
T=sys.argv[3]; T=json.load(open(T))['targets'] if T.endswith('.json') else json.loads(T)
for name,w in T.items():
    idx=[];d=[]
    for line in gzip.open(MP+'/targets/'+name+'.target.gz','rt'):
        t=line.split()
        if len(t)==4 and not line.startswith('#'): idx.append(int(t[0])); d.append([float(x) for x in t[1:]])
    D[np.array(idx)]+=w*np.array(d)
DD=D[SRC]*s; out=np.zeros_like(P); out[:N]=DD
if len(P)>N:
    dist,i=cKDTree(P[:N]).query(P[N:],k=4); w=1/(dist+1e-4)**2; w/=w.sum(1)[:,None]; out[N:]=np.einsum('nk,nkc->nc',w,DD[i])
m['pos']=np.round(P+out,4).tolist(); m.pop('n',None)
json.dump(M,open(sys.argv[2],'w'),separators=(',',':')); print('scale',round(s,3),'extra',len(P)-N,'moved max',round(float(np.abs(out).max()),3))
