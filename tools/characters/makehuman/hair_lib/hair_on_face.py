# 얼굴 후보(face18.json 번호, midori_newface.py FACE18로 만든 게임 모델)에 자료실 머리(.mhclo)를 씌우기(2026-12-20, 헤어스타일 비교 사진용)
# python3 -I hair_on_face.py <mpfb/data> <얼굴 번호> <얼굴 모델.json> <머리 폴더(mhclo·obj·그림)> <저장.json> <저장 머리.png> [r,g,b]
#   ① 미도리 몸 값 + 그 번호 얼굴 값으로 MakeHuman 몸을 만들고 mhclo로 머리를 맞춤 ② 게임 몸(uv로 짝)과 그 몸의 차이를 가까운 머리 둘레 점에서 받아 옮김 ③ 머리 조각을 바꿔 저장(뼈는 head 하나)
#   그림 없는 머리(2895 등)는 단색. 찍기: HAIR=<저장 머리.png> node face_shot_game.js <폴더> <저장.json>
import sys,os,json,gzip,re,numpy as np
from scipy.spatial import cKDTree
from PIL import Image
MP,NO,INP,HD,OUT,OPNG=sys.argv[1:7];COL=[float(x) for x in sys.argv[7].split(',')] if len(sys.argv)>7 else [222,188,120]
D=os.path.dirname(os.path.abspath(__file__));R=D+'/../../../..'
cfg=json.load(open(R+'/tools/midori_fit/midori_targets.json'))['targets']
FACE=('head/','chin/','mouth/','eyes/','nose/','forehead/','eyebrows/','cheek/')
F_=json.load(open(D+'/../face18.json'))['list'][int(NO)-1]
t={k:v for k,v in cfg.items() if not k.startswith(FACE)}
for r in('asian','caucasian','african'):t.pop('macrodetails/%s-female-young'%r,None)
for r,v in (F_.get('race') or {'caucasian':1}).items():t['macrodetails/%s-female-young'%r]=v
for k,v in F_['t'].items():
    a,b=k.split('/')
    if a in('eyes','cheek') and not b.startswith(('l-','r-')):t[a+'/l-'+b]=v;t[a+'/r-'+b]=v
    else:t[k]=v
def load_obj(p,group=None):
    V=[];VT=[];F=[];g=None
    for line in open(p,errors="ignore"):
        if line.startswith("v "):V.append([float(x) for x in line.split()[1:4]])
        elif line.startswith("vt "):VT.append([float(x) for x in line.split()[1:3]])
        elif line.startswith("g "):g=line.split()[1] if len(line.split())>1 else None
        elif line.startswith("f "):
            if group and g!=group:continue
            F.append([[int(i)-1 if i else -1 for i in (c.split("/")+[""])[:2]] for c in line.split()[1:]])
    return np.array(V),np.array(VT) if VT else np.zeros((1,2)),F
V,VT,BF=load_obj(os.path.join(MP,'3dobjs','base.obj'),'body');base=V.copy()
for n,w in t.items():
    p=os.path.join(MP,'targets',n+'.target.gz')
    if not os.path.exists(p):continue
    idx=[];d=[]
    for line in gzip.open(p,'rt'):
        s=line.split()
        if len(s)==4 and not line.startswith('#'):idx.append(int(s[0]));d.append([float(x) for x in s[1:]])
    if idx:base[np.array(idx)]+=w*np.array(d)
# mhclo 맞춤(hairfit.py와 같음)
head={};refs=[];mode=None
for line in open([HD+'/'+x for x in os.listdir(HD) if x.endswith('.mhclo')][0],errors='ignore'):
    s=line.strip()
    if not s or s.startswith('#'):continue
    q=s.split()
    if q[0]=='verts':mode='v';continue
    if q[0] in('delete_verts','weights'):mode='x';continue
    if mode=='v' and re.match(r'^-?\d',q[0]):
        if len(q)==1:refs.append(([int(q[0])]*3,[1,0,0],[0,0,0]))
        else:refs.append(([int(x) for x in q[:3]],[float(x) for x in q[3:6]],[float(x) for x in q[6:9]]))
        continue
    if mode=='x':continue
    head[q[0]]=q[1:]
sc=[]
for ax,k in enumerate(['x_scale','y_scale','z_scale']):
    if k not in head:sc.append(1.);continue
    a,b,den=head[k];sc.append(abs(base[int(a)][ax]-base[int(b)][ax])/float(den))
sc=np.array(sc);HP=np.array([w[0]*base[r[0]]+w[1]*base[r[1]]+w[2]*base[r[2]]+np.array(o)*sc for r,w,o in refs])*.913
B1=base*.913
PV,PVT,PF=load_obj([HD+'/'+x for x in os.listdir(HD) if x.endswith('.obj')][0]);PF=[f for f in PF if all(c[0]<len(HP) for c in f)]
# 게임 몸과의 차이
d=json.load(open(INP));M={m['name']:m for m in d['meshes']};G=M['body']
GP=np.array(G['pos']).reshape(-1,3);GU=np.array(G['uv']).reshape(-1,2)
t2v={}
for f in BF:
    for vi,ti in f:t2v[ti]=vi
tis=np.array(sorted(t2v));_,k=cKDTree(VT[tis]).query(GU);vi=np.array([t2v[x] for x in tis[k]])
hm=GP[:,1]>5.6;src=B1[vi[hm]];dsp=GP[hm]-src
dd,kk=cKDTree(src).query(HP,k=12);w=1/(dd+.02)**2;w/=w.sum(1,keepdims=True)
HP=HP+(dsp[kk]*w[...,None]).sum(1)
print('머리 점',len(HP),'옮김 평균',np.round(np.abs((dsp[kk]*w[...,None]).sum(1)).mean(0),3))
key={};pos=[];uv=[];idx=[]
for f in PF:
    ids=[]
    for v_,ti in f:
        if (v_,ti) not in key:key[(v_,ti)]=len(pos);pos.append([round(float(x),5) for x in HP[v_]]);uv.append([round(float(x),4) for x in (PVT[ti] if 0<=ti<len(PVT) else [0,0])])
        ids.append(key[(v_,ti)])
    for i in range(1,len(ids)-1):idx+=[ids[0],ids[i],ids[i+1]]
h=M['hair'];hb=h['skinIndex'][0];n=len(pos)
h.update(pos=pos,uv=uv,idx=idx,skinIndex=[hb,0,0,0]*n,skinWeight=[1.,0,0,0]*n);h.pop('nrm',None);h.pop('morph',None)
json.dump(d,open(OUT,'w'))
# 그림: 가장 큰 색 그림(normal·spec 빼고)을 머리색으로 칠함
ims=sorted([x for x in os.listdir(HD) if x.lower().endswith(('.png','.jpg')) and not re.search(r'norm|nrm|spec|bump',x.lower())],key=lambda x:-os.path.getsize(HD+'/'+x))
if ims:
    im=Image.open(HD+'/'+ims[0]).convert('RGBA');im.thumbnail((1024,1024));b=np.asarray(im).astype(float);l=b[...,:3].mean(2)/255.;m=b[...,3]>40
    if m.sum()<10:m=np.ones_like(m)
    lo,hi=np.percentile(l[m],5),np.percentile(l[m],95);l=np.clip((l-lo)/(hi-lo+1e-6),0,1)
    b[...,:3]=np.clip((.55+.6*l)[...,None]*np.array(COL),0,255);Image.fromarray(b.astype(np.uint8),'RGBA').save(OPNG)
else:
    Image.new('RGBA',(64,64),tuple(int(x) for x in COL)+(255,)).save(OPNG)
