# 메이 회색 레이스 속옷 그림 만들기(2026-12-26 메이11, 사용자 "디테일한 레이스 반영")
# python3 tools/may_lace.py <옷.json> <저장 폴더>   → <폴더>/lace_<조각 이름>.png (조각마다 한 장, 투명 포함)
#  ① 옷 조각의 그림 펼침(uv)을 칠해 자리를 잡고, 열린 가장자리(한 면만 쓰는 모서리)를 따라 물결(스캘럽) 모양으로 투명하게 잘라 냄
#  ② 가장자리 띠: 물결마다 부채꼴 줄 + 사이 작은 구멍 + 띠 안쪽 두 줄  ③ 안쪽: 잔 그물 위에 꽃·잎·덩굴 무늬(밝은 실)  ④ 끈(가는 조각)은 무늬 없이 새틴 회색
#  값: N 그림 크기, L0 물결 한 칸(cm), A 물결 깊이(cm). 모델 1단위 = 10cm
import json,sys,math,numpy as np
from PIL import Image,ImageDraw,ImageFilter
from scipy import ndimage
from scipy.spatial import cKDTree
SRC,OUT=sys.argv[1:3];N=1024;L0=1.5;A=.42
BASE=np.array([112,110,117.]);THREAD=np.array([168,166,174.]);CORD=np.array([196,194,202.]);DARK=np.array([84,82,90.]);SATIN=np.array([138,136,144.])
def tile(T=192,k=3):   # 꽃·잎·덩굴 무늬 한 칸(밝기 0~1: 0 바탕, .5 실, 1 굵은 테두리 실)
    t=Image.new('L',(T*k,T*k),0);d=ImageDraw.Draw(t)
    def flower(cx,cy,r,rot=0,n=5):
        for a in range(n):
            th=rot+a*2*math.pi/n;x=cx+math.cos(th)*r*.62;y=cy+math.sin(th)*r*.62
            d.ellipse([x-r*.46,y-r*.46,x+r*.46,y+r*.46],fill=70,outline=255,width=max(2,k))
            for j in(-.5,0,.5):d.line([(cx+math.cos(th)*r*.2,cy+math.sin(th)*r*.2),(cx+math.cos(th+j*.5)*r*.95,cy+math.sin(th+j*.5)*r*.95)],fill=150,width=1)
        d.ellipse([cx-r*.2,cy-r*.2,cx+r*.2,cy+r*.2],fill=255)
    def leaf(cx,cy,l,w,th):
        pts=[];c,s=math.cos(th),math.sin(th)
        for i in range(25):
            u=i/24;v=math.sin(math.pi*u)*w;pts.append((cx+c*(u-.5)*l-s*v,cy+s*(u-.5)*l+c*v))
        for i in range(24,-1,-1):
            u=i/24;v=-math.sin(math.pi*u)*w;pts.append((cx+c*(u-.5)*l-s*v,cy+s*(u-.5)*l+c*v))
        d.polygon(pts,fill=60,outline=255);d.line(pts+[pts[0]],fill=255,width=max(2,k-1))
        d.line([(cx-c*l*.5,cy-s*l*.5),(cx+c*l*.5,cy+s*l*.5)],fill=200,width=max(1,k-1))
    def vine(x0,y0,x1,y1,bend):
        pts=[]
        for i in range(31):
            u=i/30;mx=x0+(x1-x0)*u;my=y0+(y1-y0)*u;o=math.sin(math.pi*u)*bend;nx,ny=-(y1-y0),(x1-x0);ln=math.hypot(nx,ny)+1e-9;pts.append((mx+nx/ln*o,my+ny/ln*o))
        d.line(pts,fill=230,width=max(2,k))
    for ox in(-T,0,T):
        for oy in(-T,0,T):
            f=lambda x,y:((x+ox)*k,(y+oy)*k)
            vine(*f(48,48),*f(144,144),22*k);vine(*f(144,48),*f(48,144),-22*k);vine(*f(48,48),*f(240,48),-14*k);vine(*f(48,144),*f(240,144),14*k)
            flower(*f(48,48),26*k,.3);flower(*f(144,144),26*k,1.1);flower(*f(144,48),15*k,.8,6);flower(*f(48,144),15*k,.1,6)
            for (x,y,th) in((96,30,.5),(96,66,-.5),(96,126,.5),(96,162,-.5),(18,96,1.2),(78,96,1.9),(114,96,1.2),(174,96,1.9)):leaf(*f(x,y),22*k,5*k,th)
            for (x,y) in((96,96),(0,96),(96,0),(0,0)):d.ellipse([f(x,y)[0]-4*k,f(x,y)[1]-4*k,f(x,y)[0]+4*k,f(x,y)[1]+4*k],outline=255,width=k)
    return np.array(t.resize((T,T),Image.LANCZOS)).astype(float)/255
TILE=tile()
D=json.load(open(SRC))
for m in D['meshes']:
    if m['name'] in('skin','heels'):continue
    P=np.array(m['pos'],float);U=np.array(m['uv'],float);F=np.array(m['idx']).reshape(-1,3)
    px=np.stack([U[:,0]*N,(1-U[:,1])*N],1)
    mk=Image.new('L',(N,N),0);dr=ImageDraw.Draw(mk)
    for f in F:dr.polygon([tuple(px[i]) for i in f],fill=255,outline=255)
    M=np.array(mk)>0
    e=np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]);wl=np.linalg.norm(P[e[:,0]]-P[e[:,1]],axis=1);ul=np.linalg.norm(px[e[:,0]]-px[e[:,1]],axis=1)
    cm=10*np.median(wl[ul>.5]/ul[ul>.5])   # 1px = cm
    Lp=L0/cm;Ap=A/cm
    # 열린 가장자리(자리로 붙인 점 기준)
    key={};wid=np.zeros(len(P),int)
    for i,p in enumerate(P):wid[i]=key.setdefault(tuple(np.round(p,3)),len(key))
    cnt={}
    for a,b in e:
        k_=(min(wid[a],wid[b]),max(wid[a],wid[b]));cnt.setdefault(k_,[]).append((a,b))
    op=[v[0] for v in cnt.values() if len(v)==1]
    # 고리로 잇기
    nxt={}
    for a,b in op:nxt.setdefault(wid[a],[]).append((a,b));nxt.setdefault(wid[b],[]).append((b,a))
    used=set();loops=[]
    for a,b in op:
        if (min(a,b),max(a,b)) in used:continue
        ch=[(a,b)];used.add((min(a,b),max(a,b)));cur=wid[b]
        while True:
            c=[x for x in nxt[cur] if (min(x),max(x)) not in used]
            if not c:break
            x=c[0];used.add((min(x),max(x)));ch.append(x);cur=wid[x[1]]
        loops.append(ch)
    # 섬(조각)과 굵기: 가는 조각(끈)은 무늬·물결 없음
    lab,nl=ndimage.label(M);ed=ndimage.distance_transform_edt(M)
    thick=np.zeros(nl+1,bool)
    for i in range(1,nl+1):thick[i]=ed[lab==i].max()>1.2/cm
    TH=thick[lab]&(ndimage.maximum_filter(ed,size=int(2.2*L0/cm))>1.1*L0/cm)   # 좁은 목(가랑이 이음)·끈 둘레는 물결을 넣지 않음(양쪽 물결이 맞닿아 조각남)
    THK=thick[lab]
    # 가장자리 표본(자리, 고리 따라 잰 길이를 물결 칸으로 나눈 값)
    SP=[];ST=[]
    for ch in loops:
        seg=[(px[a],px[b]) for a,b in ch];ln=[np.linalg.norm(q-p) for p,q in seg];tot=sum(ln)
        if tot<Lp*2:continue
        n=max(1,round(tot/Lp));Lq=tot/n;s=0
        for (p,q),l in zip(seg,ln):
            k_=max(1,int(l/1.5))
            for j in range(k_):u=j/k_;SP.append(p+(q-p)*u);ST.append(((s+l*u)/Lq)%1)
            s+=l
    SP=np.array(SP);ST=np.array(ST);tr=cKDTree(SP)
    yy,xx=np.nonzero(M);dd,ii=tr.query(np.stack([xx+.5,yy+.5],1));tt=ST[ii]
    Dm=np.full((N,N),1e9);Dm[yy,xx]=dd;Tm=np.zeros((N,N));Tm[yy,xx]=tt
    cut=Ap*(1-np.sin(np.pi*Tm));band=Lp*.72   # 물결: 칸 사이로 갈수록 깊게 파임
    al=M&((Dm>=cut)|~TH)
    # 색: 그물 + 무늬
    Y,X=np.mgrid[0:N,0:N];g=4.2/ (cm/.04)   # 그물 한 칸(px)
    g=max(4,0.17/cm);net=np.minimum((X+Y)%g,(X-Y)%g)<1.1
    T=TILE.shape[0];sc=6.0/cm/T   # 무늬 한 칸 6cm
    tv=TILE[((Y/sc).astype(int))%T,((X/sc).astype(int))%T]
    col=np.broadcast_to(BASE,(N,N,3)).copy()
    col[net]=BASE*.55+THREAD*.45
    w=np.clip(tv/.5,0,1)[...,None];col=col*(1-w*.75)+THREAD*w*.75
    w=np.clip((tv-.55)/.35,0,1)[...,None];col=col*(1-w)+CORD*w
    # 가장자리 띠
    inb=TH&(Dm<band+2.5)
    bc=np.broadcast_to(BASE*.9,(N,N,3)).copy();bc[net]=BASE*.6+THREAD*.4
    r=np.hypot((Tm-.5)*Lp,Dm-band)   # 물결 한 칸의 부채꼴 중심 = 띠 안쪽 줄 가운데
    ring=(r%(Lp*.16))<(Lp*.055);bc[ring]=THREAD
    spoke=(np.abs(((np.arctan2(Dm-band,(Tm-.5)*Lp)/math.pi*9)%1)-.5)<.12)&(r>Lp*.12);bc[spoke]=THREAD*.9+BASE*.1
    bc[(Dm-cut)<max(2.2,.07/cm)]=CORD   # 물결 테두리 굵은 실
    bc[np.abs(Dm-band)<max(1.3,.04/cm)]=CORD;bc[np.abs(Dm-band-max(3,.1/cm))<max(1,.03/cm)]=THREAD
    col[inb&(Dm<band+1.5)]=bc[inb&(Dm<band+1.5)]
    hole=TH&(np.hypot(np.minimum(Tm,1-Tm)*Lp,Dm-Ap-.16/cm)<.075/cm);al&=~hole   # 칸 사이 작은 구멍(피코)
    hole2=TH&(r<Lp*.07)&(Dm<band);al&=~hole2
    col[~THK]=SATIN
    # 살짝 얼룩(천 느낌) + 흐림
    rng=np.random.default_rng(7);nz=ndimage.gaussian_filter(rng.normal(0,1,(N,N)),6)*9
    col=np.clip(col+nz[...,None],0,255)
    im=Image.fromarray(col.astype(np.uint8)).filter(ImageFilter.GaussianBlur(.5))
    # 투명 밖 색 번짐 막기: 바깥을 가까운 안쪽 색으로 채움
    ia=ndimage.distance_transform_edt(~al,return_indices=True)[1];arr=np.array(im)[ia[0],ia[1]]
    a8=(al*255).astype(np.uint8)
    Image.fromarray(np.dstack([arr,a8])).save(f'{OUT}/lace_{m["name"]}.png',optimize=True)
    print(m['name'],'1px=%.3fcm'%cm,'물결 %.1fpx'%Lp,'고리',len(loops),'굵은 조각',int(thick.sum()),'/',nl)
