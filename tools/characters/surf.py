# 몸 면 위 가장 가까운 자리 찾기(2026-12-14 비키니 안어색개선). swim_cloth.py(천을 몸에 다시 붙이기)·halter_neck.py(목끈 잇기)가 함께 씀.
# Surf(P,I).closest(Q) → (몸 면 위 점, 그 자리 법선, 거리(+ 밖 / - 속), 삼각형 번호, 무게중심 좌표)
# 점검: python3 -I tools/characters/surf.py <모델.json> [천 json]  → 천이 몸에서 얼마나 떠 있는지·속에 든 점 수
import sys,json,numpy as np
from scipy.spatial import cKDTree
A=lambda v,c:np.array(v,float).reshape(-1,c)
def vnorm(P,I):
    n=np.zeros_like(P);f=np.cross(P[I[:,1]]-P[I[:,0]],P[I[:,2]]-P[I[:,0]]);[np.add.at(n,I[:,k],f) for k in range(3)];return n/(np.linalg.norm(n,axis=1,keepdims=True)+1e-12)
def ctri(p,a,b,c):
    ab,ac,ap=b-a,c-a,p-a
    d1=(ab*ap).sum(1);d2=(ac*ap).sum(1);bp=p-b;d3=(ab*bp).sum(1);d4=(ac*bp).sum(1);cp=p-c;d5=(ab*cp).sum(1);d6=(ac*cp).sum(1)
    va=d3*d6-d5*d4;vb=d5*d2-d1*d6;vc=d1*d4-d3*d2;den=va+vb+vc+1e-20;v=vb/den;w=vc/den
    out=np.stack([1-v-w,v,w],1)
    # 모서리·꼭짓점 구역
    m=(d1<=0)&(d2<=0);out[m]=[1,0,0]
    m=(d3>=0)&(d4<=d3);out[m]=[0,1,0]
    m=(d6>=0)&(d5<=d6);out[m]=[0,0,1]
    m=(vc<=0)&(d1>=0)&(d3<=0);t=d1/(d1-d3+1e-20);out[m]=np.stack([1-t,t,0*t],1)[m]
    m=(vb<=0)&(d2>=0)&(d6<=0);t=d2/(d2-d6+1e-20);out[m]=np.stack([1-t,0*t,t],1)[m]
    m=(va<=0)&((d4-d3)>=0)&((d5-d6)>=0);t=(d4-d3)/((d4-d3)+(d5-d6)+1e-20);out[m]=np.stack([0*t,1-t,t],1)[m]
    return out
class Surf:
    def __init__(s,P,I):
        s.P,s.I=P,I;s.N=vnorm(P,I);s.kd=cKDTree(P);s.vt=[[] for _ in range(len(P))]
        for f,(i,j,k) in enumerate(I):s.vt[i].append(f);s.vt[j].append(f);s.vt[k].append(f)
    def closest(s,Q,K=8):
        _,nn=s.kd.query(Q,K);cand=[sorted({f for v in row for f in s.vt[v]}) for row in nn];L=max(len(x) for x in cand);CF=np.array([x+[x[-1]]*(L-len(x)) for x in cand])
        bd=np.full(len(Q),np.inf);bf=np.zeros(len(Q),int);bb=np.zeros((len(Q),3))
        for j in range(L):
            F=CF[:,j];a,b,c=s.P[s.I[F,0]],s.P[s.I[F,1]],s.P[s.I[F,2]];bc=ctri(Q,a,b,c);q=bc[:,:1]*a+bc[:,1:2]*b+bc[:,2:]*c;d=np.linalg.norm(Q-q,axis=1);k=d<bd;bd[k],bf[k],bb[k]=d[k],F[k],bc[k]
        q=(bb[:,:,None]*s.P[s.I[bf]]).sum(1);n=(bb[:,:,None]*s.N[s.I[bf]]).sum(1);n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-12
        sg=np.sign(((Q-q)*n).sum(1));sg[sg==0]=1
        return q,n,bd*sg,bf,bb
# 팽팽한 끈(2026-12-14): 길(점 줄)을 이웃 평균으로 당기고, 몸 속으로(OFF보다 가깝게) 든 점만 몸 밖으로 밀어내기를 되풀이.
#   = 볼록한 곳(어깨 고랑·목)에만 닿고 오목한 곳(쇄골 위)은 곧게 건너는 진짜 끈. 몸 면에 늘 붙이면 줄인 몸의 각진 면을 따라 구불거린다. fix(참인 점)는 그대로 둠
def taut(S,path,fix,OFF=0.03,IT=3000):
    path=path.copy()
    for it in range(IT):
        q=path.copy();q[1:-1]=.5*path[1:-1]+.25*(path[:-2]+path[2:])
        if it%3==2 or it==IT-1:sp,sn,sd,_,_=S.closest(q);k=sd<OFF;q[k]=sp[k]+sn[k]*OFF
        q[fix]=path[fix];path=q
    return path
# 길을 따라 납작한 띠 만들기: 간격 step으로 다시 나누고(m을 주면 그 수로), 가운데 줄을 살짝 고르게 한 뒤 양옆으로 HW씩 벌림. 몸에서 OFF보다 가까운 점은 띄움
# → (점 2m개[왼,오른 번갈아], 법선, 삼각형 번호(0부터), 가운데 줄이 붙은 몸 삼각형, 무게중심 좌표)
def strip(S,path,HW=0.045,OFF=0.03,step=0.03,m=None,taper=4):
    d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(path,axis=0),axis=1))];L=d[-1];m=m or int(L/step)+1;tt=np.linspace(0,L,m)
    cl=np.stack([np.interp(tt,d,path[:,k]) for k in range(3)],1)
    for _ in range(8):cl[1:-1]=.5*cl[1:-1]+.25*(cl[:-2]+cl[2:])
    sp,sn,sd,bf,bb=S.closest(cl);cl=cl+sn*np.maximum(0,OFF-sd)[:,None]
    far=sd>3*OFF   # 몸에서 떠서 건너는 곳의 법선은 앞뒤 닿은 곳 것을 이어 씀
    for _ in range(40):sn[1:-1]=.5*sn[1:-1]+.25*(sn[:-2]+sn[2:]);sn/=np.linalg.norm(sn,axis=1,keepdims=True)
    tg=np.gradient(cl,axis=0);tg/=np.linalg.norm(tg,axis=1,keepdims=True);bt=np.cross(tg,sn);bt/=np.linalg.norm(bt,axis=1,keepdims=True)
    for _ in range(20):bt[1:-1]=.5*bt[1:-1]+.25*(bt[:-2]+bt[2:]);bt/=np.linalg.norm(bt,axis=1,keepdims=True)   # 띠가 꼬이지 않게
    hw=HW*(np.minimum(1,.5+.5*np.minimum(np.arange(m),m-1-np.arange(m))/taper)[:,None] if taper else 1)   # taper: 두 끝을 조금 좁힘
    V=np.empty((2*m,3));V[0::2]=cl-bt*hw;V[1::2]=cl+bt*hw
    _,vn,vd,_,_=S.closest(V);V=V+vn*np.maximum(0,OFF*.7-vd)[:,None]
    T=[];[T.extend([[2*i,2*i+1,2*i+2],[2*i+1,2*i+3,2*i+2]]) for i in range(m-1)]
    return V,np.repeat(sn,2,axis=0),np.array(T,int),bf,bb,L
# 띠를 따라 뼈 무게 고르게: W(가운데 줄 점 × 뼈)를 이웃 평균(자세를 취해도 띠가 마디마디 꺾이지 않게)
def wsmooth(W,it=12):
    W=W.copy()
    for _ in range(it):W[1:-1]=.5*W[1:-1]+.25*(W[:-2]+W[2:])
    return W
if __name__=='__main__':
    M=json.load(open(sys.argv[1]));b=[m for m in M['meshes'] if m['name']=='body'][0]
    c=json.load(open(sys.argv[2]))['meshes'][0] if len(sys.argv)>2 else [m for m in M['meshes'] if m['name']=='bikini'][0]
    BP,BI=A(b['pos'],3),np.array(b['idx'],int).reshape(-1,3);CP=A(c['pos'],3);S=Surf(BP,BI);q,n,sd,_,_=S.closest(CP)
    H=BP[:,1].max()-BP[:,1].min();print('몸 키',H.round(2),'천 거리 분포(백분위 0,1,5,50,95,99,100)',np.percentile(sd,[0,1,5,50,95,99,100]).round(3),'속에 든 점',int((sd<0).sum()),'0.01 밑',int((sd<0.01).sum()))
    y=CP[:,1];y0,y1=BP[:,1].min(),BP[:,1].max()
    def reg(name,m):
        if m.sum():print(' %-10s 점 %5d 거리 min %.3f 평균 %.3f 95%% %.3f max %.3f 속 %d'%(name,m.sum(),sd[m].min(),sd[m].mean(),np.percentile(sd[m],95),sd[m].max(),(sd[m]<0.005).sum()))
    f=(y-y0)/H;x=np.abs(CP[:,0]);z=CP[:,2];zc=np.median(BP[(BP[:,1]>y0+.6*H)&(BP[:,1]<y0+.7*H),2])
    reg('목끈·목뒤',f>.80);reg('컵·앞',(f>.6)&(f<=.80)&(z>zc));reg('등끈',(f>.6)&(f<=.80)&(z<=zc));reg('팬티 앞',(f<.6)&(z>zc));reg('팬티 뒤',(f<.6)&(z<=zc))
