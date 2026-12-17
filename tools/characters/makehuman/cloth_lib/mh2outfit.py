# 자료실 옷(.mhclo) → Room1009 옷 모양 파일(outfits/mh/<번호>.json). python3 -I mh2outfit.py MPFB cfg.json base.json clothroot outdir [번호...]
import sys,os,json,re,gzip,numpy as np
from scipy.spatial import cKDTree
from PIL import Image
MPFB,CFG,BASEJ,CR,OUT=sys.argv[1:6];ONLY=set(sys.argv[6:])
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
    return np.array(V),np.array(VT) if VT else np.zeros((1,2)),F
V,VT,_=load_obj(os.path.join(MPFB,"3dobjs","base.obj"));_,_,BF=load_obj(os.path.join(MPFB,"3dobjs","base.obj"),"body")
base=V.copy()
for n,w in cfg["targets"].items():
    idx=[];d=[]
    for line in gzip.open(os.path.join(MPFB,"targets",n+".target.gz"),"rt"):
        t=line.split()
        if len(t)==4 and not line.startswith("#"):idx.append(int(t[0]));d.append([float(x) for x in t[1:]])
    if idx:base[np.array(idx)]+=w*np.array(d)
base*=float(os.environ.get("SC",.913))
# 몸 점의 uv(첫 쓰임)
bodyv=sorted({c[0] for f in BF for c in f});muv=np.zeros((len(base),2))
for f in BF:
    for vi,ti in f:muv[vi]=VT[ti]
B=json.load(open(BASEJ));G=[m for m in B['meshes'] if m['name']=='body'][0]
GP=np.array(G['pos']);GU=np.array(G['uv']);GI=np.array(G['idx']).reshape(-1,3);GSI=np.array(G['skinIndex']).reshape(len(GP),-1);GSW=np.array(G['skinWeight']).reshape(len(GP),-1)
# 게임 몸 법선
GN=np.zeros_like(GP)
for a,b,c in GI:fn=np.cross(GP[b]-GP[a],GP[c]-GP[a]);GN[a]+=fn;GN[b]+=fn;GN[c]+=fn
GN/=np.linalg.norm(GN,axis=1,keepdims=True)+1e-9
# uv로 MH 몸 점 → 게임 몸 자리
cen=GU[GI].mean(1);tr=cKDTree(cen)
def bary(p,a,b,c):
    v0,v1,v2=b-a,c-a,p-a;d00=v0@v0;d01=v0@v1;d11=v1@v1;d20=v2@v0;d21=v2@v1;den=d00*d11-d01*d01
    if abs(den)<1e-14:return None
    v=(d11*d20-d01*d21)/den;w=(d00*d21-d01*d20)/den;return np.array([1-v-w,v,w])
D=np.full((len(base),3),np.nan)
for vi in bodyv:
    _,ks=tr.query(muv[vi],8);best=None
    for k in ks:
        l=bary(muv[vi],*GU[GI[k]])
        if l is None:continue
        e=-min(l.min(),0)
        if best is None or e<best[0]:best=(e,k,l)
    e,k,l=best;l=np.clip(l,0,None);l/=l.sum();gp=l@GP[GI[k]]
    if np.linalg.norm(gp-base[vi])<1.2:D[vi]=gp-base[vi]
ok=~np.isnan(D[:,0]);kt=cKDTree(base[ok]);okI=np.where(ok)[0]
_,nn=kt.query(base[~ok]);D[~ok]=D[okI[nn]]   # 도우미 점·못 찾은 점은 가까운 몸 점의 이동을 씀
gb=base+D
print('uv map ok',ok[bodyv].mean())
gtree=cKDTree(GP);mtree=cKDTree(gb[bodyv]);bodyv=np.array(bodyv)
def mhclo(p):
    head={};refs=[];mode=None;dele=set()
    for line in open(p,errors="ignore"):
        s=line.strip()
        if not s or s.startswith("#"):continue
        t=s.split()
        if t[0]=="verts":mode="v";continue
        if t[0]=="delete_verts":mode="x";continue
        if t[0]=="weights":mode="w";continue
        if mode=="v" and re.match(r"^-?\d",t[0]):
            if len(t)==1:refs.append(([int(t[0])]*3,[1,0,0],[0,0,0]))
            else:refs.append(([int(x) for x in t[:3]],[float(x) for x in t[3:6]],[float(x) for x in t[6:9]]))
            continue
        if mode=="x" and re.match(r"^-?\d",t[0]):
            k=0
            while k<len(t):
                if k+2<len(t) and t[k+1]=="-":dele.update(range(int(t[k]),int(t[k+2])+1));k+=3
                else:
                    try:dele.add(int(t[k]))
                    except:pass
                    k+=1
            continue
        if mode=="w":continue
        head[t[0]]=t[1:]
    return head,refs,dele
def ranges(fs):
    r=[];fs=sorted(fs);i=0
    while i<len(fs):
        j=i
        while j+1<len(fs) and fs[j+1]==fs[j]+1:j+=1
        r+=[int(fs[i]),int(j-i+1)];i=j+1
    return r
MHW=None
if os.environ.get('WREF','1')!='0':   # 2026-12-17 어려운 일 28: 뼈 무게를 MakeHuman 원래 무게(rigs/standard/weights.game_engine.json, 도우미 점 포함)에서
    _w=json.load(open(os.path.join(MPFB,'rigs','standard','weights.game_engine.json')))['weights'];_bn=[x['name'] for x in B['bones']];MHW=np.zeros((len(base),len(_bn)))
    for _k,_l in _w.items():
        if _k in _bn:
            for _v,_x in _l:
                if _v<len(base):MHW[_v,_bn.index(_k)]=_x
os.makedirs(OUT,exist_ok=True);LIST=[]
MIN=float(os.environ.get('MIN',.03))
for n in sorted(os.listdir(CR),key=int):
    if ONLY and n not in ONLY:continue
    d=os.path.join(CR,n)
    try:
        f=[x for x in os.listdir(d) if x.endswith(".mhclo")][0];head,refs,dele=mhclo(os.path.join(d,f))
        objs=[x for x in os.listdir(d) if x.endswith(".obj")];PV,PVT,PF=load_obj(os.path.join(d,objs[0]))
        if not refs:raise Exception('no verts')
        sc=[]
        for ax,k in enumerate(["x_scale","y_scale","z_scale"]):
            if k not in head:sc.append(1.0);continue
            a,b,den=head[k];sc.append(abs(gb[int(a)][ax]-gb[int(b)][ax])/float(den))
        sc=np.array(sc);out=np.zeros((len(refs),3))
        for i,(r,w,o) in enumerate(refs):out[i]=w[0]*gb[r[0]]+w[1]*gb[r[1]]+w[2]*gb[r[2]]+np.array(o)*sc
        PF=[f for f in PF if all(c[0]<len(out) for c in f)]
        # 살 밖으로 MIN 이상 띄움 + 가장 가까운 몸 점의 뼈 무게
        dist,gi=gtree.query(out,4)
        for i in range(len(out)):
            g=gi[i][0];sd=(out[i]-GP[g])@GN[g]
            if dist[i][0]<0.6 and sd<MIN:out[i]+=(MIN-sd)*GN[g]
        # uv 나눠 메시로
        key={};pos=[];uv=[];idx=[];src=[]
        for f in PF:
            ids=[]
            for vi,ti in f:
                k=(vi,ti)
                if k not in key:key[k]=len(pos);pos.append([round(float(x),4) for x in out[vi]]);t=PVT[ti] if 0<=ti<len(PVT) else [0,0];uv.append([round(float(t[0]),4),round(float(t[1]),4)]);src.append(vi)
                ids.append(key[k])
            for j in range(1,len(ids)-1):idx+=[ids[0],ids[j],ids[j+1]]
        src=np.array(src);NB=len(B['bones'])
        # 뼈 무게: 가까운 몸 점 4개를 거리로 섞고, 몸에서 떨어진 천(치마 등)은 천 이웃끼리 고르게 편다(치마깨짐개선)
        W=np.zeros((len(out),NB))
        for i in range(len(out)):
            ww=1/(dist[i]+1e-3)
            for j in range(4):
                for q in range(GSI.shape[1]):W[i,GSI[gi[i][j],q]]+=ww[j]*GSW[gi[i][j],q]
        W/=W.sum(1,keepdims=True)+1e-9
        if MHW is not None:   # WREF: 자료실 원래 방식 — 옷 점이 묶인 몸 점 3개(mhclo)의 MakeHuman 뼈 무게를 그대로 섞음(가까운 점 어림은 좌우 다리·팔과 몸통이 섞임)
            W3=np.zeros_like(W)
            for i,(r,w,o) in enumerate(refs):
                for k in range(3):
                    if w[k]>0 and r[k]<len(MHW):W3[i]+=w[k]*MHW[r[k]]
            s3=W3.sum(1);g3=s3>.5;W[g3]=W3[g3]/s3[g3,None]
        nb=[set() for _ in range(len(out))]
        for f in PF:
            vs=[c[0] for c in f]
            for k in range(len(vs)):nb[vs[k]].add(vs[k-1]);nb[vs[k-1]].add(vs[k])
        far=np.clip((dist[:,0]-.08)/.25,0,1)
        if MHW is not None:far[g3]=0
        if far.max()>0:
            for it in range(int(os.environ.get('WIT',30))):
                W2=W.copy()
                for i in np.where(far>0)[0]:
                    if nb[i]:W2[i]=W[i]*(1-far[i]*.8)+np.mean(W[list(nb[i])],0)*far[i]*.8
                W=W2
        SI=[];SW=[]
        for vi in src:
            o=np.argsort(-W[vi])[:4];w=W[vi][o];w=w/w.sum();SI+=o.tolist();SW+=[round(float(x),3) for x in w]
        # 숨김: 게임 몸 점 → 가장 가까운 MH 몸 점이 delete면 숨김, 삼각형 세 점 모두면 숨김
        _,mi=mtree.query(GP);hv=np.isin(bodyv[mi],np.array(sorted(dele)) if dele else np.array([-1]))
        hf=np.where(hv[GI].all(1))[0]
        # 그림
        imgs=[x for x in os.listdir(d) if re.search(r"\.(png|jpg|jpeg|tga|bmp)$",x,re.I) and not re.search(r"thumb|render|normal|bump|gloss|spec|_ss\b",x,re.I)]
        tex=None;col=None
        for x in os.listdir(d):
            if x.endswith('.mhmat'):
                for l in open(os.path.join(d,x),errors='ignore'):
                    if l.startswith('diffuseTexture'):
                        b=os.path.basename(l.split(None,1)[1].strip()).lower().replace('_',' ')
                        c=[y for y in imgs if y.lower().replace('_',' ')==b]
                        if c:tex=c[0]
                    if l.startswith('diffuseColor'):col=[float(v) for v in l.split()[1:4]]
        if not tex and imgs:tex=imgs[0]
        m=dict(name='mh'+n,pos=pos,uv=uv,idx=idx,skinIndex=SI,skinWeight=SW,order=1,double=True,rough=.8)
        tn=None
        if tex:
            im=Image.open(os.path.join(d,tex));im.thumbnail((1024,1024))
            al=im.mode in('RGBA','LA','P') and im.convert('RGBA').getextrema()[3][0]<250
            if al:im=im.convert('RGBA');tn=f'mh{n}.png';im.save(os.path.join(OUT,tn),optimize=True);m['alpha']=True;m['order']=2
            else:im=im.convert('RGB');tn=f'mh{n}.jpg';im.save(os.path.join(OUT,tn),quality=82)
        else:
            c=np.clip(np.array(col or [.6,.6,.6]),0,1);im=Image.new('RGB',(4,4),tuple(int(x*255) for x in c));tn=f'mh{n}.jpg';im.save(os.path.join(OUT,tn))
        m['tex']=tn
        json.dump(dict(shape='mh/'+n,meshes=[m],hide=ranges(hf)),open(os.path.join(OUT,n+'.json'),'w'),separators=(',',':'))
        print(n,len(pos),len(idx)//3,'hide',len(hf),tn,flush=True)
    except Exception as e:print(n,'ERR',e,flush=True)
