# MakeHuman 이 자료(.mhclo+.obj)를 Room1009 케이 몸(base.json)의 이 자리로 옮겨 teeth 조각을 바꾼 json을 만든다(2026-12-14 자산2).
# 원리: 기본 몸(base.obj)에 기본 이(teeth_base)와 새 이를 각각 맞춘 뒤, 기본 이 → 케이 이 사이 아핀 변환(최소제곱)을 구해 새 이에 그대로 쓴다.
#       뼈 무게는 가장 가까운 케이 이 점에서, 입 벌림(mouth-open)은 MakeHuman mouth-open 자료로 기본 몸에서 다시 맞춘 차이로 만든다.
# 사용: python3 -I newteeth.py <base.obj> <teeth_base 폴더> <새 이 폴더> <base.json> <저장.json> <그림 이름>
import sys,os,re,json,numpy as np
from scipy.spatial import cKDTree
BOBJ,TB,NEW,BJ,OUT,TEX=sys.argv[1:7]
TGT=os.path.join(os.path.dirname(os.path.dirname(BOBJ)),'targets/expression/units/caucasian/mouth-open.target.gz')
def load_obj(p):
    V=[];VT=[];F=[]
    for l in open(p,errors='ignore'):
        if l.startswith('v '):V.append([float(x) for x in l.split()[1:4]])
        elif l.startswith('vt '):VT.append([float(x) for x in l.split()[1:3]])
        elif l.startswith('f '):F.append([[int(i)-1 if i else -1 for i in (c.split('/')+[''])[:2]] for c in l.split()[1:]])
    return np.array(V),np.array(VT),F
def mhclo(p):
    head={};refs=[];mode=None
    for l in open(p,errors='ignore'):
        s=l.strip()
        if not s or s.startswith('#'):continue
        t=s.split()
        if t[0]=='verts':mode='v';continue
        if t[0]=='delete_verts':mode='d';continue
        if mode=='v' and re.match(r'^-?\d',t[0]):
            refs.append(([int(t[0])]*3,[1,0,0],[0,0,0]) if len(t)==1 else ([int(x) for x in t[:3]],[float(x) for x in t[3:6]],[float(x) for x in t[6:9]]));continue
        if mode!='d':head[t[0]]=t[1:]
    return head,refs
base0,_,_=load_obj(BOBJ);base=base0
import gzip
tg=np.zeros_like(base0)
for l in gzip.open(TGT,'rt'):
    if l.startswith('#') or not l.strip():continue
    q=l.split();tg[int(q[0])]=[float(x) for x in q[1:4]]
def fit(d):
    f=[x for x in os.listdir(d) if x.endswith('.mhclo')][0];head,refs=mhclo(os.path.join(d,f))
    of=os.path.join(d,head['obj_file'][0]) if 'obj_file' in head and os.path.exists(os.path.join(d,head['obj_file'][0])) else os.path.join(d,[x for x in os.listdir(d) if x.endswith('.obj')][0])
    PV,PVT,PF=load_obj(of);sc=[]
    for ax,k in enumerate(['x_scale','y_scale','z_scale']):
        if k not in head:sc.append(1.);continue
        a,b,den=head[k];sc.append(abs(base[int(a)][ax]-base[int(b)][ax])/float(den))
    sc=np.array(sc);out=np.array([w[0]*base[r[0]]+w[1]*base[r[1]]+w[2]*base[r[2]]+np.array(o)*sc for r,w,o in refs])
    return out,PVT,PF
def uvsplit(V,VT,F):
    key={};pos=[];uv=[];idx=[];src=[]
    for f in F:
        ids=[]
        for vi,ti in f:
            k=(vi,ti)
            if k not in key:key[k]=len(pos);pos.append(V[vi]);uv.append(VT[ti] if ti>=0 else [0,0]);src.append(vi)
            ids.append(key[k])
        for j in range(1,len(ids)-1):idx+=[ids[0],ids[j],ids[j+1]]
    return np.array(pos),np.array(uv),idx,src
R=json.load(open(BJ));m=[x for x in R['meshes'] if x['name']=='teeth'][0]
KP=np.array(m['pos']);
D0,VT0,F0=fit(TB);P0,UV0,I0,_=uvsplit(D0,VT0,F0)
assert len(P0)==len(KP),(len(P0),len(KP))
A=np.c_[P0,np.ones(len(P0))];X,res,_,_=np.linalg.lstsq(A,KP,rcond=None)
err=np.abs(A@X-KP).max();print('affine max err',round(float(err),4))
D1,VT1,F1=fit(NEW);P1,UV1,I1,_=uvsplit(D1,VT1,F1);NP=np.c_[P1,np.ones(len(P1))]@X
# 입 벌림: 기본 몸에 mouth-open 자료를 더해 다시 맞춘 차이 × 아핀의 선형 부분 (2026-12-14: 점마다 빌려 오기는 윗니·아랫니가 섞여 이가 늘어났음)
base=base0+tg;Do,_,_=fit(NEW);base=base0;Po,_,_,_=uvsplit(Do,VT1,F1);MD=(Po-P1)@X[:3]
# 케이 이는 윗니가 안 움직임(아랫니만). 자료는 윗니도 조금(중간값 0.03) 움직여 이것을 없앤다
def quiet(D):
    L=np.linalg.norm(D,axis=1);k=np.clip((L-.04)/.04,0,1);return D*(k*k*(3-2*k))[:,None]
MD=quiet(MD)
D0o=fit(TB)[0];base=base0+tg;D0o=fit(TB)[0];base=base0;P0o=uvsplit(D0o,VT0,F0)[0];chk=quiet((P0o-P0)@X[:3])
kd=np.zeros((len(KP),3));kd[m['morph']['mouth-open']['i']]=np.array(m['morph']['mouth-open']['d']).reshape(-1,3)
mv=np.abs(kd).sum(1)>1e-6;print('moving K',int(mv.sum()),'mine',int((np.abs(chk).sum(1)>1e-6).sum()),'ratio',np.round(np.linalg.lstsq(chk[mv],kd[mv],rcond=None)[0],3).tolist());cm_=np.linalg.norm(chk,axis=1);km_=np.linalg.norm(kd,axis=1);print('mine on Klow',np.round(np.percentile(cm_[mv],[10,50,90]),3),'mine on Kup',np.round(np.percentile(cm_[~mv],[10,50,90]),3),'K low',np.round(np.percentile(km_[mv],[10,50,90]),3));print('check vs Kay morph: max',round(float(np.abs(chk-kd).max()),4),'of',round(float(np.abs(kd).max()),4))
SI=np.array(m['skinIndex']).reshape(-1,4);SW=np.array(m['skinWeight']).reshape(-1,4);near=cKDTree(KP).query(NP)[1]
nz=np.where(np.abs(MD).sum(1)>1e-6)[0];nd_=MD
nm=dict(m);nm.update(pos=np.round(NP,5).tolist(),uv=np.round(UV1,5).tolist(),idx=I1,skinIndex=SI[near].flatten().tolist(),skinWeight=SW[near].flatten().tolist(),tex=TEX,
  morph={'mouth-open':{'i':nz.tolist(),'d':np.round(nd_[nz],4).flatten().tolist()}})
nm.pop('n',None)
R['meshes']=[nm if x is m else x for x in R['meshes']]
json.dump(R,open(OUT,'w'),separators=(',',':'));print('ok',len(NP),'verts, moving',len(nz))
