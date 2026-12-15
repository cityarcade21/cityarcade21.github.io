# 자료실 머리(.mhclo)를 케이 몸(hero_v2 체형)에 맞춰 보기용 json으로. python3 -I hairfit.py MPFB SYS cfg.json hairroot outdir
import sys,os,json,re,gzip,numpy as np
MPFB,SYS,CFG,HR,OUT=sys.argv[1:6];cfg=json.load(open(CFG))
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
def target(n):
    idx=[];d=[]
    for line in gzip.open(os.path.join(MPFB,"targets",n+".target.gz"),"rt"):
        t=line.split()
        if len(t)==4 and not line.startswith("#"):idx.append(int(t[0]));d.append([float(x) for x in t[1:]])
    return np.array(idx,dtype=int),np.array(d)
V,VT,F=load_obj(os.path.join(MPFB,"3dobjs","base.obj"));_,_,BF=load_obj(os.path.join(MPFB,"3dobjs","base.obj"),"body")
base=V.copy()
for n,w in cfg["targets"].items():
    i,d=target(n)
    if len(i):base[i]+=w*d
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
def fit(d,pref=None):
    f=[x for x in os.listdir(d) if x.endswith(".mhclo")][0];head,refs,dele=mhclo(os.path.join(d,f))
    objs=[x for x in os.listdir(d) if x.endswith(".obj")]
    PV,PVT,PF=load_obj(os.path.join(d,objs[0]))
    sc=[]
    for ax,k in enumerate(["x_scale","y_scale","z_scale"]):
        if k not in head:sc.append(1.0);continue
        a,b,den=head[k];sc.append(abs(base[int(a)][ax]-base[int(b)][ax])/float(den))
    sc=np.array(sc);out=np.zeros((len(refs),3))
    for n,(r,w,o) in enumerate(refs):out[n]=w[0]*base[r[0]]+w[1]*base[r[1]]+w[2]*base[r[2]]+np.array(o)*sc
    PF=[f for f in PF if all(c[0]<len(out) for c in f)]
    m=mesh(out,PVT,PF);m['del']=sorted(dele);return m
def mesh(P,T,Fs,keep=None):
    key={};pos=[];uv=[];idx=[];src=[]
    for f in Fs:
        if keep is not None and not all(keep[c[0]] for c in f):continue
        ids=[]
        for vi,ti in f:
            k=(vi,ti)
            if k not in key:key[k]=len(pos)//3;src.append(vi);pos+= [round(x,4) for x in P[vi]];uv+=[round(x,4) for x in (T[ti] if ti>=0 and ti<len(T) else [0,0])]
            ids.append(key[k])
        for j in range(1,len(ids)-1):idx+=[ids[0],ids[j],ids[j+1]]
    return dict(pos=pos,uv=uv,idx=idx,src=src)
os.makedirs(OUT,exist_ok=True)
FULL=os.environ.get('FULL')
keep=None if FULL else base[:,1]>3.0   # 어깨 위
common=dict(body=mesh(base,VT,BF,keep),eyes=fit(os.path.join(SYS,"eyes/high-poly")),brows=fit(os.path.join(SYS,"eyebrows/eyebrow010")),lashes=fit(os.path.join(SYS,"eyelashes/eyelashes02")))
if FULL:common['hair']=fit(os.environ['KHAIR'])
json.dump(common,open(os.path.join(OUT,"common.json"),"w"))
for n in sorted(os.listdir(HR),key=int):
    d=os.path.join(HR,n)
    try:
        m=fit(d)
        imgs=[x for x in os.listdir(d) if re.search(r"\.(png|jpg|jpeg|tga)$",x,re.I) and not re.search(r"thumb|render|normal|bump|gloss|spec|ao\b",x,re.I)]
        mat=[x for x in os.listdir(d) if x.endswith(".mhmat")]
        tex=None
        if mat:
            for line in open(os.path.join(d,mat[0]),errors="ignore"):
                if line.startswith("diffuseTexture"):
                    b=os.path.basename(line.split(None,1)[1].strip())
                    c=[x for x in imgs if x.lower().replace('_',' ')==b.lower().replace('_',' ')]
                    if c:tex=c[0]
        if not tex and imgs:tex=imgs[0]
        m['tex']=tex;json.dump(m,open(os.path.join(OUT,n+".json"),"w"));print(n,len(m['pos'])//3,tex)
    except Exception as e:print(n,"ERR",e)
