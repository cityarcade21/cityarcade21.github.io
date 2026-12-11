# 꽃잎 원피스: band.py 방식으로 몸통을 감싸는 매끈한 천을 만들고, 윗단과 아랫단을 꽃잎 모양으로 깎는다.
# 사용: python3 -I dress.py <mpfb/data> <출력> <model.json> <결과.json> [텍스처]
# 주름 없이 몸에 붙이기(v38): TIGHT=<둘레 방향 고르기 폭, 칸 수. 2~5, 작을수록 몸 굴곡을 더 따라감> SV=<세로 고르기 폭, 줄 수> GAP=0.01 NB=12(옷 꼭짓점이 따라갈 몸 꼭짓점 수, 많을수록 자세를 잡아도 매끈)
#   HULLK=1이면 가로 단면을 팽팽한 천(볼록 껍질)으로 잡아 가슴 사이·엉덩이 골·다리 사이에 골이 생기지 않는다. 0이면 몸 굴곡을 그대로 따라감(골이 주름처럼 보임), 사이 값은 섞기
#   예전 방식은 몸 꼭짓점이 튀어나온 곳마다 천이 걸려 세로 주름이 생겼다. TIGHT는 몸 둘레를 부드럽게 고른 뒤, 몸보다 안쪽인 만큼만 다시 부드럽게 더해 준다.
# 몸선 확인용 속옷(v38): BAND="<아래>,<위>[,<등 쪽 위>]"(가슴 꼭대기 높이 기준, 꽃잎 없는 곧은 띠. 등 쪽 위가 0.2보다 높으면 겨드랑이 뒤 살이 띠를 뚫고 나옴) NAME=<메시 이름>. 가슴 띠 BAND=-1.05,0.45,0.1, 아랫도리 띠 BAND=-4.7,-2.85. TIGHT와 같이 쓴다
# 타이트하게(예전): FLARE=0(허리 아래로 퍼지지 않고 몸을 따라감) GAP=0.02(몸에서 띄우는 거리, 기본 0.05) SM=12(주름 펴는 횟수, 기본 40) HEMD=6.0(가슴에서 치맛단까지 길이, 기본 5.0)
import sys,json,numpy as np,os
BAND=os.environ.get("BAND"); NAME=os.environ.get("NAME","dress")
TIGHT=float(os.environ.get("TIGHT","0")); HULLK=float(os.environ.get("HULLK","1")); SV=float(os.environ.get("SV","1.0")); NB=int(os.environ.get("NB","4"))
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
NP=int(os.environ.get("NP","12"))  # 둘레 꽃잎 수
# 모양 바꾸기(v51 원피스 5종): PT·PB 윗단·아랫단 꽃잎 깊이, PEXP 꽃잎 끝 모양(작을수록 둥근 물결), TOPF·TOPB 앞·뒤 윗단 높이, SW 가슴선 가운데 파임(하트),
#   ASYM 아랫단 사선(한쪽이 길게), BACKL 뒤가 긴 단, ALINE 허리 아래로 퍼짐(TIGHT일 때), RUF 퍼진 치마의 물결 주름
EV=lambda k,d: float(os.environ.get(k,d)); PT,PB,PEXP,TOPF,TOPB,SW,ASYM,BACKL,ALINE,RUF=[EV(k,d) for k,d in (("PT",.32),("PB",.45),("PEXP",1.5),("TOPF",.55),("TOPB",.15),("SW",0),("ASYM",0),("BACKL",0),("ALINE",0),("RUF",0))]
def front(th): t=np.clip((np.cos(th)+0.2)/1.2,0,1); return t*t*(3-2*t)
def petal(th,n,ph=0): return np.abs(np.cos((th*n/2)+ph))**PEXP   # 0~1, 꽃잎 끝에서 1
TH=np.linspace(-np.pi,np.pi,NU,endpoint=False)
TOP=lambda th: (ay+TOPF)*front(th)+(ay+TOPB)*(1-front(th))+PT*petal(th,NP)-SW*np.exp(-(th/0.2)**2)
HEM=ay-HEMD  # 허벅지 위쪽(가랑이보다 조금 아래)
BOT=lambda th: HEM-PB*petal(th,NP,np.pi/2)-ASYM*np.sin(th)-BACKL*(1-front(th))
if BAND:   # 꽃잎 없는 곧은 띠(가슴 꼭대기 높이 기준 아래,위). 몸선 확인용 속옷에 쓴다
    blo,bhi,bhb=(list(map(float,BAND.split(",")))*2)[:3]; bhb=bhb if BAND.count(",")>1 else bhi; HEM=ay+blo; NV=max(8,int((bhi-blo)/0.17)); petal=lambda th,n,ph=0: 0.5+0*th
    TOP=lambda th: ay+bhi*front(th)+bhb*(1-front(th)); BOT=lambda th: ay+blo+0*th
pts=T[(T[:,1]>HEM-0.8-PB-abs(ASYM)-BACKL)&(T[:,1]<ay+1.4)]
pth=np.arctan2(pts[:,0],pts[:,2]-ZC); prr=np.hypot(pts[:,0],pts[:,2]-ZC)
R=np.full((NV,NU),np.nan); Y=np.zeros((NV,NU))
for j,th in enumerate(TH):
    lo,hi=BOT(th),TOP(th)
    d=np.abs(np.angle(np.exp(1j*(pth-th))))
    for i in range(NV):
        y=lo+(hi-lo)*i/(NV-1)
        if TIGHT>0:   # 꽃잎 물결은 윗단·아랫단 가까이에서만. 가운데 줄은 수평으로(물결이 가슴~허리 비탈을 오르내리면 세로 주름이 된다)
            q=i/(NV-1); st=lambda x:np.clip(x,0,1)**2*(3-2*np.clip(x,0,1)); pt,pb=petal(th,NP),petal(th,NP,np.pi/2)
            hi0=hi-PT*pt+PT/2; lo0=lo+PB*pb-PB/2
            y=lo0+(hi0-lo0)*q+PT*(pt-0.5)*st((q-0.86)/0.14)-PB*(pb-0.5)*(1-st(q/0.14))
        Y[i,j]=y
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
def blur(A,sa,sv):
    k=np.arange(-int(3*sa)-1,int(3*sa)+2); g=np.exp(-k*k/(2*sa*sa)); g/=g.sum(); B=sum(w*np.roll(A,int(o),1) for o,w in zip(k,g))
    k=np.arange(-int(3*sv)-1,int(3*sv)+2); g=np.exp(-k*k/(2*sv*sv)); g/=g.sum(); n=len(B); return sum(w*B[np.clip(np.arange(n)+int(o),0,n-1)] for o,w in zip(k,g))
def dil(A,ka,kv):
    B=np.max([np.roll(A,o,1) for o in range(-ka,ka+1)],0); n=len(B); return np.max([B[np.clip(np.arange(n)+o,0,n-1)] for o in range(-kv,kv+1)],0)
def hull(r):
    # 한 줄(가로 단면)을 팽팽한 천처럼: 볼록 껍질을 구해 각도마다 껍질까지의 거리를 돌려준다(가슴 사이·엉덩이 골·다리 사이를 건너지름)
    x,z=r*np.sin(TH),r*np.cos(TH); o=np.lexsort((z,x)); pt=np.stack([x,z],1)[o]
    def half(ps):
        h=[]
        for q in ps:
            while len(h)>1 and (h[-1][0]-h[-2][0])*(q[1]-h[-2][1])-(h[-1][1]-h[-2][1])*(q[0]-h[-2][0])<=0: h.pop()
            h.append(q)
        return h[:-1]
    H=np.array(half(pt)+half(pt[::-1])); A=H; B=np.roll(H,-1,0); out=r.copy()
    for j,th in enumerate(TH):
        d=np.array([np.sin(th),np.cos(th)]); e=B-A; den=d[0]*e[:,1]-d[1]*e[:,0]
        with np.errstate(divide='ignore',invalid='ignore'):
            t=(A[:,0]*e[:,1]-A[:,1]*e[:,0])/den; u=(A[:,0]*d[1]-A[:,1]*d[0])/den
        ok=(np.abs(den)>1e-12)&(t>0)&(u>=-1e-6)&(u<=1+1e-6)
        if ok.any(): out[j]=t[ok].max()
    return out
if TIGHT>0:
    Rh=np.array([hull(r) for r in Rmin]); Rb=blur(Rmin,TIGHT,SV)
    for it in range(4): Rb=Rb+blur(dil(np.maximum(Rmin-Rb,0),int(round(TIGHT)),int(round(SV))),TIGHT,SV)
    R=blur(Rh,TIGHT,SV); R=R+blur(dil(np.maximum(Rh-R,0),1,int(round(SV))),TIGHT,SV)   # 세로로 고른 뒤 모자란 만큼 다시 더함
    R=Rb+HULLK*(R-Rb)+GAP
    if ALINE>0: fl=np.clip(WAIST-Y.mean(1),0,None); R=R+ALINE*fl[:,None]*(1+RUF*np.cos(NP*TH)[None,:])
else:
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
    dd=np.sum((T-p)**2,1); k=np.argsort(dd)[:NB]; w=1/(np.sqrt(dd[k])+1e-3) if NB<=4 else 1/(np.sqrt(dd[k])+0.15)**2; w=w/w.sum()
    srcs.append([[int(torso[x]) for x in k],[float(x) for x in w]])
ms=json.load(open(src)); ms=[m for m in ms if m["name"]!=NAME]
ms.append(dict(name=NAME,pos=pos.tolist(),uv=uv,idx=idx,tex=tex,alpha=False,order=1,src=srcs))
json.dump(ms,open(dst,"w")); print(NAME,NV,"x",NU,"apex y",round(float(ay),2),"hem",round(HEM,2))
