# 메이 회색 레이스 속옷 그림 만들기(2026-12-26 메이11, 사용자 "디테일한 레이스 반영" → "훨씬 더 디테일하게")
# python3 tools/may_lace.py <옷.json> <저장 폴더>   → <폴더>/lace_<조각 이름>.png (조각마다 한 장 2048px, 투명 포함)
#  ① 옷 조각의 그림 펼침(uv)을 칠해 자리를 잡고, 열린 가장자리(한 면만 쓰는 모서리)를 따라 물결(스캘럽) 모양으로 투명하게 오려 냄
#  ② 가장자리 띠는 뚫린 레이스: 물결 테두리 두 줄 + 사다리 살, 부채꼴 고리·살(사이는 구멍), 띠 안쪽 두 줄, 구멍 줄(비딩), 바느질 땀
#  ③ 안쪽: 육각 그물(튤) 위에 겹꽃 장미·작은 꽃·잎맥 있는 잎·덩굴·덩굴손·점 무늬. 실 높이로 빛·그늘을 넣어 도드라져 보이게 함
#  ④ 끈(가는 곳)은 무늬 없는 새틴 회색, 팬티 앞 가운데 위·컵 꼭대기에 작은 리본
#  값: N 그림 크기, L0 물결 한 칸(cm), A 물결 깊이(cm), TW 무늬 한 칸(cm). 모델 1단위 = 10cm. 띠 깊이(약 1.1cm)+구멍 줄까지 살이 보여야 하므로 옷 맞출 때 HEMR .16 이상
import json,sys,math,numpy as np
from PIL import Image,ImageDraw,ImageFilter
from scipy import ndimage
from scipy.spatial import cKDTree
import os
SRC,OUT=sys.argv[1:3];N=2048;L0=1.25;A=.32;TW=5.6;AV=.17;AL=.46;WK=.5   # AV 비치는 곳 천 불투명도, AL 안감 댄 곳(컵 가운데·팬티 가운데와 가랑이)
BASE=np.array([112,110,117.]);CORD=np.array([178,176,184.]);SATIN=np.array([138,136,144.])
def tile(T=384,k=3):   # 무늬 한 칸: 높이(0 바탕, .45 채움, .6 잔줄, 1 굵은 테두리 실)
    t=Image.new('L',(T*k,T*k),0);d=ImageDraw.Draw(t);FILL,HAT,CD=110,160,255;W=max(2,int(k*1.3))
    def petal(cx,cy,r,th,ln,wd,hatch=5):
        c,s=math.cos(th),math.sin(th);pts=[]
        for i in range(21):
            u=i/20;v=math.sin(math.pi*u)**.7*wd;x=u*ln;pts.append((cx+c*(r+x)-s*v,cy+s*(r+x)+c*v))
        for i in range(20,-1,-1):
            u=i/20;v=-math.sin(math.pi*u)**.7*wd;x=u*ln;pts.append((cx+c*(r+x)-s*v,cy+s*(r+x)+c*v))
        d.polygon(pts,fill=FILL)
        for j in range(hatch):
            a=(j/(hatch-1)-.5)*1.5 if hatch>1 else 0
            d.line([(cx+c*r,cy+s*r),(cx+math.cos(th+a*wd/ln)*(r+ln*.92),cy+math.sin(th+a*wd/ln)*(r+ln*.92))],fill=HAT,width=max(1,k-1))
        d.line(pts+[pts[0]],fill=CD,width=W)
    def rose(cx,cy,R,rot):
        for n,r0,ln,wd,o in((8,R*.42,R*.6,R*.3,0),(6,R*.2,R*.5,R*.27,.4),(4,R*.05,R*.34,R*.2,.9)):
            for a in range(n):petal(cx,cy,r0,rot+o+a*2*math.pi/n,ln,wd,5 if n>4 else 3)
        d.ellipse([cx-R*.13,cy-R*.13,cx+R*.13,cy+R*.13],fill=FILL,outline=CD,width=W)
        for a in range(6):x=cx+math.cos(a)*R*.06;y=cy+math.sin(a)*R*.06;d.ellipse([x-k,y-k,x+k,y+k],fill=CD)
    def blossom(cx,cy,R,rot,n=5):
        for a in range(n):petal(cx,cy,R*.12,rot+a*2*math.pi/n,R*.85,R*.36,3)
        d.ellipse([cx-R*.17,cy-R*.17,cx+R*.17,cy+R*.17],fill=CD)
        for a in range(n):
            th=rot+(a+.5)*2*math.pi/n;x=cx+math.cos(th)*R*.36;y=cy+math.sin(th)*R*.36;d.line([(cx,cy),(x,y)],fill=CD,width=max(1,k-1));d.ellipse([x-k*1.3,y-k*1.3,x+k*1.3,y+k*1.3],fill=CD)
    def leaf(cx,cy,l,w,th):
        c,s=math.cos(th),math.sin(th);P=lambda u,v:(cx+c*(u-.5)*l-s*v,cy+s*(u-.5)*l+c*v)
        e=[P(i/24,math.sin(math.pi*i/24)**.8*w) for i in range(25)]+[P(i/24,-math.sin(math.pi*i/24)**.8*w) for i in range(24,-1,-1)]
        d.polygon(e,fill=FILL)
        for i in range(1,7):
            u=i/7.5;v=math.sin(math.pi*min(1,u+.16))**.8*w*.92;d.line([P(u,0),P(u+.16,v)],fill=HAT,width=max(1,k-1));d.line([P(u,0),P(u+.16,-v)],fill=HAT,width=max(1,k-1))
        d.line([P(0,0),P(1,0)],fill=CD,width=max(2,k));d.line(e+[e[0]],fill=CD,width=W)
    def curve(p0,p1,p2,p3,w=None):
        pts=[]
        for i in range(41):
            u=i/40;a=(1-u)**3;b=3*u*(1-u)**2;c=3*u*u*(1-u);e=u**3;pts.append((a*p0[0]+b*p1[0]+c*p2[0]+e*p3[0],a*p0[1]+b*p1[1]+c*p2[1]+e*p3[1]))
        d.line(pts,fill=CD,width=w or W+1)
    def tendril(cx,cy,r,th,turn=1):
        pts=[(cx+math.cos(th+turn*i*.22)*r*(1-i/34),cy+math.sin(th+turn*i*.22)*r*(1-i/34)) for i in range(31)];d.line(pts,fill=CD,width=max(2,k))
    S=T*k/384   # 384 기준 좌표 → 그림 좌표
    for ox in(-1,0,1):
        for oy in(-1,0,1):
            f=lambda x,y:((x+ox*384)*S,(y+oy*384)*S)
            # 덩굴
            curve(f(96,96),f(170,40),f(220,150),f(288,288));curve(f(288,288),f(350,330),f(400,300),f(480,96+384*0+0))
            curve(f(96,96),f(60,180),f(140,250),f(96,300));curve(f(96,300),f(60,350),f(130,400),f(96,480))
            curve(f(288,288),f(330,220),f(250,150),f(300,96));curve(f(300,96),f(340,40),f(260,-20),f(288,-96))
            curve(f(96,300),f(170,300),f(220,330),f(288,288),W);curve(f(300,96),f(240,80),f(170,120),f(96,96),W)
            for (x,y,r,th,tn) in((196,70,22,.5,1),(60,200,20,2.2,-1),(230,230,18,3.6,1),(340,180,22,1.2,-1),(150,340,20,5,1),(350,350,18,4,-1),(20,40,18,.2,1),(250,20,16,2.8,-1)):tendril(*f(x,y),r*S,th,tn)
            for (x,y,l,w,th) in((150,62,46,10,-.5),(214,120,44,10,.9),(70,160,42,9,1.9),(120,236,44,10,.6),(250,190,40,9,-1.1),(330,250,44,10,-.4),(190,318,42,9,.2),(60,340,40,9,2.4),(330,60,44,10,2.0),(240,60,36,8,-2.4),(20,250,38,9,-.8),(360,140,36,8,.4)):leaf(*f(x,y),l*S,w*S,th)
            rose(*f(96,96),52*S,.3);rose(*f(288,288),48*S,1.2)
            blossom(*f(300,96),26*S,.2);blossom(*f(96,300),26*S,.9,6);blossom(*f(196,196),17*S,.5);blossom(*f(0,196),15*S,1.4);blossom(*f(196,0),15*S,.1,6)
            for (x,y) in((40,20),(160,150),(250,330),(350,210),(140,290),(30,120),(270,140),(200,250),(110,180),(340,20),(60,260),(220,360),(370,300),(150,10)):
                p=f(x,y);d.ellipse([p[0]-2.2*k,p[1]-2.2*k,p[0]+2.2*k,p[1]+2.2*k],fill=CD)
    return np.array(t.resize((T,T),Image.LANCZOS)).astype(float)/255
TILE=tile()
def hexnet(X,Y,c,w):   # 육각 그물: 실이면 True
    sx,sy=c,c*1.7320508
    ax=np.mod(X,sx)-sx/2;ay=np.mod(Y,sy)-sy/2;bx=np.mod(X-sx/2,sx)-sx/2;by=np.mod(Y-sy/2,sy)-sy/2
    pick=(ax*ax+ay*ay)<(bx*bx+by*by);gx=np.abs(np.where(pick,ax,bx));gy=np.abs(np.where(pick,ay,by))
    return (c/2-np.maximum(gx*.5+gy*.8660254,gx))<w
def bow(col,al,H,cx,cy,s):   # 작은 새틴 리본(가로 약 3.2s)
    k=3;R=int(s*3.4);im=Image.new('L',(2*R*k,2*R*k),0);hm=Image.new('L',(2*R*k,2*R*k),0);d=ImageDraw.Draw(im);h=ImageDraw.Draw(hm);c=R*k;u=s*k
    for sg in(-1,1):
        lp=[(c,c),(c+sg*u*1.5,c-u*.95),(c+sg*u*1.75,c-u*.2),(c+sg*u*1.5,c+u*.75),(c,c)];d.polygon(lp,fill=255);h.polygon(lp,fill=235);h.line(lp,fill=40,width=2*k);h.line([(c,c),(c+sg*u*1.5,c-u*.1)],fill=120,width=k)
        tl=[(c,c),(c+sg*u*.5,c+u*1.9),(c+sg*u*.95,c+u*1.55),(c+sg*u*.35,c+u*.2)];d.polygon(tl,fill=255);h.polygon(tl,fill=215);h.line(tl+[tl[0]],fill=40,width=2*k)
    d.ellipse([c-u*.36,c-u*.36,c+u*.36,c+u*.36],fill=255);h.ellipse([c-u*.36,c-u*.36,c+u*.36,c+u*.36],fill=255,outline=40,width=2*k)
    m=np.array(im.resize((2*R,2*R),Image.LANCZOS))>128;hh=np.array(hm.resize((2*R,2*R),Image.LANCZOS))/255.
    y0,x0=int(cy)-R,int(cx)-R
    a0,b0=max(0,-y0),max(0,-x0);a1,b1=min(2*R,N-y0),min(2*R,N-x0)   # 그림 가장자리에 걸치면 잘라서
    if a1<=a0 or b1<=b0:return
    m=m[a0:a1,b0:b1];hh=hh[a0:a1,b0:b1];sl=(slice(y0+a0,y0+a1),slice(x0+b0,x0+b1));H[sl][m]=hh[m];BW[sl]|=m;al[sl]|=m
D=json.load(open(SRC))
W3D=json.load(open(os.environ['WIRE3D'])) if os.environ.get('WIRE3D') else None;WEND=float(os.environ.get('WIREEND',332));WFIT=int(os.environ.get('WIREFIT',0))
#  WIRE3D=<다른 인물 옷.json>: 컵 아래 와이어 선만 그 옷의 점 자리(같은 점 순서)로 그음. 나머지 그림은 SRC 그대로(2026-12-26 미진5: 메이 옷을 미진 몸에 옮긴 것은 가슴 아래 윤곽이 달라 메이 선이 꺾여 보임)
#  WIREFIT=<차수>: 선을 길이 고르게 다시 나눠 다항식으로 매끈하게 맞추고 컵 면에 다시 붙임(0이면 예전 방식: 30번 고르기). WIREEND=<도>: 바깥쪽 끝 방향(기본 332, 작게 하면 옆으로 올라가는 끝을 덜 그림)
def wirefit(ln,sf,deg):
    ln=ln[np.r_[True,np.linalg.norm(np.diff(ln,axis=0),axis=1)>1e-6]];tr=cKDTree(sf);t=np.linspace(-1,1,400)
    def even(l):
        s_=np.r_[0,np.cumsum(np.linalg.norm(np.diff(l,axis=0),axis=1))];si=np.linspace(0,s_[-1],400);return np.stack([np.interp(si,s_,l[:,k]) for k in range(3)],1)
    ln=even(ln)
    for it in range(5):
        ln=np.stack([np.polyval(np.polyfit(t,ln[:,k],deg),t) for k in range(3)],1)   # 매끈한 곡선
        ln=sf[tr.query(ln)[1]]                                                       # 컵 면 위로
        for _ in range(25):ln[1:-1]=(ln[:-2]+2*ln[1:-1]+ln[2:])/4
        ln=even(ln)
    return ln
for m in D['meshes']:
    if m['name'] in('skin','heels'):continue
    P=np.array(m['pos'],float);U=np.array(m['uv'],float);F=np.array(m['idx']).reshape(-1,3)
    px=np.stack([U[:,0]*N,(1-U[:,1])*N],1)
    mk=Image.new('L',(N,N),0);dr=ImageDraw.Draw(mk)
    for f in F:dr.polygon([tuple(px[i]) for i in f],fill=255,outline=255)
    M=np.array(mk)>0
    e=np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]);wl=np.linalg.norm(P[e[:,0]]-P[e[:,1]],axis=1);ul=np.linalg.norm(px[e[:,0]]-px[e[:,1]],axis=1)
    cm=10*np.median(wl[ul>.5]/ul[ul>.5]);C=lambda x:x/cm   # 1px = cm,  C(cm) → px
    Lp=C(L0);Ap=C(A)
    key={};wid=np.zeros(len(P),int)   # 열린 가장자리(자리로 붙인 점 기준)
    for i,p in enumerate(P):wid[i]=key.setdefault(tuple(np.round(p,3)),len(key))
    cnt={}
    for a,b in e:cnt.setdefault((min(wid[a],wid[b]),max(wid[a],wid[b])),[]).append((a,b))
    op=[v[0] for v in cnt.values() if len(v)==1]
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
    ed=ndimage.distance_transform_edt(M);loc=ndimage.maximum_filter(ed,size=int(2.2*Lp))
    def fmask(sel):
        k_=Image.new('L',(N,N),0);d_=ImageDraw.Draw(k_)
        for f in F[sel]:d_.polygon([tuple(px[i]) for i in f],fill=255,outline=255)
        return np.array(k_)>0
    nb0,nbn=m.get('laceBand',[len(P),0]);KB=m.get('laceBandK',1);sv=np.zeros(len(P),bool);sv[m.get('laceSatin',[])]=True
    BM=fmask(((F>=nb0)&(F<nb0+nbn)).all(1));SM=fmask(sv[F].all(1))   # BM 새 띠(브라 밑띠·팬티 옆 천, 그림 KB배), SM 새틴 어깨끈
    THK=(loc>C(.55))&~SM    # 끈이 아닌 곳(무늬 넣음)
    TH=(loc>C(1.3))&~BM&~SM           # 물결 띠를 넣을 만큼 넓은 곳(좁은 목·끈 둘레는 뺌: 양쪽 물결이 맞닿아 조각남)
    if 'bot' in m['name']:   # 가랑이(맨 아래 6cm)는 물결 띠를 넣지 않음: 두 다리 구멍의 띠가 모여 뭉쳐 보임
        yi=Image.new('F',(N,N),1e9);dy=ImageDraw.Draw(yi)   # 그림 칸마다 실제 높이: 면마다 칠함(가까운 점으로 찾으면 그림에서 맞닿은 앞 조각 허리와 뒤 조각 가랑이 끝이 섞여 가랑이 끝에 허리 물결 띠가 그려짐)
        for f in F:v_=float(P[f,1].mean());dy.polygon([tuple(px[i]) for i in f],fill=v_,outline=v_)
        yq0=np.array(yi);TH&=yq0>P[:,1].min()+.6
    SP=[];ST=[];SA=[];SQ=[]
    for ch in loops:
        seg=[(px[a],px[b]) for a,b in ch];ln=[np.linalg.norm(q-p) for p,q in seg];tot=sum(ln)
        if tot<Lp*2:continue
        n=max(1,round(tot/Lp));Lq=tot/n;s=0
        for (p,q),l,(a_,b_) in zip(seg,ln,ch):
            k_=max(1,int(l/1.5))
            for j in range(k_):u=j/k_;SP.append(p+(q-p)*u);ST.append(((s+l*u)/Lq)%1);SA.append(s+l*u);SQ.append(P[a_]+(P[b_]-P[a_])*u)
            s+=l
    SP=np.array(SP);ST=np.array(ST);SA=np.array(SA);tr=cKDTree(SP)
    yy,xx=np.nonzero(M);dd,ii=tr.query(np.stack([xx+.5,yy+.5],1))
    Dm=np.full((N,N),1e9);Dm[yy,xx]=dd;Tm=np.zeros((N,N));Tm[yy,xx]=ST[ii];Sa=np.zeros((N,N));Sa[yy,xx]=SA[ii]
    BI=m.get('laceBandInfo');Wm=np.zeros((N,N),bool)   # Wm: 가장 가까운 가장자리가 컵 아래(밑띠와 맞닿은 와이어 자리)인 칸
    if BI:
        SQ=np.array(SQ);thq=np.degrees(np.arctan2(SQ[:,0],SQ[:,2]-BI['zc']));wq=(SQ[:,1]<np.interp(thq,BI['bins'],BI['topy'])+.04)&(np.abs(thq)<BI['to']+4);Wm[yy,xx]=wq[ii]
    cut=Ap*(1-np.sin(np.pi*Tm));cut[Wm]=0;band=Lp*.62;v=Dm;vc=Dm-cut;uu=(Tm-.5)*Lp
    Y,X=np.mgrid[0:N,0:N].astype(float)
    # ── 안쪽: 육각 그물 + 무늬 (높이 H)
    H=np.where(hexnet(X,Y,C(.2),C(.028)),.3,0.)
    T=TILE.shape[0];sc=C(TW)/T;tv=TILE[((Y/sc).astype(int))%T,((X/sc).astype(int))%T];H=np.maximum(H,tv)
    GZ=np.clip((P[:,1].min()+.3-yq0)/.15,0,1) if 'bot' in m['name'] else np.zeros((N,N))   # 가랑이 맨 아래(다리 사이로 보이는 곳): 꽃무늬 없이 그물만, 어둡게
    H=H*(1-GZ)+np.minimum(H,.3)*GZ
    al=M.copy();BW=np.zeros((N,N),bool)   # BW: 리본 자리
    if BM.any():   # 새 띠: 같은 그물·무늬(그림이 KB배라 자리도 KB배), 위아래 가장자리에 굵은 실 두 줄 + 작은 고리(피코)
        Xb,Yb=X/KB,Y/KB;hb_=np.where(hexnet(Xb,Yb,C(.2),C(.028)),.3,0.);hb_=np.maximum(hb_,TILE[((Yb/sc).astype(int))%T,((Xb/sc).astype(int))%T])
        eb=ed/KB;hb_[eb<C(.07)]=1;hb_[np.abs(eb-C(.17))<C(.025)]=.8;hb_[(np.abs(eb-C(.3))<C(.02))&(((X+Y)/KB%C(.16))<C(.09))]=.9
        H[BM]=hb_[BM]
    # ── 가장자리 띠(뚫린 레이스)
    def edgepat(v,vc,uu,Sa):   # 물결 가장자리 띠 무늬(v 가장자리에서 거리, vc 물결 깎은 뒤 거리, uu 물결 칸 안 가로 자리, Sa 가장자리 따라 간 길이) → 실 있는 곳·실 높이·바느질 땀
        r=np.hypot(uu,v-band);ang=np.arctan2(band-v,uu)   # 부채꼴 중심 = 띠 안쪽 줄 위, 칸 가운데
        solid=np.zeros((N,N),bool);hb=np.zeros((N,N))
        def put(msk,h):
            solid[msk]=True;hb[msk]=np.maximum(hb[msk],h)
        put((vc>=0)&(vc<C(.055)),1)                                             # 물결 테두리 굵은 실
        put((vc>=C(.15))&(vc<C(.19)),.8)                                        # 그 안 둘째 줄
        put((vc>=C(.05))&(vc<C(.15))&((Sa%C(.11))<C(.045)),.7)                  # 두 줄 사이 사다리 살
        put(((r%C(.21))<C(.075))&(r>C(.1))&(vc>=C(.19)),.75)                    # 부채꼴 고리
        put((np.abs(((ang/math.pi*8)%1)-.5)*(math.pi/8)*r<C(.032))&(r>C(.1))&(vc>=C(.19)),.75)   # 부채꼴 살
        put(r<C(.13),1);                                                         # 부채꼴 가운데 단추
        put(np.abs(v-band)<C(.035),1);put(np.abs(v-band-C(.075))<C(.022),.8)    # 띠 안쪽 두 줄
        bd=(v>band+C(.1))&(v<band+C(.32))                                       # 구멍 줄(비딩)
        bh=np.hypot((Sa%C(.24))-C(.12),v-band-C(.21))<C(.062)
        put(bd&~bh,.55);put(bd&(np.abs(np.hypot((Sa%C(.24))-C(.12),v-band-C(.21))-C(.075))<C(.016)),.9)
        put(np.abs(v-band-C(.34))<C(.022),.9)
        st=(np.abs(v-band-C(.44))<C(.018))&((Sa%C(.2))<C(.12));                 # 바느질 땀
        return solid,hb,st
    solid,hb,st=edgepat(v,vc,uu,Sa)
    inb=TH&(v<band+C(.33))&~Wm
    H[inb]=hb[inb];H[TH&st&~Wm]=1
    al&=~(inb&~solid)&((vc>=0)|~TH)
    WZ=np.zeros((N,N),bool)   # 컵 아래 와이어 선: 가슴 아래 둘레(앞에서 본 윤곽보다 조금 앞쪽)를 따라 안쪽→아래→바깥으로 도는 폭 6mm 도톰한 통. 컵 천의 실제 끝은 가슴 밑 접힌 곳에 숨어 안 보이므로 컵 겉에 그림
    if BI:
        from scipy.interpolate import LinearNDInterpolator
        P3=np.array(next(x for x in W3D['meshes'] if x['name']==m['name'])['pos'],float) if W3D else P;assert len(P3)==len(P)
        Fc=F[(F<nb0).all(1)];sf3=np.concatenate([P3[:nb0],P3[Fc].mean(1),(P3[Fc[:,[0,1]]].mean(1)),(P3[Fc[:,[1,2]]].mean(1)),(P3[Fc[:,[2,0]]].mean(1))])   # 컵 면 위 촘촘한 점
        yw,xw=np.nonzero(M&~BM&~SM);Pq=LinearNDInterpolator(px[:nb0],P3[:nb0])(np.stack([xw+.5,yw+.5],1));dw=np.full(len(xw),9.);hw=np.ones(len(xw))
        for sg in(-1,1):
            cp=P3[:nb0][P3[:nb0,0]*sg>0];ph=np.radians(np.linspace(208,WEND,200));dr=np.stack([sg*np.cos(ph),np.sin(ph),np.full(len(ph),WK)],1)
            ln_=cp[np.argmax(cp@dr.T,0)].copy()
            if WFIT:ln_=wirefit(ln_,sf3[sf3[:,0]*sg>0],WFIT)
            else:
              for _ in range(30):ln_[1:-1]=(ln_[:-2]+2*ln_[1:-1]+ln_[2:])/4
            s_=np.r_[0,np.cumsum(np.linalg.norm(np.diff(ln_,axis=0),axis=1))];si=np.linspace(0,s_[-1],1500);ln_=np.stack([np.interp(si,s_,ln_[:,k]) for k in range(3)],1)
            q=(Pq[:,0]*sg>0)&~np.isnan(Pq[:,0]);dq,iq=cKDTree(ln_).query(Pq[q]);dw[q]=dq;hw[q]=.03*np.clip(np.minimum(iq,1499-iq)/270,.02,1)**.6   # 양 끝은 가늘어지며 사라짐(옆으로 올라가는 쪽은 보는 방향마다 자리가 달라 그리지 않음)
        ws=dw<hw;WZ[yw[ws],xw[ws]]=True;tw=dw[ws]/hw[ws];pw=.4+.55*np.cos(np.pi/2*tw);pw[np.abs(tw-.78)<.07]=.1;H[yw[ws],xw[ws]]=pw;al|=WZ
    BB=np.zeros((N,N),bool)   # 브라 밑띠 아래 가장자리: 컵 위 가장자리와 같은 물결 레이스(띠는 그림에서 곧은 줄이라 그림 자리로 바로 계산)
    if BI and BM.any():
        vv=1-(Y+.5)/N;v0=np.where(vv<.5,BI['v0'][0],BI['v0'][1]);hB=(vv-v0)*BI['s']*10/cm;aB=((X+.5)/N-.02)*BI['s']*10/cm
        LB=Lp;tB=(aB/LB)%1;vcB=hB-Ap*(1-np.sin(np.pi*tB));sB,hbB,stB=edgepat(hB,vcB,(tB-.5)*LB,aB)
        GX=BI.get('gore');GM=BM&((X+.5)/N>GX[0]-.004)&((X+.5)/N<GX[1]+.004)&(vv<GX[2]+.004) if GX else np.zeros((N,N),bool);Bb=BM&~GM   # GM 가운데 이음 조각(물결 없음), Bb 밑띠
        BB=Bb&(hB<band+C(.33));H[BB]=hbB[BB];H[Bb&stB]=1;al&=~(BB&~sB)&((vcB>=0)|~Bb);solid=solid|(sB&BB);inb=inb|BB
        if GX:   # 가운데 이음: 가운데 세로 솔기(굵은 실 + 양옆 박음질 땀)
            dc=np.abs((X+.5)/N-GX[3])*BI['s']*10/cm;H[GM&(dc<C(.04))]=.95;H[GM&(np.abs(dc-C(.11))<C(.018))&((Y%C(.16))<C(.09))]=.8
    H[~THK]=.5
    # ── 색: 실 높이 → 밝기, 빛·그늘(왼쪽 위에서 비춤)
    Hs=ndimage.gaussian_filter(H,.9);sh=1+1.2*(Hs-np.roll(np.roll(ndimage.gaussian_filter(H,1.6),3,0),3,1))
    tone=np.clip(Hs,0,1)*.92
    col=(BASE[None,None]+(CORD-BASE)[None,None]*tone[...,None])
    col[~THK]=SATIN+((np.sin(X[~THK]*.9)+np.sin(Y[~THK]*.9))*4)[...,None]   # 끈: 새틴 결
    if SM.any():   # 어깨끈 새틴: 가운데 윤기, 양 가장자리 도톰한 테두리와 그 안쪽 박음질 골(그림 가로 .944~.981이 끈 폭, tools/may_lace_shape.py)
        tt=np.clip((X/N-.944)/.037,0,1)[SM];pr=.5+.32*np.sin(np.pi*tt);pr[(tt<.13)|(tt>.87)]=1;pr[(np.abs(tt-.18)<.03)|(np.abs(tt-.82)<.03)]=.22
        H[SM]=pr;col[SM]=SATIN*.8+(CORD-SATIN*.8)*pr[:,None]
    # ── 리본
    thick_v=THK[np.clip(px[:,1].astype(int),0,N-1),np.clip(px[:,0].astype(int),0,N-1)]
    if BI:   # 두 컵이 만나는 꼭짓점 앞 리본(tools/may_lace_shape.py가 만든 네모 판에 그림)
        bow(col,al,H,BI['bow'][0]*N,(1-BI['bow'][1])*N,C(.58));qv=np.zeros(len(P),bool);qv[m['laceBow']]=True;al[fmask(qv[F].all(1))&~BW]=False   # 리본 판: 리본 말고는 투명
    if 'bot' in m['name']:
        c=np.where((P[:,2]>0)&(np.abs(P[:,0])<.12)&thick_v)[0]
        if len(c):i=c[np.argmax(P[c,1])];bow(col,al,H,px[i,0],px[i,1]+C(2.0),C(.75))
    else:
        for sg in(-1,1):
            c=np.where((P[:,0]*sg>0)&thick_v)[0]
            if len(c):i=c[np.argmax(P[c,1])];bow(col,al,H,px[i,0],px[i,1]+C(1.9),C(.55))
    sh=1+1.2*(ndimage.gaussian_filter(H,.9)-np.roll(np.roll(ndimage.gaussian_filter(H,1.6),3,0),3,1))   # 리본까지 넣은 높이로 빛·그늘 다시
    col[BW]=np.array([86,84,92.])+(np.array([226,224,232.])-np.array([86,84,92.]))*np.clip(ndimage.gaussian_filter(H,.9),0,1)[BW][:,None]   # 리본: 밝은 새틴 + 어두운 테두리
    col=col*np.clip(sh,.68,1.3)[...,None]*(1-.25*GZ)[...,None]
    rng=np.random.default_rng(7);col=np.clip(col+(ndimage.gaussian_filter(rng.normal(0,1,(N,N)),8)*10)[...,None]+rng.normal(0,2.2,(N,N))[...,None],0,255)
    al&=M
    # ── 시스루: 그물 구멍은 반투명(살이 비침), 실은 불투명. 가장자리에서 1.1cm 넘게 들어간 안쪽과 팬티 가랑이는 안감을 댄 것처럼 덜 비침
    lin=np.clip((Dm-C(1.1))/C(.9),0,1);lin=lin*lin*(3-2*lin);lin[BM]=0
    if 'bot' in m['name']:
        g=np.clip((P[:,1].min()+.95-yq0)/.35,0,1);lin=np.maximum(lin,g)
    veil=AV+(AL-AV)*lin;af=veil+(1-veil)*np.clip(ndimage.gaussian_filter(H,.7)*2.2,0,1)
    af[~THK]=1;af[BW]=1;af[WZ]=1;af[inb&solid]=np.maximum(af[inb&solid],.95);af[~al]=0
    ia=ndimage.distance_transform_edt(~al,return_indices=True)[1];arr=col.astype(np.uint8)[ia[0],ia[1]]   # 투명 밖 색 번짐 막기
    Image.fromarray(np.dstack([arr,(af*255).astype(np.uint8)])).quantize(160,method=2,dither=Image.Dither.NONE).save(f'{OUT}/lace_{m["name"]}.png',optimize=True)   # 회색 160색 + 반투명(파일 크기 줄이기)
    print(m['name'],'1px=%.3fcm'%cm,'물결 %.1fpx'%Lp,'고리',len(loops),'띠 채움 %.0f%%'%(100*solid[inb&M].mean()))
