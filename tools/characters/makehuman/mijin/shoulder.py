# 어깨 끝 각진 곳 다듬기: python3 shoulder.py <입력.json> <저장.json> <살 무게 고르기 횟수> <모양 고르기 횟수> [반경 1.5]
# 여섯째 값 = 팔 내린 자세에서 고르기 횟수(0이면 안 함): 팔을 내린 모습으로 옮겨 어깨 끝을 둥글게 고른 뒤 쉬는 자세로 되돌림
# 일곱째 값 = 되밀기, 여덟째 값 = 어깨 윗면 올리기(아래 줄 설명)
# 팔을 내리면 어깨 끝이 뾰족한 모서리가 됨(쇄골 뼈↔위팔 뼈 살 무게가 한 줄에서 갑자기 바뀜) → 어깨 관절 둘레 반경 안에서만
# ① 살 무게를 이웃 점과 평균(관절에서 멀수록 약하게) ② 쉬는 자세 점을 이웃 평균 쪽으로(부피가 줄지 않게 되밀기). 몸 메시만 고침, 뼈·치수는 그대로
import sys,json,numpy as np
f,o,wi,pi=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]);rad=float(sys.argv[5]) if len(sys.argv)>5 else 1.5
d=json.load(open(f));m=next(x for x in d['meshes'] if x['name']=='body');P=np.array(m['pos'],float).reshape(-1,3);N=len(P)
SI=np.array(m['skinIndex']).reshape(N,-1);SW=np.array(m['skinWeight'],float).reshape(N,-1);nb=len(d['bones'])
u,inv=np.unique(np.round(P,4),axis=0,return_inverse=True);inv=inv.ravel();U=len(u)   # 그림 이음매로 갈라진 점을 하나로
I=np.array(m['idx']).reshape(-1,3);E=set()
for a,b in((0,1),(1,2),(2,0)):
    for x,y in zip(inv[I[:,a]],inv[I[:,b]]):
        if x!=y:E.add((x,y));E.add((y,x))
E=np.array(sorted(E));deg=np.bincount(E[:,0],minlength=U).astype(float);deg[deg==0]=1
def avg(X):
    A=np.zeros_like(X);np.add.at(A,E[:,0],X[E[:,1]]);return A/deg[:,None]
J=[np.array(b['head'],float) for b in d['bones'] if b['name'] in('upperarm_l','upperarm_r')]
r=np.min([np.linalg.norm(u-j,axis=1) for j in J],axis=0);t=np.clip(1-r/rad,0,1);k=(t*t*(3-2*t))[:,None]
W=np.zeros((U,nb));cnt=np.zeros(U)
for v in range(N):
    if cnt[inv[v]]==0:
        for b,w in zip(SI[v],SW[v]):W[inv[v],b]+=w
        cnt[inv[v]]=1
for _ in range(wi):W=W+k*.6*(avg(W)-W)
Q=u.copy()
for _ in range(pi):
    Q=Q+k*.5*(avg(Q)-Q);Q=Q-k*.52*(avg(Q)-Q)   # 줄었다 되밀기(부피 지킴)
ps=int(sys.argv[6]) if len(sys.argv)>6 else 0
if ps:
    B={b['name']:b for b in d['bones']};M=np.tile(np.eye(4),(nb,1,1))
    for sd in'lr':
        h=np.array(B['upperarm_'+sd]['head'],float);v=np.array(B['upperarm_'+sd]['tail'],float)-h;sg=1 if v[0]>0 else -1
        a=sg*(np.arctan2(abs(v[0]),-v[1])-np.radians(8));c,s_=np.cos(a),np.sin(a);Rm=np.array([[c,s_,0],[-s_,c,0],[0,0,1]])   # 팔을 세로에서 8도까지 내림
        T=np.eye(4);T[:3,:3]=Rm;T[:3,3]=h-Rm@h
        for i,b in enumerate(d['bones']):
            n=b['name']
            if n.endswith('_'+sd) and not n.startswith('clavicle') and any(x in n for x in('arm','hand','thumb','index','middle','ring','pinky','finger')):M[i]=T
    Mv=np.einsum('ub,bij->uij',W,M);Qh=np.concatenate([Q,np.ones((U,1))],1);X=np.einsum('uij,uj->ui',Mv,Qh)[:,:3]
    bk=float(sys.argv[7]) if len(sys.argv)>7 else .35;lift=float(sys.argv[8]) if len(sys.argv)>8 else 0   # 일곱째 = 되밀기(.35면 조금 줄어 어깨가 내려감, .5에 가까우면 높이 지킴), 여덟째 = 어깨 윗면 올리기
    X0=X.copy()
    for _ in range(ps):X=X+k*.5*(avg(X)-X);X=X-k*bk*(avg(X)-X)
    if lift:
        up=np.clip((X0[:,1]-(min(j[1] for j in J)-.25))/.5,0,1)[:,None];X[:,1:2]+=lift*k*up
    Q=np.einsum('uij,uj->ui',np.linalg.inv(Mv),np.concatenate([X,np.ones((U,1))],1))[:,:3]
K=SI.shape[1];top=np.argsort(-W,axis=1)[:,:K];tw=np.take_along_axis(W,top,1);tw/=tw.sum(1,keepdims=True)
m['skinIndex']=top[inv].ravel().tolist();m['skinWeight']=np.round(tw[inv],4).ravel().tolist();m['pos']=np.round(Q[inv],5).tolist() if isinstance(m['pos'][0],list) else np.round(Q[inv],5).ravel().tolist()
m.pop('nrm',None);json.dump(d,open(o,'w'));print(o,'고친 점',int((k[:,0]>0).sum()),'가장 많이 옮긴 점',round(float(np.abs(Q-u).max()),3))
