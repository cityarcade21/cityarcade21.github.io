# 자료실 조절값(.target)·피부·눈썹·속눈썹·손톱 미리보기용 json. python3 -I prev.py MPFB SYS hero_v2.json KHAIR clothroot items.json out
# common.json: 케이 체형 몸 전체 점(P), 몸·눈·눈썹·속눈썹·머리의 맞춤 정보(ref) → 보기 화면(view3.html)이 조절값을 더한 뒤 다시 맞춤
import sys,os,json,re,gzip,numpy as np
MPFB,SYS,CFG,KH,CR,ITEMS,OUT=sys.argv[1:8];cfg=json.load(open(CFG))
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
def mesh(Fs,T):
    key={};uv=[];idx=[];src=[]
    for f in Fs:
        ids=[]
        for vi,ti in f:
            k=(vi,ti)
            if k not in key:key[k]=len(src);src.append(vi);uv+=[round(float(x),4) for x in (T[ti] if 0<=ti<len(T) else [0,0])]
            ids.append(key[k])
        for j in range(1,len(ids)-1):idx+=[ids[0],ids[j],ids[j+1]]
    return dict(uv=uv,idx=idx,src=src)
def part(d):
    f=[x for x in os.listdir(d) if x.endswith(".mhclo")][0];head,refs,dele=mhclo(os.path.join(d,f))
    objs=[x for x in os.listdir(d) if x.endswith(".obj")];_,PVT,PF=load_obj(os.path.join(d,objs[0]))
    PF=[f for f in PF if all(c[0]<len(refs) for c in f)]
    m=mesh(PF,PVT);r=[]
    for (i,w,o) in refs:r+=i+[round(x,5) for x in w]+[round(x,5) for x in o]
    m['ref']=r;m['sc']=[[int(head[k][0]),int(head[k][1]),float(head[k][2])] if k in head else None for k in ("x_scale","y_scale","z_scale")];m['del']=sorted(dele)
    return m
def tex(d):
    imgs=[x for x in os.listdir(d) if re.search(r"\.(png|jpg|jpeg|tga)$",x,re.I) and not re.search(r"thumb|render|normal|bump|gloss|spec|displace|_ao\b",x,re.I)]
    t=None;col=None
    for x in os.listdir(d):
        if x.endswith('.mhmat'):
            for l in open(os.path.join(d,x),errors='ignore'):
                if l.startswith('diffuseTexture'):
                    b=os.path.basename(l.split(None,1)[1].strip()).lower().replace('_',' ')
                    c=[y for y in imgs if y.lower().replace('_',' ')==b]
                    if c:t=c[0]
                if l.startswith('diffuseColor'):col=[float(v) for v in l.split()[1:4]]
    return t or (imgs[0] if imgs else None),col
os.makedirs(OUT,exist_ok=True)
C=dict(P=[round(float(x),4) for x in base.flatten()],body=mesh(BF,VT),eyes=part(os.path.join(SYS,"eyes/high-poly")),brows=part(os.path.join(SYS,"eyebrows/eyebrow010")),lashes=part(os.path.join(SYS,"eyelashes/eyelashes02")),hair=part(KH))
json.dump(C,open(os.path.join(OUT,"common.json"),"w"),separators=(',',':'))
for it in json.load(open(ITEMS)):
    n=str(it['nid']);d=os.path.join(CR,n);k=it['kind']
    try:
        if k=='target':
            f=[x for x in os.listdir(d) if x.endswith('.target')][0];o={'t':[]}
            for line in open(os.path.join(d,f),errors='ignore'):
                t=line.split()
                if len(t)==4 and not line.startswith('#'):o['t']+=[int(t[0]),float(t[1]),float(t[2]),float(t[3])]
            if not o['t']:raise Exception('empty')
        elif k=='skin':
            t,col=tex(d);o={'skin':t,'col':col}
            if not t:raise Exception('no tex')
        else:
            o=part(d);o['tex'],o['col']=tex(d)
        o['kind']=k;json.dump(o,open(os.path.join(OUT,n+'.json'),'w'),separators=(',',':'));print(n,k,'ok',flush=True)
    except Exception as e:print(n,k,'ERR',e,flush=True)
