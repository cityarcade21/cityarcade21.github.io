# Shorten hair: squeeze everything below y0 upward by factor k (keeps the curled ends), then keep it outside the skin.
import sys,json,numpy as np
src,dst,y0,k=sys.argv[1],sys.argv[2],float(sys.argv[3]),float(sys.argv[4])
ms=json.load(open(src)); d={m["name"]:m for m in ms}
B=np.array(d["body"]["pos"]); I=np.array(d["body"]["idx"]).reshape(-1,3)
N=np.zeros_like(B); fn=np.cross(B[I[:,1]]-B[I[:,0]],B[I[:,2]]-B[I[:,0]])
for j in range(3): np.add.at(N,I[:,j],fn)
N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9
sel=B[:,1]>y0-2.5; BP,BN=B[sel],N[sel]
H=np.array(d["hair"]["pos"])
low=H[:,1]<y0; H[low,1]=y0+(H[low,1]-y0)*k
moved=0
for i in np.nonzero(low)[0]:
    for _ in range(3):
        dd=np.sum((BP-H[i])**2,1); q=np.argsort(dd)[:3]
        for j in q:
            s=np.dot(H[i]-BP[j],BN[j])
            if s<0.04: H[i]+= (0.04-s)*BN[j]; moved+=1
d["hair"]["pos"]=H.tolist(); json.dump(ms,open(dst,"w")); print("hair",low.sum(),"verts squeezed, pushes",moved)
