import sys,json,numpy as np,os
MPFB,OUT,src,dst=sys.argv[1:5]; RIG=sys.argv[5] if len(sys.argv)>5 else "game_engine"
base=np.load(os.path.join(OUT,"base.npy"))
groups={};g=None
for line in open(os.path.join(MPFB,"3dobjs","base.obj")):
    if line.startswith("g "): g=line.split()[1]
    elif line.startswith("f ") and g and g.startswith("joint-"):
        groups.setdefault(g,set()).update(int(c.split("/")[0])-1 for c in line.split()[1:])
cen={k:base[list(v)].mean(0) for k,v in groups.items()}
rig=json.load(open(os.path.join(MPFB,"rigs","standard",f"rig.{RIG}.json")))
def pt(e):
    if e["strategy"]=="CUBE": return cen[e["cube_name"]]
    if e["strategy"]=="MEAN": return base[e["vertex_indices"]].mean(0)
    if e["strategy"]=="VERTEX": return base[e["vertex_index"]]
    raise Exception(e)
names=list(rig.keys())
# parents before children
order=[];seen=set()
def visit(n):
    if n in seen: return
    p=rig[n]["parent"]
    if p: visit(p)
    seen.add(n); order.append(n)
for n in names: visit(n)
bones=[dict(name=n,parent=rig[n]["parent"],head=pt(rig[n]["head"]).tolist(),tail=pt(rig[n]["tail"]).tolist()) for n in order]
bi={b["name"]:i for i,b in enumerate(bones)}
W=json.load(open(os.path.join(MPFB,"rigs","standard",f"weights.{RIG}.json")))["weights"]
vw=[dict() for _ in range(len(base))]
for b,lst in W.items():
    for v,w in lst: vw[v][bi[b]]=vw[v].get(bi[b],0)+w
ms=json.load(open(src))
for m in ms:
    si=[];sw=[]
    for refs,ws in m.pop("src"):
        acc={}
        for r,w in zip(refs,ws):
            for b,x in vw[r].items(): acc[b]=acc.get(b,0)+x*w
        top=sorted(acc.items(),key=lambda t:-t[1])[:4]
        tot=sum(x for _,x in top) or 1
        top=[(b,x/tot) for b,x in top]+[(0,0)]*(4-len(top))
        si+= [b for b,_ in top]; sw+=[round(x,4) for _,x in top]
    m["skinIndex"]=si; m["skinWeight"]=sw
json.dump(dict(bones=bones,meshes=ms),open(dst,"w"))
print("bones",len(bones),"meshes",len(ms))
