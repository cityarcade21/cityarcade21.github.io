# Thinner hair volume: pull hair closer to the head (below the crown), keeping it outside the skin.
import sys,json,numpy as np
src,dst,f,ytop=sys.argv[1],sys.argv[2],float(sys.argv[3]),float(sys.argv[4])
ms=json.load(open(src)); d={m["name"]:m for m in ms}
B=np.array(d["body"]["pos"]); I=np.array(d["body"]["idx"]).reshape(-1,3)
N=np.zeros_like(B); fn=np.cross(B[I[:,1]]-B[I[:,0]],B[I[:,2]]-B[I[:,0]])
for j in range(3): np.add.at(N,I[:,j],fn)
N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9
sel=B[:,1]>6.0; BP,BN=B[sel],N[sel]
H=np.array(d["hair"]["pos"]); minoff=0.05
for i,p in enumerate(H):
    w=np.clip((ytop-p[1])/0.6,0,1)          # full effect below the crown, fading out at the top
    if w==0: continue
    dd=np.sum((BP-p)**2,1); k=np.argsort(dd)[:4]
    n=BN[k].mean(0); n/=np.linalg.norm(n); q=BP[k].mean(0)
    s=np.dot(p-q,n)
    if s>minoff: H[i]=p-(s-minoff)*f*w*n
# keep outside the skin
for i in range(len(H)):
    dd=np.sum((BP-H[i])**2,1)
    for j in np.argsort(dd)[:3]:
        s=np.dot(H[i]-BP[j],BN[j])
        if s<0.035: H[i]+=(0.035-s)*BN[j]
d["hair"]["pos"]=H.tolist(); json.dump(ms,open(dst,"w")); print("hair slimmed",f)
