# 꽃잎 원피스: band.py 방식으로 몸통을 감싸는 매끈한 천을 만들고, 윗단과 아랫단을 꽃잎 모양으로 깎는다.
# 사용: python3 -I dress.py <mpfb/data> <출력> <model.json> <결과.json> [텍스처]
# 타이트하게: FLARE=0(허리 아래로 퍼지지 않고 몸을 따라감) GAP=0.02(몸에서 띄우는 거리, 기본 0.05) SM=12(주름 펴는 횟수, 기본 40) HEMD=6.0(가슴에서 치맛단까지 길이, 기본 5.0)
import sys,json,numpy as np,os
FLARE=float(os.environ.get("FLARE","1.012")); GAP=float(os.environ.get("GAP","0.05")); SM=int(os.environ.get("SM","40")); HEMD=float(os.environ.get("HEMD","5.0"))
MPFB,OUT,src,dst=sys.argv[1:5]; tex=sys.argv[5] if len(sys.argv)>5 else "dress.jpg"
b=np.load(os.path.join(OUT,"base.npy"))
W=json.load(open(os.path.join(MPFB,"rigs/standard/weights.game_engine.json")))["weights"]
arm=np.zeros(len(b))
for k in ["upperarm_l","upperarm_r","lowerarm_l","lowerarm_r","hand_l","hand_r"]:
    for v,w in W[k]: arm[v]+=w
used=set();g=None
for line in open(os.path.join(MPFB,"3dobjs/base.obj")):
    if line.startswith("g "): g=line.split()[1]
    elif line.startswith("f ") and g=="body": used.update(int(c.split("/")[0])-1 for c in line.split()[1:])
used=np.array(sorted(used)); torso=used[arm[used]<0.01]; torso=torso[np.abs(b[torso,0])<2.1]; T=b[torso]
ch=T[(T[:,1]>2)&(T[:,1]<6)&(np.abs(T[:,0])>0.3)&(np.abs(T[:,0])<1.2)]; ay=ch[ch[:,2].argmax()][1]
ZC=0.45; NU,NV=160,40
NP=12  # 둘레 꽃잎 수
def front(th): t=np.clip((np.cos(th)+0.2)/1.2,0,1); return t*t*(3-2*t)
def petal(th,n,ph=0): return np.abs(np.cos((th*n/2)+ph))**1.5   # 0~1, 꽃잎 끝에서 1
TH=np.linspace(-np.pi,np.pi,NU,endpoint=False)
TOP=lambda th: (ay+0.55)*front(th)+(ay+0.15)*(1-front(th))+0.32*petal(th,NP)
HEM=ay-HEMD  # 허벅지 위쪽(가랑이보다 조금 아래)
BOT=lambda th: HEM-0.45*petal(th,NP,np.pi/2)
pts=T[(T[:,1]>HEM-0.8)&(T[:,1]<ay+1.4)]
pth=np.arctan2(pts[:,0],pts[:,2]-ZC); prr=np.hypot(pts[:,0],pts[:,2]-ZC)
R=np.full((NV,NU),np.nan); Y=np.zeros((NV,NU))
for j,th in enumerate(TH):
    lo,hi=BOT(th),TOP(th)
    d=np.abs(np.angle(np.exp(1j*(pth-th))))
    for i in range(NV):
        y=lo+(hi-lo)*i/(NV-1); Y[i,j]=y
        m=(d<0.09)&(np.abs(pts[:,1]-y)<0.16)
        if m.any(): R[i,j]=prr[m].max()
for i in range(NV):
    r=R[i]; ok=~np.isnan(r)
    if ok.any(): R[i]=np.interp(np.arange(NU),np.nonzero(ok)[0],r[ok],period=NU)
# 다리 사이는 감지 안 되므로 아래쪽은 위에서 내려오며 넓어지게(치마)
WAIST=ay-1.6
for i in range(NV):
    if np.isnan(R[i]).any(): R[i]=np.nan_to_num(R[i],nan=np.nanmax(R))
Rmin=R.copy()
for it in range(SM):
    S=(np.roll(R,1,1)+np.roll(R,-1,1)+R*2)/4
    S[1:-1]=(S[:-2]+S[2:]+S[1:-1]*2)/4
    R=np.maximum(S,Rmin)
# 허리 아래는 천이 떨어지며 퍼진다: 위 줄보다 작아지지 않게 + 살짝 벌어짐
for i in range(NV-2,-1,-1):
    ym=Y[i].mean()
    if ym<WAIST and FLARE>0: R[i]=np.maximum(R[i],R[i+1]*FLARE)
R=np.minimum(R,np.nanmax(R[(Y.mean(1)>WAIST)&(Y.mean(1)<ay)])*1.25)+GAP
P=np.stack([np.sin(TH)[None,:]*R, Y, ZC+np.cos(TH)[None,:]*R],-1)
pos=P.reshape(-1,3)
uv=[[j/NU, i/(NV-1)] for i in range(NV) for j in range(NU)]
idx=[]
for i in range(NV-1):
    for j in range(NU):
        a=i*NU+j; c=i*NU+(j+1)%NU; d=(i+1)*NU+j; e=(i+1)*NU+(j+1)%NU
        idx+=[a,c,d,c,e,d]
srcs=[]
for p in pos:
    dd=np.sum((T-p)**2,1); k=np.argsort(dd)[:4]; w=1/(np.sqrt(dd[k])+1e-3); w=w/w.sum()
    srcs.append([[int(torso[x]) for x in k],[float(x) for x in w]])
ms=json.load(open(src)); ms=[m for m in ms if m["name"]!="dress"]
ms.append(dict(name="dress",pos=pos.tolist(),uv=uv,idx=idx,tex=tex,alpha=False,order=1,src=srcs))
json.dump(ms,open(dst,"w")); print("dress",NV,"x",NU,"apex y",round(float(ay),2),"hem",round(HEM,2))
