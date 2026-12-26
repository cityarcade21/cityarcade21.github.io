# 메이 레이스 속옷 모양 다듬기(2026-12-26 메이11, 사용자 "원본 사진과 비슷하게": 브라 밑띠·팬티 옆 천, 흠 고치기)
# 저장소 뿌리에서: python3 tools/may_lace_shape.py   (tools/may_lace_fit.sh가 메이 몸에 옮긴 뒤 부름. chars/mayparker/outfits/lace.json을 고쳐 씀)
#  ① 자료실 옷의 가로 끈(브라 등 끈·컵 사이 이음, 팬티 옆 끈)을 지움. 어깨끈은 남김(laceSatin: 무늬 없는 새틴)
#  ② 컵·팬티 앞뒤 조각을 고르게 폄(꼭지 자리 울퉁불퉁, 각진 아래 테두리, 가랑이 뭉침) → 살에서 MIN 이상 띄움
#  ③ 브라 밑띠: 가슴 밑 둘레를 따라 메이 몸 표면에 새 띠를 짬. 위 가장자리는 컵 아래 테두리를 따라가고(컵 사이는 이음), 옆·등은 어깨끈 끝 높이까지 올라감(날개)
#  ④ 팬티 옆 천: 앞 조각 위 모서리에서 뒤 조각 위 모서리까지 골반 옆을 도는 띠(가운데가 넓고 양 끝이 좁음)
#  새 조각은 laceBand(레이스 띠: 안감 없이 비침)로 표시 → tools/may_lace.py가 그림을 그릴 때 씀
import json,os,numpy as np
from scipy.spatial import cKDTree
D='chars/mayparker/';B=json.load(open(D+'maybare_game.json'));O=json.load(open(D+'outfits/lace.json'))
bb=next(m for m in B['meshes'] if m['name']=='body');BP=np.array(bb['pos'],float).reshape(-1,3);BF=np.array(bb['idx']).reshape(-1,3)
BSI=np.array(bb['skinIndex']).reshape(len(BP),-1);BSW=np.array(bb['skinWeight'],float).reshape(len(BP),-1);bn=[b['name'] for b in B['bones']]
arm=np.array([any(k in n for k in('upperarm','lowerarm','hand','index','middle','ring','pinky','thumb')) for n in bn])
TOR=(arm[BSI]*BSW).sum(1)<.35;TI=np.where(TOR)[0];bt=cKDTree(BP[TOR])   # 팔·손은 뺌(차렷 자세에서 손이 골반 옆에 있어 옆 천이 손을 따라감)
BFA=BF;BF=BF[TOR[BF].all(1)]
n_=6;bw=np.array([((a+.33)/n_,(c+.33)/n_,1-(a+.33)/n_-(c+.33)/n_) for a in range(n_) for c in range(n_-a)])
QA=np.einsum('kj,fjd->fkd',bw[::3],BP[BFA]).reshape(-1,3)   # 팔·어깨까지 넣은 몸 겉 점(어깨끈 길 찾기)
Q=np.einsum('kj,fjd->fkd',bw,BP[BF]).reshape(-1,3);fn=np.cross(BP[BF[:,1]]-BP[BF[:,0]],BP[BF[:,2]]-BP[BF[:,0]]);fn/=np.linalg.norm(fn,axis=1,keepdims=True)+1e-12;QN=np.repeat(fn,len(bw),0);qt=cKDTree(Q)
fnA=np.cross(BP[BFA[:,1]]-BP[BFA[:,0]],BP[BFA[:,2]]-BP[BFA[:,0]]);fnA/=np.linalg.norm(fnA,axis=1,keepdims=True)+1e-12;QNA=np.repeat(fnA,len(bw[::3]),0);qta=cKDTree(QA)
def clearA(P,mn):   # 팔·어깨까지 넣은 몸에서 mn 이상 띄움(어깨끈 가장자리)
    for _ in range(2):
        dd,jj=qta.query(P);h=((P-QA[jj])*QNA[jj]).sum(1);s=(h<mn)&(dd<.5);P[s]+=(mn-h[s])[:,None]*QNA[jj[s]]
    return P
def clear(P,mn,mx=None):   # 살에서 mn 이상(mx 이하) 띄움
    for _ in range(3):
        dd,jj=qt.query(P);h=((P-Q[jj])*QN[jj]).sum(1);s=(h<mn)&(dd<.8);P[s]+=(mn-h[s])[:,None]*QN[jj[s]]
        if mx is not None:s=(h>mx)&(dd<.8);P[s]-=(h[s]-mx)[:,None]*QN[jj[s]]
    return P
def islands(n,F):
    par=list(range(n))
    def find(a):
        while par[a]!=a:par[a]=par[par[a]];a=par[a]
        return a
    for f in F:par[find(f[0])]=find(f[1]);par[find(f[1])]=find(f[2])
    return np.array([find(i) for i in range(n)])
def load(m):
    n=len(m['pos']);return np.array(m['pos'],float).reshape(-1,3),np.array(m['uv'],float).reshape(-1,2),np.array(m['idx']).reshape(-1,3),np.array(m['skinIndex']).reshape(n,-1),np.array(m['skinWeight'],float).reshape(n,-1)
def keep(P,U,F,SI,SW,kv):   # 점 고르기(면도 함께)
    mp=-np.ones(len(P),int);mp[kv]=np.arange(kv.sum());F=F[kv[F].all(1)];return P[kv],U[kv],mp[F],SI[kv],SW[kv]
def smooth(P,F,it=14,lam=.5):   # 자리로 붙인 점끼리 고르게. 가장자리는 가장자리 이웃끼리, 꺾인 모서리(50° 넘게)는 고정
    key={};w=np.array([key.setdefault(tuple(np.round(p,3)),len(key)) for p in P]);nw=len(key);W=np.zeros((nw,3));np.add.at(W,w,P);c=np.bincount(w,minlength=nw);W/=c[:,None]
    E=np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]);E=np.sort(w[E],1);E=E[E[:,0]!=E[:,1]];ue,ct=np.unique(E,axis=0,return_counts=True)
    nb=[[] for _ in range(nw)];bnb=[[] for _ in range(nw)]
    for (a,b),k in zip(ue,ct):
        nb[a].append(b);nb[b].append(a)
        if k==1:bnb[a].append(b);bnb[b].append(a)
    pin=np.zeros(nw,bool)
    for i in range(nw):
        if len(bnb[i])==2:
            a,b=W[bnb[i][0]]-W[i],W[bnb[i][1]]-W[i];cs=a@b/(np.linalg.norm(a)*np.linalg.norm(b)+1e-12);pin[i]=cs>-np.cos(np.radians(50))
        elif len(bnb[i])>0:pin[i]=True
    for _ in range(it):
        Nw=W.copy()
        for i in range(nw):
            if pin[i]:continue
            q=bnb[i] if bnb[i] else nb[i]
            if q:Nw[i]=(1-lam)*W[i]+lam*W[q].mean(0)
        W=Nw
    return W[w]
def wts(P,K):   # 가까운 살 점 8개의 뼈 무게를 거리로 섞음(K개만 남김). 한 점 것만 쓰면 이웃 점끼리 무게가 튀어 자세를 잡을 때 끈·띠가 살에 들쭉날쭉 묻힘
    d,j=bt.query(P,8);w=1/(d+.02)**2;w/=w.sum(1,keepdims=True);nbn=len(bn);D=np.zeros((len(P),nbn))
    for k in range(8):
        jj=TI[j[:,k]]
        for c in range(BSI.shape[1]):np.add.at(D,(np.arange(len(P)),BSI[jj,c]),BSW[jj,c]*w[:,k])
    o=np.argsort(-D,1)[:,:K];sw=np.take_along_axis(D,o,1);return o,sw/(sw.sum(1,keepdims=True)+1e-9)
def radius(zc,y0,y1):   # (각도, 높이) → 몸통 겉 반지름
    s=TOR&(BP[:,1]>y0-.2)&(BP[:,1]<y1+.2);X=BP[s];th=np.arctan2(X[:,0],X[:,2]-zc);r=np.hypot(X[:,0],X[:,2]-zc);Rm=np.median(r)
    pts=np.concatenate([np.stack([(th+k)*Rm,X[:,1]],1) for k in(-2*np.pi,0,2*np.pi)]);rr=np.concatenate([r]*3);t=cKDTree(pts)
    def f(theta,y):
        d,j=t.query(np.stack([theta*Rm,y],1),6);w_=1/(d+.03)**2;return (rr[j]*w_).sum(1)/w_.sum(1)
    return f,Rm
def grid(nu,nv):
    F=[]
    for i in range(nu):
        for j in range(nv):a=i*(nv+1)+j;b=a+nv+1;F+=[[a,b,a+1],[a+1,b,b+1]]
    return np.array(F)
def scale(P,U,F):   # 그림 1칸(uv 1)의 실제 길이
    e=np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]);wl=np.linalg.norm(P[e[:,0]]-P[e[:,1]],axis=1);ul=np.linalg.norm(U[e[:,0]]-U[e[:,1]],axis=1);return float(np.median(wl[ul>1e-4]/ul[ul>1e-4]))
MINC=float(os.environ.get('MIN',.085));MINB=.035;MINS=.045   # 살에서 띄우는 높이: 컵·팬티, 새 띠(비치는 천이라 뜨면 틈이 보임), 어깨끈
for m in O['meshes']:
    if not m['name'].startswith('lace'):continue
    P,U,F,SI,SW=load(m);root=islands(len(P),F);kv=np.ones(len(P),bool);sat=np.zeros(len(P),bool);big=np.zeros(len(P),bool);top='top' in m['name']
    for r in np.unique(root):
        ix=root==r;fs=F[ix[F[:,0]]];ar=np.linalg.norm(np.cross(P[fs[:,1]]-P[fs[:,0]],P[fs[:,2]]-P[fs[:,0]]),axis=1).sum()/2
        if ar>.5:big[ix]=True
        else:
            kv[ix]=False
            if top and np.ptp(P[ix,1])>.5:sat[ix]=True   # 옛 어깨끈(지우되 등 쪽 끝 자리를 새 끈이 씀)
    SC=scale(P,U,F[big[F].all(1)])
    # 고르게 펴기(큰 조각만)
    bf=F[big[F].all(1)];ids=np.where(big)[0];mp=-np.ones(len(P),int);mp[ids]=np.arange(len(ids));X_=P[ids]
    for _ in range(6):X_=clear(smooth(X_,mp[bf],4),MINC)   # 조금 펴고 살 위로 올리기를 되풀이: 꼭지 위에 천이 고르게 얹힘(그물 일그러짐 줄임)
    if not top:
        lo=X_[:,1]<X_[:,1].min()+.3;X_[lo]=clear(X_[lo],MINC-.02,MINC)   # 가랑이 맨 아래: 살에 바짝(프릴처럼 벌어지던 곳)
    P[ids]=X_
    OS=P[sat];P,U,F,SI,SW=keep(P,U,F,SI,SW,kv);big=big[kv];satn=[];nold=len(P);newP=[];newU=[];newF=[];lastF=[];off=nold
    if top:
        # 브라 윗선을 깊게 팜(사용자 그림): 컵 꼭대기(바깥 위)에서 가운데 아래(컵 높이의 PLG)까지 살짝 처진 곡선 위쪽을 잘라 냄. 잘린 가장자리 점은 곡선 위로 옮겨 매끈하게
        PLG=float(os.environ.get('PLG',.34));PW=float(os.environ.get('PW',1.3));cl=P[big,1].min();Hc=np.ptp(P[big,1]);d=np.full(len(P),-1.)
        for sg in(-1,1):
            ix=np.where(big&(P[:,0]*sg>0))[0];q=P[ix];ia=np.argmax(q[:,1]);xa,ya=abs(q[ia,0]),q[ia,1];yg=cl+PLG*Hc;xg=np.abs(q[np.abs(q[:,1]-yg)<.06,0]).min()
            dd=q[:,1]-(yg+(ya-yg)*np.clip((np.abs(q[:,0])-xg)/(xa-xg),0,1)**PW);dd[np.abs(q[:,0])>=xa]=-1;d[ix]=dd
        ab=d>1e-4;mv={}
        for f in F[ab[F].any(1)&~ab[F].all(1)]:
            for a_,b_ in((f[0],f[1]),(f[1],f[2]),(f[2],f[0]),(f[1],f[0]),(f[2],f[1]),(f[0],f[2])):
                if not ab[a_] and ab[b_]:
                    s_=-d[a_]/(d[b_]-d[a_])
                    if a_ not in mv or s_<mv[a_][0]:mv[a_]=(s_,b_)
        P0,U0=P.copy(),U.copy()
        for a_,(s_,b_) in mv.items():P[a_]=P0[a_]+s_*(P0[b_]-P0[a_]);U[a_]=U0[a_]+s_*(U0[b_]-U0[a_])
        P,U,F,SI,SW=keep(P,U,F,SI,SW,~ab);big=big[~ab];nold=off=len(P);print('윗선: 가운데 높이 y %.2f(컵 아래 %.2f, 꼭대기 %.2f), 잘라 낸 점 %d'%(yg,cl,ya,ab.sum()))
        C=P[big];cl=C[:,1].min();ylo=cl-.15;zc=BP[TOR&(BP[:,1]>ylo)&(BP[:,1]<ylo+.6),2].mean();HS=.38*np.ptp(C[:,1])   # HS: 옆 날개 높이(컵 높이의 38%, 사용자가 그은 선: 컵 바깥 아래 모서리 높이에서 평평하게)
        th=np.degrees(np.arctan2(C[:,0],C[:,2]-zc));bins=np.arange(-180,181,3.);cm_=np.full(len(bins),np.nan);to=np.percentile(np.abs(th),99)   # to: 컵 바깥 끝 각도
        for k,b in enumerate(bins):   # 위 가장자리: 컵 아래 테두리를 따라가다 컵 바깥쪽에서는 컵 옆선을 타고 올라감(옆을 채움) → 등으로 가며 낮아짐
            s=np.abs(th-b)<2.5;a=abs(b)
            if s.any() and a<=to:cm_[k]=min(C[s,1].min()+.03,cl+.26+(HS-.26)*np.clip((a-(to-30))/30,0,1))
            elif to<a<=to+12:cm_[k]=cl+HS
            elif a<=135:cm_[k]=cl+HS
            elif a>=165:cm_[k]=ylo+.5
        yb=ylo+.5
        ok=~np.isnan(cm_);topy=np.interp(bins,bins[ok],cm_[ok]);topy=np.convolve(np.pad(topy,4,mode='edge'),np.ones(9)/9,'valid');topy=np.maximum(topy,ylo+.16)
        rf,Rm=radius(zc,ylo,topy.max());nu,nv=96,12;KS=min(1,.88/(np.pi*Rm/SC),.178/((topy.max()-ylo)/SC));m['laceBandK']=round(float(KS),4);m['laceBandInfo']={'v0':[.006,.816],'s':round(float(SC/KS),5),'zc':round(float(zc),4),'to':round(float(to),2),'ylo':round(float(ylo),4),'bins':bins.tolist(),'topy':[round(float(x),4) for x in topy]}   # laceBandInfo: 그림 그릴 때 띠 아래 물결·컵 아래 와이어 선·리본 자리를 찾는 값. 띠 그림은 KS배로 줄여 빈 자리(v 0~.19, .81~1)에 넣음
        for sg,v0 in((1,.006),(-1,.816)):
            t=np.linspace(0,np.pi,nu+1);ty=np.interp(np.degrees(t)*sg,bins,topy);pp=[];uu=[]
            for i in range(nu+1):
                for j in range(nv+1):
                    y=ty[i]-(ty[i]-ylo)*j/nv;pp.append([t[i]*sg,y]);uu.append([.02+t[i]*Rm/SC*KS,v0+(y-ylo)/SC*KS])
            pp=np.array(pp);r=rf(pp[:,0],pp[:,1])+MINB;newP.append(np.stack([r*np.sin(pp[:,0]),pp[:,1],zc+r*np.cos(pp[:,0])],1));newU.append(np.array(uu));newF.append(grid(nu,nv)+off);off+=len(pp)
        nband=off-nold
        # 가운데 이음: 두 컵 안쪽 아래 가장자리 사이(컵이 만나는 꼭짓점 아래 세모꼴로 살이 보이던 구멍)를 메우는 평평한 레이스 조각. 컵 가장자리 밑으로 4mm 넣어 겹침. 살에 붙이지 않고 두 컵 사이에 팽팽히 걸침
        ec={}
        for f in F[big[F].all(1)]:
            for a_,b_ in((f[0],f[1]),(f[1],f[2]),(f[2],f[0])):k_=(min(a_,b_),max(a_,b_));ec[k_]=ec.get(k_,0)+1
        bq=P[np.unique([v_ for e_,n_ in ec.items() if n_==1 for v_ in e_])];bq=np.stack([np.abs(bq[:,0]),bq[:,1],bq[:,2]],1);ap=bq[np.argmin(bq[:,0]+np.abs(bq[:,1]-yg)*.3)]   # ap: 두 컵이 만나는 꼭짓점
        ng,nc=18,8;ys=np.linspace(ap[1],cl,ng+1);gx=np.full(ng+1,np.nan);gz=np.full(ng+1,np.nan)
        for j,y in enumerate(ys):
            s=(np.abs(bq[:,1]-y)<.035)&(bq[:,0]<.6)&(bq[:,1]<=ap[1]+.005)
            if s.any():k_=np.where(s)[0][np.argmin(bq[s,0])];gx[j]=bq[k_,0];gz[j]=bq[k_,2]
        ok=~np.isnan(gx);gx=np.interp(ys,ys[ok][::-1],gx[ok][::-1]);gz=np.interp(ys,ys[ok][::-1],gz[ok][::-1])
        for _ in range(3):gx[1:-1]=(gx[:-2]+2*gx[1:-1]+gx[2:])/4;gz[1:-1]=(gz[:-2]+2*gz[1:-1]+gz[2:])/4
        gw=np.clip(gx+.04,.03,.4);s_=SC/KS;UG=(.875,.045);gp=[];gu=[]   # 아래로 갈수록 컵 가장자리를 따라 넓어져 옆 가장자리가 컵 밑에 숨음
        for j in range(ng+1):
            for i in range(nc+1):x=gw[j]*(2*i/nc-1);gp.append([x,ys[j],gz[j]-.012]);gu.append([UG[0]+x/s_,UG[1]+(ys[j]-cl)/s_])
        gp=clear(np.array(gp),MINB);newP.append(gp);newU.append(np.array(gu));newF.append(grid(ng,nc)[:,::-1]+off);off+=len(gp);nbm=off-nold
        m['laceBandInfo']['gore']=[round(UG[0]-.4/s_,4),round(UG[0]+.4/s_,4),round(UG[1]+(ap[1]-cl)/s_,4),UG[0]]
        # 리본: 꼭짓점 바로 앞에 세운 작은 네모 판(그림에서 리본만 남기고 투명). 면은 맨 뒤에 넣어 컵 위에 보이게
        kb=np.array([0,ap[1]-.03,ap[2]+.045]);tu=np.array([0,1,.3]);tu/=np.linalg.norm(tu);UB=(.87,.9)
        bp=np.array([kb+np.array([sx*.125,0,0])+tu*sy for sx,sy in((-1,-.135),(1,-.135),(1,.075),(-1,.075))]);bu=np.array([[UB[0]+sx*.125/s_,UB[1]+sy/s_] for sx,sy in((-1,-.135),(1,-.135),(1,.075),(-1,.075))])
        bowo=None;gore_note='가운데 이음: 꼭짓점 y %.2f z %.2f, 아래 y %.2f, 아래 폭 %.2f'%(ap[1],ap[2],cl,2*gw[-1])
        # 어깨끈: 컵 꼭대기에서 어깨를 넘어 등 날개 위까지 팽팽하게 당긴 끈(세로 평면에서 몸 겉을 따라 실을 당기듯 줄임 → 움푹한 곳은 건너 곧게)
        for sg in(-1,1):
            q=C[C[:,0]*sg>0];A=q[np.argmax(q[:,1])].copy();ob=OS[(OS[:,0]*sg>0)&(OS[:,2]<zc)];ob=ob[np.argmin(ob[:,1])];tb=np.arctan2(ob[0],ob[2]-zc);yB=np.interp(np.degrees(tb),bins,topy)-.05
            rB=rf(np.array([tb]),np.array([yB]))[0]+MINS;Bk=np.array([rB*np.sin(tb),yB,zc+rB*np.cos(tb)])
            e1=Bk-A;e1[1]=0;e1/=np.linalg.norm(e1);e2=np.array([0,1.,0]);nn=np.cross(e1,e2);c=(A+Bk)/2;c[1]=min(A[1],Bk[1])+.1
            s_=(np.abs((QA-c)@nn)<.06)&(QA[:,1]>Bk[1]-.3);a_=(QA[s_]-c)@e1;b_=(QA[s_]-c)@e2;ph=np.degrees(np.arctan2(b_,a_));rr=np.hypot(a_,b_)
            pb=np.arange(-40,221,2.);rs=np.full(len(pb),np.nan)
            for k,b in enumerate(pb):
                w_=np.abs((ph-b+180)%360-180)<1.5
                if w_.any():rs[k]=rr[w_].max()
            ok=~np.isnan(rs);rs=np.interp(pb,pb[ok],rs[ok]);surf=lambda f:np.interp(f,pb,rs)
            pol=lambda X:(np.degrees(np.arctan2((X-c)@e2,(X-c)@e1))%360,np.hypot((X-c)@e1,(X-c)@e2))
            fA,rA=pol(A[None]);fB,rB_=pol(Bk[None]);fA=fA[0];fB=fB[0]-360 if fB[0]>fA else fB[0]
            f=np.linspace(fA,fB,48);pa=np.stack([np.cos(np.radians(f)),np.sin(np.radians(f))],1)*(surf(f%360 if False else f)+MINS)[:,None];pa[0]=[(A-c)@e1,(A-c)@e2];pa[-1]=[(Bk-c)@e1,(Bk-c)@e2]
            for _ in range(6000):
                md=(pa[:-2]+pa[2:])/2;fm=np.degrees(np.arctan2(md[:,1],md[:,0]));fm=np.where(fm<-90,fm+360,fm);rm=np.hypot(md[:,0],md[:,1]);rn=np.maximum(rm,surf(fm)+MINS);pa[1:-1]=md*(rn/rm)[:,None]
            fm=np.degrees(np.arctan2(pa[:,1],pa[:,0]));fm=np.where(fm<-90,fm+360,fm);rm=np.hypot(pa[:,0],pa[:,1]);rn=np.minimum(rm,surf(fm)+MINS+np.where(pa[:,0]>.15,.006,.045));rn[1:-1]=(rn[:-2]+2*rn[1:-1]+rn[2:])/4;pa*=(rn/rm)[:,None]   # 당긴 끈이 앞·어깨에서는 살에서 0.7cm 넘게 뜨지 않게, 등 쪽은 살에 붙게
            sl=np.r_[0,np.cumsum(np.linalg.norm(np.diff(pa,axis=0),axis=1))];ns=70;si_=np.linspace(0,sl[-1],ns);pa=np.stack([np.interp(si_,sl,pa[:,0]),np.interp(si_,sl,pa[:,1])],1)
            cen=c+pa[:,:1]*e1+pa[:,1:]*e2
            ca=C[np.argmin(np.linalg.norm(C-(A+np.array([-sg*.04,-.16,0])),axis=1))].copy();ra=np.array([ca[0],0,ca[2]-zc]);ca+=ra/np.linalg.norm(ra)*.012;cen=np.vstack([ca,cen]);ns+=1   # 컵 꼭대기 안으로 1.6cm 겹쳐 박음
            tg=np.gradient(cen,axis=0);tg/=np.linalg.norm(tg,axis=1,keepdims=True);nr=QNA[qta.query(cen)[1]].copy()   # 끈 면을 살결을 따라 눕힘(어깨 위에서 한쪽 가장자리가 살에 묻히고 다른 쪽이 뜨던 것)
            for _ in range(25):nr[1:-1]=(nr[:-2]+2*nr[1:-1]+nr[2:])/4
            nr/=np.linalg.norm(nr,axis=1,keepdims=True)+1e-9
            cr=np.cross(tg,nr);cr/=np.linalg.norm(cr,axis=1,keepdims=True)+1e-9;cr*=np.where(cr@nn<0,-1,1)[:,None]
            for _ in range(25):cr[1:-1]=(cr[:-2]+2*cr[1:-1]+cr[2:])/4
            cr/=np.linalg.norm(cr,axis=1,keepdims=True)+1e-9
            pp=(cen[:,None,:]+cr[:,None,:]*(np.array([-1,-.5,0,.5,1])*.05)[None,:,None]).reshape(-1,3)
            for _ in range(2):   # 가장자리가 살에 묻히는 곳은 끈 단면을 통째로 들어 올림(점마다 따로 밀면 가장자리가 울퉁불퉁해짐). 올린 높이는 끈을 따라 고르게
                dd_,jj_=qta.query(pp);h_=((pp-QA[jj_])*QNA[jj_]).sum(1);lf=np.where(dd_<.5,np.clip(MINS-h_,0,None),0).reshape(-1,5).max(1)
                for _ in range(8):lf[1:-1]=np.maximum(lf[1:-1],(lf[:-2]+2*lf[1:-1]+lf[2:])/4)
                pp+=np.repeat(nr*lf[:,None],5,0)
            newP.append(pp);newU.append(np.array([[.944+.037*j/4,.02+.018*i/ns] for i in range(ns) for j in range(5)]));newF.append(grid(ns-1,4)+off);satn+=list(range(off,off+len(pp)));off+=len(pp)   # 그림은 새틴 칸 안쪽(줄무늬가 생기지 않게 한 방향으로만)
            print('어깨끈 %+d: 길이 %.2f, 컵 꼭대기 y %.2f → 등 y %.2f'%(sg,sl[-1],A[1],Bk[1]))
        newP.append(bp);newU.append(bu);lastF.append(np.array([[0,1,2],[0,2,3]])+off);m['laceBow']=list(range(off,off+4));m['laceBandInfo']['bow']=list(UB);off+=4;print(gore_note)
        print('밑띠: 아래 y %.2f, 등 위 y %.2f, 둘레 반지름 %.2f, 그림 길이 %.2f'%(ylo,yb,Rm,np.pi*Rm/SC))
    else:
        rt=islands(len(P),F);fr=[r for r in np.unique(rt) if P[rt==r,2].mean()>0][0];U[rt==fr]=np.stack([(U[rt==fr,0]-.5)*.94+.5,U[rt==fr,1]*.94],1);W_=.2;nv=8   # 앞 조각 그림을 6% 줄여 뒤 조각과 떼어 놓음(그림에서 뒤 조각 가랑이 끝이 앞 조각 허리 물결 레이스와 맞닿아 밝은 색이 번짐)
          # 옆 천: 폭 2cm로 끝까지 고르게(사용자가 그은 두 선)
        ya=P[:,1].max();zc=BP[TOR&(BP[:,1]>ya-.5)&(BP[:,1]<ya+.1),2].mean();rf,Rm=radius(zc,ya-.7,ya+.1)
        for sg,u0 in((1,.015),(-1,.895)):
            a=P[rt==fr];b=P[rt!=fr];pf=a[np.argmax(a[:,0]*sg+a[:,1]*.3)];pb=b[np.argmax(b[:,0]*sg+b[:,1]*.3)]
            tf=np.arctan2(pf[0],pf[2]-zc);tb_=np.arctan2(pb[0],pb[2]-zc)
            def ext(X,t0,dr):   # 조각 모서리에서 조각 안쪽으로 위 가장자리를 따라감: 조각 높이가 띠 폭을 넘는 곳까지(띠 아래 선이 다리 구멍 선과 만남)
                th=np.arctan2(X[:,0],X[:,2]-zc);o_=[]
                for k in range(1,60):
                    t=t0+dr*k*.012;q=np.abs(th-t)<.016
                    if not q.any():break
                    o_.append((t,X[q,1].max()+.02,X[q,1].min()+.025))
                    if np.ptp(X[q,1])>W_+.05:break
                return o_
            path=ext(a,tf,-sg)[::-1]+[(tf+(tb_-tf)*i/60,pf[1]+(pb[1]-pf[1])*i/60+.02,9.) for i in range(61)]+ext(b,tb_,sg)
            path=np.array(path);path[1:-1,1]=(path[:-2,1]+2*path[1:-1,1]+path[2:,1])/4;nu=len(path)-1
            sl=np.r_[0,np.cumsum(np.hypot(np.diff(path[:,0])*Rm,np.diff(path[:,1])))];pp=[];uu=[]
            for i in range(nu+1):
                y1_=path[i,1];y0_=y1_-W_;y1_=max(y0_,min(y1_,path[i,2]))   # 조각과 겹치는 곳은 다리 구멍 선 아래만(두 겹으로 짙어지지 않게)
                for j in range(nv+1):y_=y1_-(y1_-y0_)*j/nv;pp.append([path[i,0],y_]);uu.append([u0+(path[i,1]-y_)/SC,.04+sl[i]/SC])
            pp=np.array(pp);r=rf(pp[:,0],pp[:,1])+MINB;newP.append(np.stack([r*np.sin(pp[:,0]),pp[:,1],zc+r*np.cos(pp[:,0])],1));newU.append(np.array(uu));newF.append(grid(nu,nv)+off);off+=len(pp)
            print('옆 천 %+d: 앞 모서리 y %.2f → 뒤 모서리 y %.2f, 길이 %.2f(앞뒤 조각 안으로 이은 것 포함)'%(sg,pf[1],pb[1],sl[-1]))
    NP=np.concatenate(newP);nb_=nband if top else len(NP);nbm=nbm if top else nb_;NP[:nb_]=clear(NP[:nb_],MINB,MINB+.015);si,sw=wts(NP,SI.shape[1])
    P=np.concatenate([P,NP]);U=np.concatenate([U,np.concatenate(newU)]);F=np.concatenate([np.concatenate(newF),F]+lastF);SI=np.concatenate([SI,si]);SW=np.concatenate([SW,sw])
    assert len(SI)==len(P)==len(U)   # 면은 새 띠를 먼저 넣음(반투명: 컵이 띠 위에 겹쳐 보이게)
    m['pos']=P.round(4).tolist();m['uv']=U.round(5).tolist();m['idx']=F.ravel().tolist();m['skinIndex']=SI.ravel().astype(int).tolist();m['skinWeight']=SW.round(4).ravel().tolist()
    m['laceBand']=[nold,nbm];m['laceSatin']=satn
    print(m['name'],'점',len(P),'면',len(F),'uv',U.min(0).round(3),U.max(0).round(3))
json.dump(O,open(D+'outfits/lace.json','w'),separators=(',',':'))
