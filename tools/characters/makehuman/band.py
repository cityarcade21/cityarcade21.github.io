# Our own bandeau bikini top: a smooth band wrapped around the torso of the (CC0) MakeHuman body.
import sys,json,numpy as np,os
MPFB,OUT,src,dst=sys.argv[1:5]; tex=sys.argv[5] if len(sys.argv)>5 else "top_own.jpg"
b=np.load(os.path.join(OUT,"base.npy"))
W=json.load(open(os.path.join(MPFB,"rigs/standard/weights.game_engine.json")))["weights"]
arm=np.zeros(len(b))
for k in ["upperarm_l","upperarm_r","lowerarm_l","lowerarm_r","hand_l","hand_r"]:
    for v,w in W[k]: arm[v]+=w
used=set();g=None
for line in open(os.path.join(MPFB,"3dobjs/base.obj")):
    if line.startswith("g "): g=line.split()[1]
    elif line.startswith("f ") and g=="body": used.update(int(c.split("/")[0])-1 for c in line.split()[1:])
used=np.array(sorted(used)); torso=used[arm[used]<0.25]; T=b[torso]
ch=T[(T[:,1]>2)&(T[:,1]<6)&(np.abs(T[:,0])>0.3)&(np.abs(T[:,0])<1.2)]; ay=ch[ch[:,2].argmax()][1]
ZC=0.75
NU,NV=128,14
def frontness(th): t=np.clip((np.cos(th)+0.2)/1.2,0,1); return t*t*(3-2*t)
def bounds(th):
    t=frontness(th); return (ay-0.50)*(1-t)+(ay-0.82)*t, (ay-0.12)*(1-t)+(ay+0.55)*t
TH=np.linspace(-np.pi,np.pi,NU,endpoint=False)
pts=T[(T[:,1]>ay-1.3)&(T[:,1]<ay+1.0)]
pth=np.arctan2(pts[:,0],pts[:,2]-ZC); prr=np.hypot(pts[:,0],pts[:,2]-ZC)
R=np.zeros((NV,NU)); Y=np.zeros((NV,NU))
for j,th in enumerate(TH):
    lo,hi=bounds(th)
    for i in range(NV):
        y=lo+(hi-lo)*i/(NV-1); Y[i,j]=y
        d=np.abs(np.angle(np.exp(1j*(pth-th))))
        m=(d<0.10)&(np.abs(pts[:,1]-y)<0.14)
        R[i,j]=prr[m].max() if m.any() else np.nan
# fill gaps and smooth like stretched fabric (never inside the skin)
for i in range(NV):
    r=R[i]; ok=~np.isnan(r); R[i]=np.interp(np.arange(NU),np.nonzero(ok)[0],r[ok],period=NU)
Rmin=R.copy()
for it in range(30):
    S=R.copy()
    S[:,:]=(np.roll(R,1,1)+np.roll(R,-1,1)+R*2)/4
    S[1:-1]=(S[:-2]+S[2:]+S[1:-1]*2)/4
    R=np.maximum(S,Rmin)
R=R+0.04
P=np.stack([np.sin(TH)[None,:]*R, Y, ZC+np.cos(TH)[None,:]*R],-1)
# rolled hem: tuck edges in a little
P[0]-=np.stack([np.sin(TH)*0.012,0*TH,np.cos(TH)*0.012],-1); P[-1]-=np.stack([np.sin(TH)*0.012,0*TH,np.cos(TH)*0.012],-1)
pos=P.reshape(-1,3); uv=[[ (j/NU), i/(NV-1)] for i in range(NV) for j in range(NU)]
idx=[]
for i in range(NV-1):
    for j in range(NU):
        a=i*NU+j; c=i*NU+(j+1)%NU; d=(i+1)*NU+j; e=(i+1)*NU+(j+1)%NU
        idx+=[a,c,d,c,e,d]
# skin from the nearest torso vertices
srcs=[]
for p in pos:
    dd=np.sum((T-p)**2,1); k=np.argsort(dd)[:3]; w=1/(np.sqrt(dd[k])+1e-3); w=w/w.sum()
    srcs.append([[int(torso[x]) for x in k],[float(x) for x in w]])
ms=json.load(open(src)); ms=[m for m in ms if m["name"]!="top"]
ms.append(dict(name="top",pos=pos.tolist(),uv=uv,idx=idx,tex=tex,alpha=False,order=1,src=srcs))
json.dump(ms,open(dst,"w")); print("band",NV,"x",NU,"apex y",round(float(ay),2))
