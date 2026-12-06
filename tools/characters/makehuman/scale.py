# Uniformly scale a rigged model (positions, bones, morph deltas).
import sys,json
src,dst,s=sys.argv[1],sys.argv[2],float(sys.argv[3])
M=json.load(open(src))
for b in M["bones"]:
    for k in ("head","tail"): b[k]=[x*s for x in b[k]]
for m in M["meshes"]:
    m["pos"]=[[x*s for x in p] for p in m["pos"]]
    for k,v in m.get("morph",{}).items(): v["d"]=[x*s for x in v["d"]]
json.dump(M,open(dst,"w")); print("scaled",s)
