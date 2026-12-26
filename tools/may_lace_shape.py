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
BF=BF[TOR[BF].all(1)]
n_=6;bw=np.array([((a+.33)/n_,(c+.33)/n_,1-(a+.33)/n_-(c+.33)/n_) for a in range(n_) for c in range(n_-a)])
Q=np.einsum('kj,fjd->fkd',bw,BP[BF]).reshape(-1,3);fn=np.cross(BP[BF[:,1]]-BP[BF[:,0]],BP[BF[:,2]]-BP[BF[:,0]]);fn/=np.linalg.norm(fn,axis=1,keepdims=True)+1e-12;QN=np.repeat(fn,len(bw),0);qt=cKDTree(Q)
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
def wts(P,K):   # 가까운 살 점의 뼈 무게(K개)
    j=TI[bt.query(P)[1]];si=BSI[j];sw=BSW[j]
    if si.shape[1]<K:si=np.pad(si,((0,0),(0,K-si.shape[1])));sw=np.pad(sw,((0,0),(0,K-sw.shape[1])))
    o=np.argsort(-sw,1)[:,:K];si=np.take_along_axis(si,o,1);sw=np.take_along_axis(sw,o,1);return si,sw/(sw.sum(1,keepdims=True)+1e-9)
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
MINC=float(os.environ.get('MIN',.085));MINB=.07
for m in O['meshes']:
    if not m['name'].startswith('lace'):continue
    P,U,F,SI,SW=load(m);root=islands(len(P),F);kv=np.ones(len(P),bool);sat=np.zeros(len(P),bool);big=np.zeros(len(P),bool);top='top' in m['name']
    for r in np.unique(root):
        ix=root==r;fs=F[ix[F[:,0]]];ar=np.linalg.norm(np.cross(P[fs[:,1]]-P[fs[:,0]],P[fs[:,2]]-P[fs[:,0]]),axis=1).sum()/2
        if ar>.5:big[ix]=True
        elif top and np.ptp(P[ix,1])>.5:sat[ix]=True
        else:kv[ix]=False
    SC=scale(P,U,F[big[F].all(1)])
    # 고르게 펴기(큰 조각만)
    bf=F[big[F].all(1)];ids=np.where(big)[0];mp=-np.ones(len(P),int);mp[ids]=np.arange(len(ids));P[ids]=clear(smooth(clear(smooth(P[ids],mp[bf],10),MINC),mp[bf],3),MINC)
    P,U,F,SI,SW=keep(P,U,F,SI,SW,kv);sat=sat[kv];big=big[kv];nold=len(P);newP=[];newU=[];newF=[];off=nold
    if top:
        # 어깨끈 그림 자리를 작은 칸으로 옮김(새 띠 자리와 겹치지 않게)
        rt=islands(len(P),F)
        for k,r in enumerate(np.unique(rt[sat])):
            ix=rt==r;u=U[ix];U[ix]=np.stack([.935+(u[:,0]-u[:,0].min())/(np.ptp(u[:,0])+1e-9)*.05,.012+(u[:,1]-u[:,1].min())/(np.ptp(u[:,1])+1e-9)*.03],1)   # 새틴 한 칸(오른쪽 아래 구석)
        C=P[big];ylo=C[:,1].min()-.12;zc=BP[TOR&(BP[:,1]>ylo)&(BP[:,1]<ylo+.6),2].mean()
        th=np.degrees(np.arctan2(C[:,0],C[:,2]-zc));bins=np.arange(-180,181,3.);cm_=np.full(len(bins),np.nan)
        for k,b in enumerate(bins):
            s=np.abs(th-b)<2.5
            if s.any():cm_[k]=min(C[s,1].min()+.03,C[:,1].min()+.26)
        S=P[sat];sb=S[S[:,2]<zc];ys=[];ts=[]
        for sg in(-1,1):
            q=sb[sb[:,0]*sg>0]
            if len(q):i=np.argmin(q[:,1]);ys.append(q[i,1]);ts.append(abs(np.degrees(np.arctan2(q[i,0],q[i,2]-zc))))
        yb=ylo+.34;cm_[np.abs(bins)>=110]=yb   # 옆·등 날개 3.4cm
        rt=islands(len(P),F)   # 어깨끈 뒤쪽을 날개 위 가장자리까지 늘림
        for r in np.unique(rt[sat]):
            ix=np.where((rt==r)&(P[:,2]<zc))[0];yh=P[rt==r,1].max();yl=P[ix,1].min();P[ix,1]=yh-(yh-P[ix,1])*(yh-(yb-.04))/(yh-yl);P[ix]=clear(P[ix],MINB,MINB+.03)
        ok=~np.isnan(cm_);topy=np.interp(bins,bins[ok],cm_[ok]);topy=np.convolve(np.pad(topy,2,mode='edge'),np.ones(5)/5,'valid');topy=np.maximum(topy,ylo+.16)
        rf,Rm=radius(zc,ylo,topy.max());nu,nv=84,8;KS=min(1,.88/(np.pi*Rm/SC),.178/((topy.max()-ylo)/SC));m['laceBandK']=round(float(KS),4)   # 띠 그림은 KS배로 줄여 빈 자리(v 0~.19, .81~1)에 넣음
        for sg,v0 in((1,.006),(-1,.816)):
            t=np.linspace(0,np.pi,nu+1);ty=np.interp(np.degrees(t)*sg,bins,topy);pp=[];uu=[]
            for i in range(nu+1):
                for j in range(nv+1):
                    y=ty[i]-(ty[i]-ylo)*j/nv;pp.append([t[i]*sg,y]);uu.append([.02+t[i]*Rm/SC*KS,v0+(y-ylo)/SC*KS])
            pp=np.array(pp);r=rf(pp[:,0],pp[:,1])+MINB;newP.append(np.stack([r*np.sin(pp[:,0]),pp[:,1],zc+r*np.cos(pp[:,0])],1));newU.append(np.array(uu));newF.append(grid(nu,nv)+off);off+=len(pp)
        print('밑띠: 아래 y %.2f, 등 위 y %.2f, 둘레 반지름 %.2f, 그림 길이 %.2f'%(ylo,yb,Rm,np.pi*Rm/SC))
    else:
        rt=islands(len(P),F);fr=[r for r in np.unique(rt) if P[rt==r,2].mean()>0][0];W_=.24;w0=.07;nu,nv=30,6
        ya=P[:,1].max();zc=BP[TOR&(BP[:,1]>ya-.5)&(BP[:,1]<ya+.1),2].mean();rf,Rm=radius(zc,ya-.6,ya+.1)
        for sg,u0 in((1,.015),(-1,.895)):
            a=P[rt==fr];b=P[rt!=fr];pf=a[np.argmax(a[:,0]*sg+a[:,1]*.3)];pb=b[np.argmax(b[:,0]*sg+b[:,1]*.3)]
            tf=np.arctan2(pf[0],pf[2]-zc);tb_=np.arctan2(pb[0],pb[2]-zc);pp=[];uu=[]
            for i in range(nu+1):
                u=i/nu;t=tf+(tb_-tf)*u;yt=pf[1]+(pb[1]-pf[1])*u+.02;w=w0+(W_-w0)*np.sin(np.pi*u)
                for j in range(nv+1):pp.append([t,yt-w*j/nv]);uu.append([u0+w*j/nv/SC,.04+abs(t-tf)*Rm/SC])
            pp=np.array(pp);r=rf(pp[:,0],pp[:,1])+MINB;newP.append(np.stack([r*np.sin(pp[:,0]),pp[:,1],zc+r*np.cos(pp[:,0])],1));newU.append(np.array(uu));newF.append(grid(nu,nv)+off);off+=len(pp)
            print('옆 천 %+d: 앞 모서리 y %.2f → 뒤 모서리 y %.2f, 길이 %.2f'%(sg,pf[1],pb[1],abs(tb_-tf)*Rm))
    NP=clear(np.concatenate(newP),MINB,MINB+.02);si,sw=wts(NP,SI.shape[1])
    P=np.concatenate([P,NP]);U=np.concatenate([U,np.concatenate(newU)]);F=np.concatenate([np.concatenate(newF),F]);SI=np.concatenate([SI,si]);SW=np.concatenate([SW,sw])
    assert len(SI)==len(P)==len(U)   # 면은 새 띠를 먼저 넣음(반투명: 컵이 띠 위에 겹쳐 보이게)
    m['pos']=P.round(4).tolist();m['uv']=U.round(5).tolist();m['idx']=F.ravel().tolist();m['skinIndex']=SI.ravel().astype(int).tolist();m['skinWeight']=SW.round(4).ravel().tolist()
    m['laceBand']=[nold,len(P)-nold];m['laceSatin']=np.where(sat)[0].tolist()
    print(m['name'],'점',len(P),'면',len(F),'uv',U.min(0).round(3),U.max(0).round(3))
json.dump(O,open(D+'outfits/lace.json','w'),separators=(',',':'))
