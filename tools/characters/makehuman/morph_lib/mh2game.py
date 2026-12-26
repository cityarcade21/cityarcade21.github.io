# 조절값(T…)·피부(S…)를 Room1009 게임 파일로(2026-12-14 자산4). python3 -I mh2game.py MPFB hero_v2.json base.json <받은 폴더 cloth> <morph_labels.txt> <skin_labels.txt> <outdir>
# T…: outdir/mhm/T001.json {body:[게임 몸 점, dx,dy,dz, nx,ny,nz]×n, parts:{brows:[점,dx,dy,dz]×n,…}}
# S…: 피부 → mhs/S001.jpg(몸 그림), 눈썹·속눈썹·손톱 → mhs/S001.json(옷과 같은 모양 파일, cloth_lib/mh2outfit.py로 만듦)
import sys,os,json,gzip,re,subprocess,numpy as np
from scipy.spatial import cKDTree
from PIL import Image
MP,CFG,BJ,CR,ML,SL,OUT=sys.argv[1:8];SC=.913;SYS=os.environ['SYS']
cfg=json.load(open(CFG))
def load_obj(p,group=None):
    V=[];VT=[];F=[];g=None
    for line in open(p,errors="ignore"):
        if line.startswith("v "):V.append([float(x) for x in line.split()[1:4]])
        elif line.startswith("vt "):VT.append([float(x) for x in line.split()[1:3]])
        elif line.startswith("g "):g=line.split()[1] if len(line.split())>1 else None
        elif line.startswith("f "):
            if group and g!=group:continue
            F.append([[int(i)-1 if i else -1 for i in (c.split("/")+[""])[:2]] for c in line.split()[1:]])
    return np.array(V),np.array(VT),F
V,VT,_=load_obj(MP+'/3dobjs/base.obj');_,_,BF=load_obj(MP+'/3dobjs/base.obj','body')
B=json.load(open(BJ));G={m['name']:m for m in B['meshes']};GB=G['body']
GP=np.array(GB['pos']);GU=np.array(GB['uv']);GI=np.array(GB['idx']).reshape(-1,3);GN0=np.array(GB['n']).reshape(-1,3)
# 게임 몸 점 ↔ MH 점: uv가 같은 짝
pu=[];pv=[]
for f in BF:
    for vi,ti in f:pu.append(VT[ti]);pv.append(vi)
d,k=cKDTree(np.array(pu)).query(GU);g2m=np.array(pv)[k];print('uv match max',d.max(),'>1e-3:',(d>1e-3).sum())
# 같은 자리 점 묶기(법선용)
_,wid=np.unique(np.round(GP,4),axis=0,return_inverse=True);wid=wid.ravel()
def vnorm(P):
    fn=np.cross(P[GI[:,1]]-P[GI[:,0]],P[GI[:,2]]-P[GI[:,0]]);acc=np.zeros((wid.max()+1,3))
    for j in range(3):np.add.at(acc,wid[GI[:,j]],fn)
    n=acc[wid];return n/(np.linalg.norm(n,axis=1,keepdims=True)+1e-12)
N0=vnorm(GP)
# 다른 조각: 가까운 몸 점 6개의 이동을 섞음(눈알은 좌우 한 덩어리로)
gt=cKDTree(GP);NB={}
for n,m in G.items():
    if n in('body','slippers'):continue
    P=np.array(m['pos']);dd,ii=gt.query(P,6);w=1/(dd+1e-3);w/=w.sum(1,keepdims=True);NB[n]=(P,ii,w)
def mhrefs(d):
    f=[x for x in os.listdir(d) if x.endswith('.mhclo')][0];head={};R=[];mode=None
    for line in open(f'{d}/{f}',errors='ignore'):
        t=line.split()
        if not t or t[0].startswith('#'):continue
        if t[0] in('verts','delete_verts','weights'):mode=t[0];continue
        if mode=='verts' and re.match(r'^-?\d',t[0]):R.append([int(t[0])]*3+[1,0,0,0,0,0] if len(t)==1 else [int(x) for x in t[:3]]+[float(x) for x in t[3:9]]);continue
        if mode is None:head[t[0]]=t[1:]
    return np.array(R),[[int(head[k][0]),int(head[k][1]),float(head[k][2])] if k in head else None for k in ('x_scale','y_scale','z_scale')]
def fitp(R,sc,P):
    s=np.array([abs(P[a[0]][i]-P[a[1]][i])/a[2] if a else 1 for i,a in enumerate(sc)]);I=R[:,:3].astype(int)
    return R[:,3:4]*P[I[:,0]]+R[:,4:5]*P[I[:,1]]+R[:,5:6]*P[I[:,2]]+R[:,6:9]*s
base=V.copy()
for n,w in cfg['targets'].items():
    for line in gzip.open(MP+'/targets/'+n+'.target.gz','rt'):
        t=line.split()
        if len(t)==4 and not line.startswith('#'):base[int(t[0])]+=w*np.array([float(x) for x in t[1:]])
FP={}
for n,d in [('eyes','eyes/high-poly'),('brows','eyebrows/eyebrow010'),('lashes','eyelashes/eyelashes02'),('teeth','teeth/teeth_base'),('tongue','tongue/tongue01'),('hair',os.environ['KHAIR'])]:
    R,sc=mhrefs(os.path.join(SYS,d));O=fitp(R,sc,base);_,j=cKDTree(O*SC).query(np.array(G[n]['pos']));FP[n]=(R,sc,O,j)
def target(p):
    I=[];D=[]
    for line in open(p,errors='ignore'):
        t=line.split()
        if len(t)==4 and not line.startswith('#'):I.append(int(t[0]));D.append([float(x) for x in t[1:]])
    d=np.zeros((len(V),3));d[np.array(I)]=np.array(D);return d
os.makedirs(OUT+'/mhm',exist_ok=True);os.makedirs(OUT+'/mhs',exist_ok=True)
MLAB=[l.split(' | ')[0].split() for l in open(ML).read().strip().split('\n')]
for lab,nid,kind,*_ in MLAB:
    d=[x for x in os.listdir(f'{CR}/{nid}') if x.endswith('.target')]
    if not d:print(lab,'no target');continue
    TM=target(f'{CR}/{nid}/{d[0]}');D=TM[g2m]*SC
    ch=np.where(np.abs(D).max(1)>1e-5)[0]
    if not len(ch):print(lab,'empty');continue
    P1=GP+D;N1=vnorm(P1);NN=GN0+(N1-N0);NN/=np.linalg.norm(NN,axis=1,keepdims=True)+1e-12
    # 법선은 바뀐 점과 그 이웃까지
    near=set(ch.tolist());fm=np.isin(GI,ch).any(1);near.update(GI[fm].ravel().tolist());near=np.array(sorted(near))
    body=[]
    for i in near:
        dx=D[i] if i in set(ch) else np.zeros(3)
        body+=[int(i)]+[round(float(x),4) for x in dx]+[round(float(x),3) for x in NN[i]]
    parts={}
    for n,(P,ii,w) in NB.items():
        if n in FP:R,sc,O,j=FP[n];dp=((fitp(R,sc,base+TM)-O)*SC)[j]
        else:dp=(D[ii]*w[:,:,None]).sum(1)
        c=np.where(np.abs(dp).max(1)>1e-4)[0]
        if len(c):parts[n]=[x for i in c for x in [int(i)]+[round(float(v),4) for v in dp[i]]]
    json.dump(dict(body=body,parts=parts),open(f'{OUT}/mhm/{lab}.json','w'),separators=(',',':'))
print('morph done',len(MLAB),flush=True)
if os.environ.get('ONLYMORPH'):sys.exit()
SLAB=[l.split(' | ')[0].split() for l in open(SL).read().strip().split('\n')]
other={}
for lab,nid,kind,*_ in SLAB:
    if kind=='skin':
        d=f'{CR}/{nid}';t=json.load(open(os.environ['PREV']+f'/{nid}.json'))['skin']
        im=Image.open(f'{d}/{t}').convert('RGB').resize((1024,1024),Image.LANCZOS);im.save(f'{OUT}/mhs/{lab}.jpg',quality=85)
    else:other[nid]=(lab,kind)
print('skin done',flush=True)
# 눈썹·속눈썹·손톱: 옷 변환기로 만들고 이름을 라벨로
tmp=OUT+'/_tmp';os.makedirs(tmp,exist_ok=True);src=tmp+'/src';os.makedirs(src,exist_ok=True)
for nid in other:
    if not os.path.exists(f'{src}/{nid}'):os.symlink(os.path.abspath(f'{CR}/{nid}'),f'{src}/{nid}')
env=dict(os.environ,MIN='0.004')
subprocess.run(['python3','-I',os.path.join(os.path.dirname(os.path.abspath(__file__)),'../cloth_lib/mh2outfit.py'),MP,CFG,BJ,src,tmp],env=env,check=True)
for nid,(lab,kind) in other.items():
    j=json.load(open(f'{tmp}/{nid}.json'));m=j['meshes'][0];t=m['tex'];ext=t.split('.')[-1]
    os.replace(f'{tmp}/{t}',f'{OUT}/mhs/{lab}.{ext}');m['tex']=f'{lab}.{ext}';m['name']=kind;m['order']=2;m['alpha']=True
    json.dump(dict(kind=kind,mesh=m),open(f'{OUT}/mhs/{lab}.json','w'),separators=(',',':'))
import shutil;shutil.rmtree(tmp);print('all done')
