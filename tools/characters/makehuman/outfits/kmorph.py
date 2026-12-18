# MakeHuman 가슴 조절값을 이미 만든 몸(json)에 바로 얹기(2026-12-17, K 가슴 F): MPFB_DATA=<mpfb/data> python3 kmorph.py <몸.json> <출력.json> '<targets json 또는 파일>'
# 몸은 build.py로 만든 MakeHuman 기본 몸(점 14,517개: K 옛 몸·메이·미도리 같음). 기본 몸 점 대응(SRC)을 build.py uvsplit과 같은 순서로 다시 만들고, 키 비율로 배율을 맞춘다
import json,sys,gzip,numpy as np,os
MP=os.environ.get('MPFB_DATA','mh/mpfb/mpfb/data')
def load_obj(p,group=None):
    V=[];VT=[];F=[];g=None
    for l in open(p):
        t=l.split()
        if not t: continue
        if t[0]=='v': V.append([float(x) for x in t[1:4]])
        elif t[0]=='vt': VT.append([float(x) for x in t[1:3]])
        elif t[0]=='g': g=t[1]
        elif t[0]=='f' and (group is None or g==group):
            F.append([(int(c.split('/')[0])-1,int(c.split('/')[1])-1 if len(c.split('/'))>1 and c.split('/')[1] else -1) for c in t[1:]])
    return np.array(V),np.array(VT),F
V,VT,BF=load_obj(MP+'/3dobjs/base.obj','body')
key={};SRC=[]
for f in BF:
    for vi,ti in f:
        if (vi,ti) not in key: key[(vi,ti)]=len(SRC); SRC.append(vi)
SRC=np.array(SRC)
M=json.load(open(sys.argv[1])); m=[m for m in M['meshes'] if m['name']=='body'][0]
P=np.array(m['pos'],float).reshape(-1,3); assert len(P)==len(SRC),(len(P),len(SRC))
# 배율: 키(y 범위) 비율
B=V[SRC]; s=(P[:,1].max()-P[:,1].min())/(B[:,1].max()-B[:,1].min())
D=np.zeros_like(V)
for name,w in (json.load(open(sys.argv[3]))['targets'] if sys.argv[3].endswith('.json') else json.loads(sys.argv[3])).items():
    idx=[];d=[]
    for line in gzip.open(MP+'/targets/'+name+'.target.gz','rt'):
        t=line.split()
        if len(t)==4 and not line.startswith('#'): idx.append(int(t[0])); d.append([float(x) for x in t[1:]])
    if idx: D[np.array(idx)]+=w*np.array(d)   # 빈 조절값(기본 몸과 같음)은 건너뜀
P2=P+D[SRC]*s
m['pos']=P2.tolist(); m.pop('n',None)
json.dump(M,open(sys.argv[2],'w')); print('scale',round(s,3),'moved max',round(float(np.abs(D[SRC]*s).max()),3))
