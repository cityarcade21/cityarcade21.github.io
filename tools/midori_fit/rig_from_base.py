import sys,json,numpy as np,os
MPFB,OUT=sys.argv[1:3];RIG="game_engine";base=np.load(os.path.join(OUT,"base.npy"))
groups={};g=None
for line in open(os.path.join(MPFB,"3dobjs","base.obj")):
    if line.startswith("g "): g=line.split()[1]
    elif line.startswith("f ") and g and g.startswith("joint-"): groups.setdefault(g,set()).update(int(c.split("/")[0])-1 for c in line.split()[1:])
cen={k:base[list(v)].mean(0) for k,v in groups.items()}
rig=json.load(open(os.path.join(MPFB,"rigs","standard",f"rig.{RIG}.json")))
def pt(e):
    if e["strategy"]=="CUBE": return cen[e["cube_name"]]
    if e["strategy"]=="MEAN": return base[e["vertex_indices"]].mean(0)
    return base[e["vertex_index"]]
json.dump({n:[pt(rig[n]["head"]).tolist(),pt(rig[n]["tail"]).tolist()] for n in rig},open(sys.argv[3],'w'))
