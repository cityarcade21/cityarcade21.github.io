# 어깨 둥글게: python3 shfix.py <모델.json> <뼈행렬.json(팔 내린 자세)> <저장.json> [매끈 횟수]
import sys,json,numpy as np
d=json.load(open(sys.argv[1]));MT=json.load(open(sys.argv[2]));IT=int(sys.argv[4]) if len(sys.argv)>4 else 12
b=d['meshes'][0];P=np.array(b['pos'],float).reshape(-1,3);U=np.array(b['uv'],float).reshape(-1,2);I=np.array(b['idx']).reshape(-1,3)
BN=[x['name'] for x in d['bones']];n0=[m[0] for m in MT];assert n0==BN,(n0[:5],BN[:5])
M=np.array([np.array(m[1]).reshape(4,4).T for m in MT]);nb=len(BN)
SI=np.array(b['skinIndex']).reshape(-1,4);SW=np.array(b['skinWeight'],float).reshape(-1,4)
W=np.zeros((len(P),nb));np.add.at(W,(np.arange(len(P))[:,None],SI),SW);W/=W.sum(1,keepdims=True)
J=[np.array(x['head']) for x in d['bones'] if x['name'] in('upperarm_l','upperarm_r')]
dist=lambda P:np.min([np.linalg.norm(P-j,axis=1) for j in J],axis=0)
nv0=len(P);PAR=np.arange(len(I))   # PAR: 새 면 → 원래 면 번호(옷 hide 옮기기용)
EX=[]
for f_ in sys.argv[5:]:   # 잘린 가장자리를 함께 지킬 다른 모델(옷 입은 파일)
    o_=json.load(open(f_))['meshes'][0];p_=np.array(o_['pos'],float).reshape(-1,3);_,h_=np.unique(np.round(p_,4),axis=0,return_inverse=True);h_=h_.ravel();i_=h_[np.array(o_['idx']).reshape(-1,3)]
    u_,c_=np.unique(np.sort(np.vstack([i_[:,[0,1]],i_[:,[1,2]],i_[:,[2,0]]]),1),axis=0,return_counts=True);EX.append(p_[np.isin(h_,u_[c_==1])])
for lev in range(2):   # 어깨 둘레 면 나누기(이웃 면은 틈 없이 2·3조각)
    near=dist(P)<1.35;key={};wk=np.round(P,4)
    mid={};nP=[];nU=[];nW=[];nI=[];cnt=len(P)
    pe=lambda a:tuple(wk[a]);sel=near[I].all(1);se=set()
    for t in I[sel]:   # 긴 변(.13 넘는 것)만 나눔: 성긴 곳만 촘촘하게
        for a,c in((0,1),(1,2),(2,0)):
            if np.linalg.norm(P[t[a]]-P[t[c]])>.13:se.add(frozenset((pe(t[a]),pe(t[c]))))
    def m_(a,c):
        global cnt
        if frozenset((pe(a),pe(c))) not in se:return None
        k=(min(a,c),max(a,c))
        if k not in mid:
            mid[k]=cnt;cnt+=1;nP.append((P[a]+P[c])/2);nU.append((U[a]+U[c])/2);nW.append((W[a]+W[c])/2)
        return mid[k]
    nPar=[]
    for fi,t in enumerate(I):
        l0=len(nI);a,c,e=map(int,t);x,y,z=m_(a,c),m_(c,e),m_(e,a);k=[x,y,z];n=sum(v is not None for v in k)
        if n==0:nI.append((a,c,e))
        elif n==3:nI+=[(a,x,z),(x,c,y),(z,y,e),(x,y,z)]
        else:
            poly=[a]+([x] if x is not None else [])+[c]+([y] if y is not None else [])+[e]+([z] if z is not None else [])
            if n==1:
                s=poly.index([v for v in k if v is not None][0]);q=poly[s:]+poly[:s];nI+=[(q[0],q[1],q[2]),(q[0],q[2],q[3])]
            else:
                # 새 점 둘 사이의 원래 점을 잘라 내고 남은 네모를 둘로
                new=[v for v in k if v is not None]
                for s in range(5):
                    q=poly[s:]+poly[:s]
                    if q[0] in new and q[2] in new:break
                nI+=[(q[0],q[1],q[2]),(q[0],q[2],q[3]),(q[0],q[3],q[4])]
        nPar+=[PAR[fi]]*(len(nI)-l0)
    P=np.vstack([P,nP]);U=np.vstack([U,nU]);W=np.vstack([W,nW]);I=np.array(nI);PAR=np.array(nPar)
# 같은 자리 점 묶기
_,g=np.unique(np.round(P,4),axis=0,return_inverse=True);g=g.ravel();ng=g.max()+1;gc=np.bincount(g).astype(float)
avg=lambda X:np.stack([np.bincount(g,X[:,j])/gc for j in range(X.shape[1])],1)
Q=avg(P);GW=avg(W);E=np.vstack([I[:,[0,1]],I[:,[1,2]],I[:,[2,0]]]);E=np.unique(np.sort(g[E],1),axis=0);E=E[E[:,0]!=E[:,1]]
deg=np.bincount(E.ravel(),minlength=ng).astype(float);deg[deg==0]=1
def lap(X):
    o=np.zeros_like(X);np.add.at(o,E[:,0],X[E[:,1]]);np.add.at(o,E[:,1],X[E[:,0]]);return o/deg[:,None]-X
sm=lambda t:np.clip(t,0,1)**2*(3-2*np.clip(t,0,1))
_e=np.sort(g[np.vstack([I[:,[0,1]],I[:,[1,2]],I[:,[2,0]]])],1);_u,_c=np.unique(_e,axis=0,return_counts=True);op=np.unique(_u[_c==1])   # 옷 밑으로 잘린 몸 가장자리는 그대로 두어 틈을 막음
from scipy.spatial import cKDTree
B_=np.vstack([Q[op]]+EX);bd=cKDTree(B_).query(Q)[0] if len(B_) else np.full(ng,9.)
used=np.zeros(ng,bool);used[E.ravel()]=1
k=(sm((1.3-dist(Q))/.6)*sm(bd/.3)*used)[:,None]
for _ in range(IT):GW=GW+.5*k*lap(GW)          # 뼈 무게 부드럽게
i4=np.argsort(-GW,1)[:,:4];w4=np.take_along_axis(GW,i4,1);w4/=w4.sum(1,keepdims=True)
Bm=(M[i4]*w4[...,None,None]).sum(1);h=lambda X:np.c_[X,np.ones(len(X))]
S0=np.einsum('nij,nj->ni',Bm,h(Q))[:,:3];X=S0.copy()
for _ in range(IT):X=X+.5*k*lap(X);X=X-.47*k*lap(X)   # 팔 내린 자세에서 매끈하게(부피 지킴)
for _ in range(IT//3):X=X+.5*k*lap(X)
R=np.einsum('nij,nj->ni',np.linalg.inv(Bm),h(X))[:,:3];ch=k[:,0]>0
P=np.where(ch[g][:,None],R[g],P);print('움직임 최대·평균',np.abs(X-S0)[ch].max().round(3),np.linalg.norm(X-S0,axis=1)[ch].mean().round(3),'점',nv0,'→',len(P),'면',len(I))
SI2=np.zeros((len(P),4),int);SW2=np.zeros((len(P),4));SI2[:nv0]=SI;SW2[:nv0]=SW;c=ch[g]|(np.arange(len(P))>=nv0);SI2[c]=i4[g][c];SW2[c]=w4[g][c]
nest=isinstance(b['pos'][0],list);f=lambda A,r:(np.round(A,r) if r else A).tolist() if nest else (np.round(A,r) if r else A).ravel().tolist()
b['pos']=f(P,5);b['uv']=f(U,5) if isinstance(b['uv'][0],list) else np.round(U,5).ravel().tolist()
b['idx']=I.tolist() if isinstance(b['idx'][0],list) else I.ravel().tolist()
b['skinIndex']=SI2.tolist() if isinstance(b['skinIndex'][0],list) else SI2.ravel().tolist()
b['skinWeight']=np.round(SW2,5).tolist() if isinstance(b['skinWeight'][0],list) else np.round(SW2,5).ravel().tolist()
json.dump(d,open(sys.argv[3],'w'));np.save(sys.argv[3]+'.par.npy',PAR)
