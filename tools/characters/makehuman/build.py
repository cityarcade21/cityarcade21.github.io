import sys, os, gzip, json, re, shutil
import numpy as np
from PIL import Image, ImageOps, ImageFilter
MPFB, SYS, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
cfg = json.load(open(sys.argv[4]))

def load_obj(p, group=None):
    V=[];VT=[];F=[];g=None
    for line in open(p, errors="ignore"):
        if line.startswith("v "): V.append([float(x) for x in line.split()[1:4]])
        elif line.startswith("vt "): VT.append([float(x) for x in line.split()[1:3]])
        elif line.startswith("g "): g=line.split()[1]
        elif line.startswith("f "):
            if group and g!=group: continue
            F.append([[int(i)-1 if i else -1 for i in (c.split("/")+[""])[:2]] for c in line.split()[1:]])
    return np.array(V),np.array(VT),F

def target(name):
    p=os.path.join(MPFB,"targets",name+".target.gz")
    idx=[];d=[]
    for line in gzip.open(p,"rt"):
        t=line.split()
        if len(t)==4 and not line.startswith("#"): idx.append(int(t[0])); d.append([float(x) for x in t[1:]])
    return np.array(idx),np.array(d)

V,VT,F=load_obj(os.path.join(MPFB,"3dobjs","base.obj"))
_,_,BF=load_obj(os.path.join(MPFB,"3dobjs","base.obj"),"body")
base=V.copy()
for name,w in cfg["targets"].items():
    i,d=target(name)
    if len(i): base[i]+=w*d
    else: print("empty",name)

def mhclo(p):
    head={};refs=[];dele=set();mode=None
    for line in open(p,errors="ignore"):
        s=line.strip()
        if not s or s.startswith("#"): continue
        t=s.split()
        if t[0]=="verts": mode="v"; continue
        if t[0]=="delete_verts": mode="d"; continue
        if re.match(r"^-?\d",t[0]) and mode=="v":
            if len(t)==1: refs.append(([int(t[0])]*3,[1,0,0],[0,0,0]))
            else: refs.append(([int(x) for x in t[:3]],[float(x) for x in t[3:6]],[float(x) for x in t[6:9]]))
            continue
        if mode=="d" and re.match(r"^\d",t[0]):
            k=0
            while k<len(t):
                if k+2<len(t) and t[k+1]=="-": dele.update(range(int(t[k]),int(t[k+2])+1)); k+=3
                else: dele.add(int(t[k])); k+=1
            continue
        head[t[0]]=t[1:]
    return head,refs,dele

meshes=[]; deleted=set()
SRC=[]
def uvsplit(Vp,VTp,Fp,skip=set()):
    key={};pos=[];uv=[];idx=[];SRC.clear()
    for f in Fp:
        if any(c[0] in skip for c in f): continue
        ids=[]
        for vi,ti in f:
            k=(vi,ti)
            if k not in key: key[k]=len(pos); pos.append(Vp[vi].tolist()); uv.append(VTp[ti].tolist() if ti>=0 else [0,0]); SRC.append(vi)
            ids.append(key[k])
        for j in range(1,len(ids)-1): idx+= [ids[0],ids[j],ids[j+1]]
    return pos,uv,idx

def tex(src,name,proc=None):
    im=Image.open(src)
    if proc: im=proc(im)
    im.thumbnail((1024,1024)); fn=name+(".png" if im.mode=="RGBA" else ".jpg")
    im.save(os.path.join(OUT,fn)); return fn

hidden=set()  # skin hidden under tight clothes (kept apart so a later no_delete part cannot bring it back)
for part in cfg["parts"]:
    d=os.path.join(SYS,part["dir"]); f=[x for x in os.listdir(d) if x.endswith(".mhclo")][0]
    head,refs,dele=mhclo(os.path.join(d,f))
    if "cut_y" in part: dele={v for v in dele if base[v][1]<part["cut_y"]-part.get("overlap",0.15)}
    deleted|=dele
    of=os.path.join(d,head["obj_file"][0])
    if not os.path.exists(of): of=os.path.join(d,[x for x in os.listdir(d) if x.endswith(".obj")][0])
    PV,PVT,PF=load_obj(of)
    sc=[]
    for ax,key in enumerate(["x_scale","y_scale","z_scale"]):
        if key not in head: sc.append(1.0); continue   # 2026-12-11: 배율 줄이 없는 옛 맞춤 파일(Elvs 머리 등)은 1배
        a,b,den=head[key]; sc.append(abs(base[int(a)][ax]-base[int(b)][ax])/float(den))
    sc=np.array(sc); out=np.zeros((len(refs),3)); print(part["name"],len(refs),len(PV),len(dele))
    for n,(r,w,o) in enumerate(refs): out[n]=w[0]*base[r[0]]+w[1]*base[r[1]]+w[2]*base[r[2]]+np.array(o)*sc
    out+=np.array(part.get("push",[0,0,0]))
    if "cut_y" in part: PF=[f for f in PF if min(out[c[0]][1] for c in f)<part["cut_y"]]
    if "uv_keep" in part:   # keep faces whose UV centre is inside one of the boxes [u0,u1,v0,v1]
        def inbox(f):
            u=sum(PVT[c[1]][0] for c in f)/len(f); v=sum(PVT[c[1]][1] for c in f)/len(f)
            return any(b[0]<=u<=b[1] and b[2]<=v<=b[3] for b in part["uv_keep"])
        PF=[f for f in PF if inbox(f)]
    if "keep_below_y" in part:
        PF=[f for f in PF if min(out[c[0]][1] for c in f)<part["keep_below_y"]]
        for v in {c[0] for f in PF for c in f}: out[v][1]=min(out[v][1],part["keep_below_y"])
    if "keep_above_y" in part:   # e.g. cut leggings into shorts
        PF=[f for f in PF if max(out[c[0]][1] for c in f)>part["keep_above_y"]]
        for v in {c[0] for f in PF for c in f}: out[v][1]=max(out[v][1],part["keep_above_y"])   # straight hem
    if "shorts_only" in part:
        def isshorts(f):
            u=sum(PVT[c[1]][0] for c in f)/len(f); v=sum(PVT[c[1]][1] for c in f)/len(f)
            return v<0.58 and not (u>0.72 and 0.10<v<0.44)
        PF=[f for f in PF if isshorts(f)]
        top=max(out[c[0]][1] for f in PF for c in f)
        deleted-= {v for v in dele if base[v][1]>top-0.35}
    if part.get("no_delete"): deleted-=dele
    if "hide_under" in part:   # hide body skin fully covered by tight clothing (keeps a margin at the edges)
        hu=part["hide_under"]; u0,u1,v0,v1=hu["uv"]
        fs=[f for f in PF if all(u0<=PVT[c[1]][0]<=u1 and v0<=PVT[c[1]][1]<=v1 for c in f)]
        ys=[out[c[0]][1] for f in fs for c in f]; lo,hi=min(ys)+hu["margin"],max(ys)-hu["margin"]
        cv=np.array([out[c[0]] for f in fs for c in f]); m=hu["margin"]
        cand=[v for v in range(len(base)) if lo<base[v][1]<hi]
        hid=set()
        for v in cand:
            p=base[v]; d=np.sum((cv-p)**2,1)
            if d.min()>hu.get("dist",0.3)**2: continue
            if hu.get("local"):   # low-rise waist: also stay below the cloth edge right at this spot
                near=cv[np.sum((cv[:,[0,2]]-p[[0,2]])**2,1)<0.6**2]
                if not len(near) or p[1]>near[:,1].max()-m: continue
            hid.add(v)
        hidden|=hid; print("hide",len(hid),"body verts between",round(lo,2),round(hi,2))
    if part.get("inflate"):
        nrm=np.zeros_like(out)
        for f in PF:
            a,b,c=out[f[0][0]],out[f[1][0]],out[f[2][0]]; fn=np.cross(b-a,c-a)
            for cc in f: nrm[cc[0]]+=fn
        nrm/=np.linalg.norm(nrm,axis=1,keepdims=True)+1e-9
        out=out+nrm*part["inflate"]
    if "relax" in part:   # looser fit: smooth the cloth like fabric hanging over the body, never inside the skin
        rx=part["relax"]; nv=len(out)
        bvs=np.array(sorted({c[0] for f in BF for c in f}))
        VN=np.zeros_like(base)
        for f in BF:
            g=[c[0] for c in f]
            for k in range(len(g)):
                a,c,d=base[g[k]],base[g[(k+1)%len(g)]],base[g[k-1]]; VN[g[k]]+=np.cross(c-a,d-a)
        VN/=np.linalg.norm(VN,axis=1,keepdims=True)+1e-9
        nb=[set() for _ in range(nv)]; ec={}
        for f in PF:
            vs=[c[0] for c in f]
            for k in range(len(vs)):
                a,b2=vs[k],vs[(k+1)%len(vs)]; nb[a].add(b2); nb[b2].add(a); e=(min(a,b2),max(a,b2)); ec[e]=ec.get(e,0)+1
        edge={v for e,n in ec.items() if n==1 for v in e}   # hems, neck, sleeve ends stay put
        used_v=sorted({c[0] for f in PF for c in f}); mov=[v for v in used_v if v not in edge and nb[v]]
        BP=base[bvs]; BN=VN[bvs]
        for it in range(rx["iter"]):
            new=out.copy()
            for v in mov: new[v]=out[v]*0.5+np.mean([out[u] for u in nb[v]],0)*0.5
            out=new
            if it%4==3 or it==rx["iter"]-1:
                for v in mov:
                    d=np.sum((BP-out[v])**2,1); k=np.argsort(d)[:4]
                    for q in k:
                        sd=np.dot(out[v]-BP[q],BN[q])
                        if sd<rx["min_off"]: out[v]=out[v]+(rx["min_off"]-sd)*BN[q]
    pos,uv,idx=uvsplit(out,PVT,PF)
    srcref=[[refs[v][0],refs[v][1]] for v in SRC]
    meshes.append(dict(src=srcref,name=part["name"],pos=pos,uv=uv,idx=idx,tex=part["tex"],alpha=part.get("alpha",False),order=part.get("order",0)))

pos,uv,idx=uvsplit(base,VT,BF,deleted|hidden)
meshes.insert(0,dict(src=[[[v,v,v],[1,0,0]] for v in SRC],name="body",pos=pos,uv=uv,idx=idx,tex="skin.jpg",alpha=False,order=0))
json.dump(meshes,open(os.path.join(OUT,"model.json"),"w"))
np.save(os.path.join(OUT,"base.npy"),base)
print("verts",sum(len(m["pos"]) for m in meshes),"tris",sum(len(m["idx"])//3 for m in meshes))
