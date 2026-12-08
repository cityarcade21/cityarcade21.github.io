# Add MakeHuman facial "expression units" (CC0 morph targets) to a rigged model as sparse morphs.
import sys,json,gzip,os,numpy as np
MPFB,OUT,static,src,dst=sys.argv[1:6]
U=os.path.join(MPFB,"targets/expression/units/caucasian")
b=np.load(os.path.join(OUT,"base.npy")); N=len(b)
st=json.load(open(static)); st=st if isinstance(st,list) else st["meshes"]; S={m["name"]:m["src"] for m in st}
R=json.load(open(src))
def load(f):
    d=np.zeros((N,3))
    for l in gzip.open(f,"rt"):
        if l.startswith("#") or not l.strip(): continue
        p=l.split(); d[int(p[0])]=[float(x) for x in p[1:4]]
    return d
names=sorted(f[:-10] for f in os.listdir(U) if f.endswith(".target.gz"))
for n in names:
    d=load(os.path.join(U,n+".target.gz"))
    for m in R["meshes"]:
        if m["name"] not in ("body","brows","lashes","teeth","tongue"): continue
        P=np.array(m["pos"])
        # body vertices and the eyebrow/eyelash proxies all follow their MakeHuman reference vertices
        # (the expression targets also move the hidden helper vertices the proxies are fitted to)
        dv=np.array([sum(w*d[r] for r,w in zip(*s)) for s in S[m["name"]]])
        nz=np.nonzero(np.abs(dv).sum(1)>1e-5)[0]
        if len(nz)==0: continue
        m.setdefault("morph",{})[n]={"i":nz.tolist(),"d":np.round(dv[nz],4).flatten().tolist()}
json.dump(R,open(dst,"w")); print(len(names),"units:",", ".join(names))
