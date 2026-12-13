# 비키니 천 옮겨 입히기(2026-12-13 비키니6, 사용자 "비키니패치" = 비키니2의 진짜 천 홀터 비키니를 릴스 인물에게).
# 케이 몸(room1009/outfits/base.json)에 맞춘 천(room1009/outfits/halter.json)을 그림 좌표(UV)로 다른 몸에 옮긴다.
# MakeHuman 몸은 모두 같은 그림 좌표를 쓰므로, 천의 점마다 '케이 몸 위 가장 가까운 자리의 UV + 몸에서 떨어진 거리'를 재고
# 대상 몸(swim_build.py가 만든 _swim/<id>/m.json의 body, NOPAINT=1로 칠하지 않은 몸)에서 같은 UV 자리를 찾아 그 위에 같은 거리로 띄운다.
# 뼈 무게는 대상 몸의 그 자리 무게를 섞어 쓴다(몸과 똑같이 움직임).
# python3 -I tools/characters/swim_cloth.py <대상 m.json> <색 r,g,b> [천 json=room1009/outfits/halter.json] [기준 몸=room1009/outfits/base.json]
import sys,json,os,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from surf import Surf,taut,strip,wsmooth
from PIL import Image
from scipy.spatial import cKDTree
R=os.path.dirname(os.path.abspath(__file__));ROOT=os.path.abspath(os.path.join(R,'../..'))
TGT,COLS=sys.argv[1],sys.argv[2];CL=sys.argv[3] if len(sys.argv)>3 else os.path.join(ROOT,'room1009/outfits/halter.json');SRC=sys.argv[4] if len(sys.argv)>4 else os.path.join(ROOT,'room1009/outfits/base.json')
OFF=float(os.environ.get('OFF','0'))   # 더 띄울 거리(몸이 천을 뚫고 나오면 조금 올림)
A=lambda v,c:np.array(v,float).reshape(-1,c)
def body(M):return [m for m in M['meshes'] if m['name']=='body'][0]
S=body(json.load(open(SRC)));SP,SU,SI=A(S['pos'],3),A(S['uv'],2),np.array(S['idx'],int).reshape(-1,3)
C=json.load(open(CL));c=C['meshes'][0];CP=A(c['pos'],3)
T=json.load(open(TGT));tb=body(T);TP,TU,TI=A(tb['pos'],3),A(tb['uv'],2),np.array(tb['idx'],int).reshape(-1,3)
TSI,TSW=np.array(tb['skinIndex'],int).reshape(-1,4),np.array(tb['skinWeight'],float).reshape(-1,4)
def vnorm(P,I):
    n=np.zeros_like(P);f=np.cross(P[I[:,1]]-P[I[:,0]],P[I[:,2]]-P[I[:,0]]);[np.add.at(n,I[:,k],f) for k in range(3)];return n/(np.linalg.norm(n,axis=1,keepdims=True)+1e-12)
SN=vnorm(SP,SI);TN=vnorm(TP,TI)
def closest_on_tri(p,a,b,c):   # 점-삼각형 가장 가까운 점의 무게중심 좌표(여러 개 한꺼번에)
    ab,ac,ap=b-a,c-a,p-a;d00=(ab*ab).sum(1);d01=(ab*ac).sum(1);d11=(ac*ac).sum(1);d20=(ap*ab).sum(1);d21=(ap*ac).sum(1);den=d00*d11-d01*d01+1e-12
    v=(d11*d20-d01*d21)/den;w=(d00*d21-d01*d20)/den;v=np.clip(v,0,1);w=np.clip(w,0,1);s=v+w;k=s>1;v[k]/=s[k];w[k]/=s[k];return np.stack([1-v-w,v,w],1)
# 1) 천의 점 → 케이 몸 위 가장 가까운 자리(후보: 가까운 몸 점 8개에 붙은 삼각형)
vt=[[] for _ in range(len(SP))]
for f,(i,j,k) in enumerate(SI):vt[i].append(f);vt[j].append(f);vt[k].append(f)
_,nn=cKDTree(SP).query(CP,8);bestF=np.zeros(len(CP),int);bestB=np.zeros((len(CP),3));bestD=np.full(len(CP),np.inf)
cand=[sorted({f for v in row for f in vt[v]}) for row in nn];L=max(len(x) for x in cand);CF=np.array([x+[x[-1]]*(L-len(x)) for x in cand])
for j in range(L):
    F=CF[:,j];a,b,cc=SP[SI[F,0]],SP[SI[F,1]],SP[SI[F,2]];bc=closest_on_tri(CP,a,b,cc);q=bc[:,:1]*a+bc[:,1:2]*b+bc[:,2:]*cc;d=np.linalg.norm(CP-q,axis=1);k=d<bestD
    bestD[k],bestF[k],bestB[k]=d[k],F[k],bc[k]
F=bestF;q=(bestB[:,:,None]*SP[SI[F]]).sum(1);nq=(bestB[:,:,None]*SN[SI[F]]).sum(1);nq/=np.linalg.norm(nq,axis=1,keepdims=True)
dist=((CP-q)*nq).sum(1);uv=(bestB[:,:,None]*SU[SI[F]]).sum(1)
# 2) UV → 대상 몸 삼각형(UV 평면에서 그 점을 품는 삼각형, 없으면 가장 가까운 것)
tc=TU[TI].mean(1);kd=cKDTree(tc);_,cn=kd.query(uv,24);G=np.zeros(len(uv),int);GB=np.zeros((len(uv),3));gd=np.full(len(uv),np.inf)
for j in range(cn.shape[1]):
    f=cn[:,j];a,b,cc=TU[TI[f,0]],TU[TI[f,1]],TU[TI[f,2]];v0,v1,v2=b-a,cc-a,uv-a;d00=(v0*v0).sum(1);d01=(v0*v1).sum(1);d11=(v1*v1).sum(1);d20=(v2*v0).sum(1);d21=(v2*v1).sum(1);den=d00*d11-d01*d01+1e-14
    v=(d11*d20-d01*d21)/den;w=(d00*d21-d01*d20)/den;u=1-v-w;out=np.maximum(0,-np.minimum(np.minimum(u,v),w));k=out<gd
    gd[k],G[k],GB[k]=out[k],f[k],np.stack([u,v,w],1)[k]
GB=np.clip(GB,0,None);GB/=GB.sum(1,keepdims=True);print('UV 밖 점',int((gd>1e-3).sum()),'/',len(uv))
tq=(GB[:,:,None]*TP[TI[G]]).sum(1);tn=(GB[:,:,None]*TN[TI[G]]).sum(1);tn/=np.linalg.norm(tn,axis=1,keepdims=True)
MIND=float(os.environ.get('MIND','0.035'))   # 몸에 너무 붙은 천은 이만큼은 띄움(살이 점처럼 비치는 것 막기)
NP=tq+tn*(np.maximum(dist,MIND)+OFF)[:,None]
# 2-1) 물결 펴기: 가슴 모양이 케이와 다른 몸에서 컵 테두리가 물결치는 것을 막음
CI0=np.array(c['idx'],int).reshape(-1,3);ed=np.concatenate([CI0[:,[0,1]],CI0[:,[1,2]],CI0[:,[2,0]]]);ed=np.unique(np.sort(ed,1),axis=0)
deg=np.bincount(ed.ravel(),minlength=len(NP)).astype(float)[:,None]+1e-9
hh=np.maximum(dist,MIND)+OFF   # 몸 위 자리(tq)는 그대로 두고 몸에서 떨어진 높이만 이웃 평균으로 고르게(테두리가 주름지지 않게)
for _ in range(int(os.environ.get('SMOOTH','80'))):
    a=np.zeros(len(hh));np.add.at(a,ed[:,0],hh[ed[:,1]]);np.add.at(a,ed[:,1],hh[ed[:,0]]);hh=np.maximum(.5*hh+.5*a/deg[:,0],MIND)
NP=tq+tn*hh[:,None]
# 2-2) 끈 반듯하게(2026-12-13 사용자 "끈도 반듯하게"): 케이 천 모양(CP, 끈이 반듯함)은 그대로 두고 '옮긴 차이'(NP-CP)만 크게 고르게 펴서 더함.
#   차이는 몸 모양 차이라 천천히 변하는 값이고, 자잘한 꺾임(UV 옮김에서 생긴 들쭉날쭉)은 펴서 사라진다. 같은 자리의 겹친 점은 함께 움직임.
DS=int(os.environ.get('DSMOOTH','2000'))
if DS:
    gi=np.unique(CP.round(4),axis=0,return_inverse=True)[1].ravel();gn=np.bincount(gi).astype(float)[:,None]
    D=NP-CP;bad=gd>1e-3
    # 엉뚱한 자리로 옮겨진 점 찾기: 줄인 몸은 그림 이음매를 가로지르는 삼각형이 있어 그 안에 든 점은 멀리 튄다(픽시 컵 위쪽이 계단처럼 뜯겨 보임).
    #   옮긴 차이가 이웃 평균과 OUTL보다 많이 다르면 튄 점으로 보고 이웃 값으로 메움(2번 되풀이)
    nav=lambda V:(lambda a:(np.add.at(a,ed[:,0],V[ed[:,1]]),np.add.at(a,ed[:,1],V[ed[:,0]]),a/deg)[2])(np.zeros_like(V))
    for _ in range(2):
        Dn=D.copy()
        for _ in range(40):Dn[bad]=nav(Dn)[bad]
        Ds=Dn.copy()
        for _ in range(12):Ds=.5*Ds+.5*nav(Ds)
        bad=bad|(np.linalg.norm(Dn-Ds,axis=1)>float(os.environ.get('OUTL','0.06')))
    print('튄 점',int(bad.sum()))
    if bad.any():   # 그림 좌표가 대상 몸 삼각형 밖에 떨어진 점(이음매 근처 몇 개)은 엉뚱한 자리로 가므로 이웃 값으로 메우고 시작(안 그러면 가랑이에 뾰족한 조각이 남음)
        for _ in range(60):a=np.zeros_like(D);np.add.at(a,ed[:,0],D[ed[:,1]]);np.add.at(a,ed[:,1],D[ed[:,0]]);D[bad]=(a/deg)[bad]
    for _ in range(DS):
        a=np.zeros_like(D);np.add.at(a,ed[:,0],D[ed[:,1]]);np.add.at(a,ed[:,1],D[ed[:,0]]);D=.5*D+.5*a/deg
        s=np.zeros((gn.shape[0],3));np.add.at(s,gi,D);D=(s/gn)[gi]
    NP=CP+D;h=((NP-tq)*tn).sum(1);NP=NP+tn*np.maximum(0,MIND-h)[:,None]   # 펴다가 몸 속으로 들어간 점은 다시 띄움
# 2-3) 몸에 다시 붙이기(2026-12-14 안어색개선): 2-2는 케이 천 모양에 '고르게 편 차이'만 더하므로 몸 모양이 케이와 많이 다른 곳(세리나 엉덩이·가슴, 베스 가슴)에서
#   천이 몸에서 2~3cm 떠 껍데기처럼 보였다 → 점마다 대상 몸 면까지의 진짜 거리를 재서 케이에서 떠 있던 만큼(dist)만 뜨게 몸 법선 쪽으로 옮긴다.
#   옮기는 양은 이웃끼리 조금 고르게 해서(HUGS) 새 톱니가 생기지 않게 하고, 끝에 몸 속으로 든 점만 다시 띄운다. HUG=0이면 끔
HUG=int(os.environ.get('HUG','12'));HSTEP=float(os.environ.get('HSTEP','0.4'))
if HUG:
    TS=Surf(TP,TI);want=np.maximum(dist,MIND)+OFF
    gi=np.unique(CP.round(4),axis=0,return_inverse=True)[1].ravel();gn=np.bincount(gi).astype(float)[:,None]
    def same(V):s_=np.zeros((gn.shape[0],V.shape[1]));np.add.at(s_,gi,V);return (s_/gn)[gi]   # 같은 자리에 겹친 점(이음매)은 함께 움직임
    def avg(V):a_=np.zeros_like(V);np.add.at(a_,ed[:,0],V[ed[:,1]]);np.add.at(a_,ed[:,1],V[ed[:,0]]);return a_/deg
    # 골을 건너는 천(엉덩이 골·가랑이: 케이에서 몸에서 BR보다 멀리 떠 있던 곳)은 몸에 붙이지 않는다(붙이면 골 속으로 끌려 들어가 가운데가 갈라짐).
    #   그 자리는 둘레의 붙인 점들이 옮겨 간 만큼을 고르게 이어받는다.
    br=same((dist>float(os.environ.get('BR','0.045')))[:,None].astype(float))[:,0]>0
    for _ in range(3):br=avg(br[:,None].astype(float))[:,0]>0   # 둘레 3칸 넓힘
    for it in range(HUG):
        _,n_,sd,_,_=TS.closest(NP);mv=n_*(want-sd)[:,None]
        for _ in range(int(os.environ.get('HUGS','12'))):mv=same(.5*mv+.5*avg(mv))
        m0=mv.copy()
        for _ in range(int(os.environ.get('BRS','60'))):mv=same(.5*mv+.5*avg(mv));mv[~br]=m0[~br]   # 골 건너는 곳만 훨씬 많이 고르게(양쪽으로 벌어지는 힘이 서로 지워짐)
        NP=NP+mv*(HSTEP if it<HUG-3 else 1)   # 멀리서 한 번에 붙이면 가까운 면이 점마다 달라 가장자리가 물결침(몸이 케이와 많이 다른 픽시) → 조금씩 다가가고 마지막 3번만 끝까지
    _,n_,sd,_,_=TS.closest(NP);NP=NP+n_*np.maximum(0,MIND-sd)[:,None];_,_,sd,_,_=TS.closest(NP)
    print('몸에 붙임: 천 높이 %.3f~%.3f(케이 원본 %.3f~%.3f), 평균 차이 %.4f, 골 건너는 점 %d'%(sd.min(),sd.max(),want.min(),want.max(),np.abs(sd-want)[~br].mean(),br.sum()))
    # 2-3b) 가랑이 밑 다듬기: 몸 그림의 이음매가 가랑이를 지나서 옮긴 천 가장자리가 들쭉날쭉해짐 → 팬티 맨 아래(CRH 높이 안)만 자리를 이웃 평균으로 고르게 한 뒤 다시 몸에 붙임
    CRN=int(os.environ.get('CROTCH','14'))
    if CRN:
        lowm=CP[:,1]<CP[:,1].min()+3.0;y0=NP[lowm,1].min();wz=np.clip(1-(NP[:,1]-y0)/float(os.environ.get('CRH','0.9')),0,1)*lowm;wz=(wz*wz*(3-2*wz))[:,None]
        for _ in range(CRN):NP=NP+wz*(same(.5*NP+.5*avg(NP))-NP)
        for it in range(2):
            _,n_,sd,_,_=TS.closest(NP);mv=n_*(want-sd)[:,None]*wz;mv[br]=0
            for _ in range(4):mv=same(.5*mv+.5*avg(mv))
            NP=NP+mv
        _,n_,sd,_,_=TS.closest(NP);NP=NP+n_*np.maximum(0,MIND-sd)[:,None]
    # 2-4) 목끈(halter_neck.py가 만든 띠, neck0부터)은 이 몸 위에서 다시 팽팽하게 당겨 만든다(옮겨 온 띠는 목 굵기·어깨 높이가 달라 구불거림)
    RB=None
    if 'neck0' in c:
        k0=c['neck0'];cs=.5*(CP[k0::2]+CP[k0+1::2]);cl0=.5*(NP[k0::2]+NP[k0+1::2]);ne=int(os.environ.get('NEND','6'))
        # 띠의 두 끝(컵 꼭대기 속에 겹친 부분)은 그 자리 컵 천이 옮겨 간 만큼 따라가게 해서 컵 꼭대기와 어긋나지 않게 함
        _,nb=cKDTree(CP[:k0]).query(cs,8);De=(NP[:k0]-CP[:k0])[nb].mean(1);cl0[:ne]=(cs+De)[:ne];cl0[-ne:]=(cs+De)[-ne:]
        cl=np.vstack([cl0[:ne],cl0[ne:-ne:2],cl0[-ne:]]);fx=np.zeros(len(cl),bool);fx[:ne]=True;fx[-ne:]=True
        V,VN,_,rbf,rbb,_=strip(TS,taut(TS,cl,fx,MIND+OFF),float(os.environ.get('HW','0.045')),MIND+OFF,m=len(cl0),taper=0);NP[k0:]=V;RB=(k0,rbf,rbb,VN)
# 3) 뼈 무게: 대상 몸 세 점의 무게를 섞고 큰 4개
if HUG:   # 뼈 무게·법선은 '마지막 자리에서 가장 가까운 몸 삼각형'에서 받음(그림 좌표로 찾은 삼각형은 튄 점에서 엉뚱한 곳이라, 자세를 취하면 그 점이 살 속으로 끌려 들어가 천이 뜯겨 보였음)
    _,tn,_,G,GB=TS.closest(NP)
SI4=np.zeros((len(NP),4),int);SW4=np.zeros((len(NP),4))
for n in range(len(NP)):
    w={}
    for k in range(3):
        vi=TI[G[n],k]
        for b,ww in zip(TSI[vi],TSW[vi]):w[b]=w.get(b,0)+ww*GB[n,k]
    top=sorted(w.items(),key=lambda x:-x[1])[:4];s=sum(x[1] for x in top) or 1
    for k,(b,ww) in enumerate(top):SI4[n,k]=b;SW4[n,k]=ww/s
if HUG and RB:
    k0,rbf,rbb,VN=RB;W=np.zeros((len(rbf),int(TSI.max())+1))
    for i in range(len(rbf)):
        for k in range(3):vi=TI[rbf[i],k];np.add.at(W[i],TSI[vi],TSW[vi]*rbb[i,k])
    W=wsmooth(W)
    for i in range(len(rbf)):
        top=np.argsort(-W[i])[:4];ww=W[i][top]/W[i][top].sum()
        for j in (0,1):SI4[k0+2*i+j]=top;SW4[k0+2*i+j]=ww
CI=np.array(c['idx'],int).reshape(-1,3);NN=vnorm(NP,CI);NN=np.where(((NN*tn).sum(1)<0)[:,None],-tn,tn)   # 몸의 매끈한 법선을 씀(각져 보이지 않게)
if HUG and RB:NN[RB[0]:]=RB[3]
# 4) 색: 흰 천 그림을 그 색으로(밝기 비율 유지)
col=np.array([int(v) for v in COLS.split(',')],float);od=os.path.dirname(os.path.abspath(TGT));pre=T['meshes'][0]['tex'].rsplit('/',1)[0]+'/' if '/' in T['meshes'][0]['tex'] else ''
im=np.asarray(Image.open(os.path.join(ROOT,'room1009/outfits',c['tex'])).convert('RGB')).astype(float);im=im/np.median(im.reshape(-1,3).mean(1))
Image.fromarray(np.clip(im*col,0,255).astype(np.uint8)).save(os.path.join(od,'cloth.jpg'),quality=92)
m={'name':'bikini','pos':NP.round(4).tolist(),'uv':c['uv'],'idx':c['idx'],'tex':pre+'cloth.jpg','order':0,'skinIndex':SI4.ravel().tolist(),'skinWeight':SW4.round(4).ravel().tolist(),
   'n':NN.round(4).ravel().tolist(),'double':True,'rough':c.get('rough',.55)}
if 'col' in c:m['col']=c['col']
T['meshes']=[x for x in T['meshes'] if x['name']!='bikini']+[m];json.dump(T,open(TGT,'w'))
print('ok',TGT,len(NP),'점, 거리',dist.min().round(3),'~',dist.max().round(3))
