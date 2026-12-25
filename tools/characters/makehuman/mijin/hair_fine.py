# 미진 머리(24번 잔머리 묶음, 자료실 2667) 다듬기: python3 hair_fine.py <입력.json> <저장.json> [잔머리 굵기 .5] [몸과의 틈 .05]
#  ① 따로 떨어진 잔머리 세 가닥을 가늘게 ② 가닥 끝을 뾰족하게 모으고 면을 두 번 잘게 나누며 둥글림(Loop 방식) ③ 몸이 뚫는 점을 밖으로 밈
import sys,json,numpy as np
from scipy.spatial import cKDTree
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
f,o=sys.argv[1:3];TH=float(sys.argv[3]) if len(sys.argv)>3 else .5;GAP=float(sys.argv[4]) if len(sys.argv)>4 else .05
d=json.load(open(f));M={m['name']:m for m in d['meshes']};h=M['hair'];hb=h['skinIndex'][0]
P=np.array(h['pos'],float).reshape(-1,3);I=np.array(h['idx']).reshape(-1,3);UV=np.array(h['uv'],float).reshape(-1,2)
# 점 합치기(uv는 면 모서리마다 따로 들고 감)
_,a,inv=np.unique(np.round(P,4),axis=0,return_index=True,return_inverse=True);inv=inv.ravel();V=P[a];F=inv[I];U=UV[I]
k=(F[:,0]!=F[:,1])&(F[:,1]!=F[:,2])&(F[:,0]!=F[:,2]);F,U=F[k],U[k]
def comps(F,n):return connected_components(coo_matrix((np.ones(len(F)*2),(np.r_[F[:,0],F[:,1]],np.r_[F[:,1],F[:,2]])),shape=(n,n)),directed=False)[1]
l=comps(F,len(V))
for c in np.unique(l):
    q=np.where(l==c)[0]
    if not 5<len(q)<40:continue
    p=V[q];w=np.exp(-((p[:,None,1]-p[None,:,1])/.15)**2);ce=(w[...,None]*p[None]).sum(1)/w.sum(1,keepdims=True)
    n=p.copy();n[:,[0,2]]=ce[:,[0,2]]+(p-ce)[:,[0,2]]*TH;V[q]=n
# 가닥 끝(뭉툭하게 잘린 짧은 가장자리)을 한 점으로 모아 뾰족하게
E=np.sort(np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]),1);ue,ct=np.unique(E,axis=0,return_counts=True);be=ue[ct==1];nbr={}
for x,y in be:nbr.setdefault(x,[]).append(y);nbr.setdefault(y,[]).append(x)
SH=set()
for x,y in be:
    if V[x,1]>7. or np.linalg.norm(V[x]-V[y])>.35 or x in SH or y in SH:continue
    ox=[z for z in nbr[x] if z!=y];oy=[z for z in nbr[y] if z!=x]
    if ox and oy and min(V[ox,1])>V[x,1]+.02 and min(V[oy,1])>V[y,1]+.02:
        mv=(V[x]+V[y])/2-np.array([0,.12,0]);V[x]=V[y]=mv;SH|={x,y}
for x in nbr:   # 이미 한 점인 끝
    if x not in SH and V[x,1]<7. and len(nbr[x])==2 and min(V[nbr[x],1])>V[x,1]+.1:SH.add(x)
SH=np.array(sorted(SH),int);print('뾰족한 끝',len(SH))
def sub(V,F,U):
    n=len(V);E=np.sort(np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]),1);opp=np.concatenate([F[:,2],F[:,0],F[:,1]])
    ue,ei,ct=np.unique(E,axis=0,return_inverse=True,return_counts=True);ei=ei.ravel();so=np.zeros((len(ue),3));np.add.at(so,ei,V[opp])
    mid=(V[ue[:,0]]+V[ue[:,1]])/2;two=ct==2;ep=mid.copy();ep[two]=mid[two]*.75+so[two]/8
    # 원래 점: 안쪽은 이웃 평균과, 가장자리는 가장자리 이웃과 섞음
    def nb(e):
        s=np.zeros((n,3));c=np.zeros(n)
        for x,y in((0,1),(1,0)):np.add.at(s,e[:,x],V[e[:,y]]);np.add.at(c,e[:,x],1)
        return s,c
    s,c=nb(ue);bs,bc=nb(ue[~two]);N=V.copy()
    inn=(bc==0)&(c>2);N[inn]=V[inn]*.625+s[inn]/c[inn,None]*.375
    b=bc==2;N[b]=V[b]*.75+bs[b]/8
    N[SH]=V[SH]
    m=len(F);e0,e1,e2=n+ei[:m],n+ei[m:2*m],n+ei[2*m:];u0,u1,u2=(U[:,0]+U[:,1])/2,(U[:,1]+U[:,2])/2,(U[:,2]+U[:,0])/2
    F2=np.concatenate([np.stack(x,1) for x in((F[:,0],e0,e2),(e0,F[:,1],e1),(e2,e1,F[:,2]),(e0,e1,e2))])
    U2=np.concatenate([np.stack(x,1) for x in((U[:,0],u0,u2),(u0,U[:,1],u1),(u2,u1,U[:,2]),(u0,u1,u2))])
    return np.concatenate([N,ep]),F2,U2
for _ in range(2):V,F,U=sub(V,F,U)
B=np.array(M['body']['pos'],float).reshape(-1,3);BI=np.array(M['body']['idx']).reshape(-1,3);N=np.zeros_like(B);fn=np.cross(B[BI[:,1]]-B[BI[:,0]],B[BI[:,2]]-B[BI[:,0]])
for j in range(3):np.add.at(N,BI[:,j],fn)
ok=np.where((np.linalg.norm(N,axis=1)>0)&(B[:,1]>4.6))[0];N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9;t=cKDTree(B[ok])
for _ in range(4):
    D,i=t.query(V);q=B[ok[i]];nn=N[ok[i]];s=((V-q)*nn).sum(1);m=(s<GAP)&(D<.4);V[m]+=nn[m]*(GAP-s[m])[:,None]
C=np.concatenate([F.reshape(-1,1),np.round(U.reshape(-1,2)*1e4)],1);u,a,inv=np.unique(C,axis=0,return_index=True,return_inverse=True)
n=len(u);h.update(pos=np.round(V[u[:,0].astype(int)],5).tolist(),uv=np.round(U.reshape(-1,2)[a],4).tolist(),idx=inv.ravel().tolist(),skinIndex=[hb,0,0,0]*n,skinWeight=[1.,0,0,0]*n)
h.pop('nrm',None);json.dump(d,open(o,'w'));print('머리 점',n,'면',len(F))
