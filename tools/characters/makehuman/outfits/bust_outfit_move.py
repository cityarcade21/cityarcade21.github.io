# 가슴 바꾼 몸에 맞춰 옷을 옮긴다(K 반영 1, 2026-12-06).
# python3 bust_outfit_move.py 옛몸(base.json) 나눈몸(base_sub.json) 새몸(base_jig.json) sub_extra.json 옷.json 출력.json
#  1) 옷 점마다 가까운 몸 점 K개의 이동량(새 몸 − 옛 몸)을 거리 가중 평균해 더함
#     옛 몸 자리 = 나눈 몸 + 옷 morph 전부, 새 몸 자리 = 새 몸 + 남긴 morph(가슴 쪽 morph는 새 몸이 이미 모은 가슴이라 뺌)
#  2) 새 몸 표면보다 안쪽(원래 떨어져 있던 거리보다 가깝게)이면 몸 법선 쪽으로 밀어냄
#  3) 움직인 점만 법선 다시   4) hide에 sub_extra 덧붙임   5) 가까운 몸 점의 breast 뼈 가중치를 옷 점에 옮김
import json,os,sys,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from garment import Body
from scipy.spatial import cKDTree
E=lambda k,d: float(os.environ.get(k,d))
old,sub,new,extra,src,dst=sys.argv[1:7]
Bs=Body(json.load(open(sub))); Mn=json.load(open(new)); Bn=Body(Mn)
P0=Bs.P.copy(); P1=Bn.P.copy(); NV0=len(json.load(open(old))['meshes'][0]['pos'])
moved=np.linalg.norm(P1-P0,axis=1)>1e-5
O=json.load(open(src)); mo=np.array(O.get('morph',[]),float).reshape(-1,7)
keep=np.ones(len(mo),bool)
if len(mo):
    vi=mo[:,0].astype(int)
    # 가슴 쪽 morph: 새 몸에서 가슴 모양이 바뀐 점이거나 breast 뼈가 붙은 점
    bi=[i for i,n in enumerate(Bn.bn) if n.startswith('breast_')]
    bw=Bn.D[:,bi].sum(1)
    keep=~(moved[vi]|(bw[vi]>0.001))
    for (i,dx,dy,dz,*_) in mo: P0[int(i)]+= (dx,dy,dz)
    for (i,dx,dy,dz,*_) in mo[keep]: P1[int(i)]+= (dx,dy,dz)
    O['morph']=[x for r in mo[keep].tolist() for x in ([int(r[0])]+[round(y,4) for y in r[1:]])]
    print('morph',len(mo),'->',int(keep.sum()))
# 옷은 가슴 사이 골로 파고들지 않고 건너가게: 높이마다 앞쪽 몸통 단면의 볼록 껍질(위쪽)로 골을 메운 몸끼리 이동량을 잰다
def fill(P):
    Q=P.copy(); tk=trunk&(P[:,2]>0)&(P[:,1]>E('FY0',3.2))&(P[:,1]<E('FY1',5.3))&(np.abs(P[:,0])<E('FX',1.9))
    yb=np.round(P[:,1]/0.04).astype(int)
    for b_ in np.unique(yb[tk]):
        sel=np.nonzero(tk&(np.abs(yb-b_)<=1))[0]; tgt=np.nonzero(tk&(yb==b_))[0]
        if len(sel)<4: continue
        x=P[sel,0]; z=P[sel,2]; o=np.argsort(x); x=x[o]; z=z[o]; H=[]
        for xi,zi in zip(x,z):   # 위쪽 볼록 껍질
            while len(H)>=2 and (H[-1][0]-H[-2][0])*(zi-H[-2][1])-(H[-1][1]-H[-2][1])*(xi-H[-2][0])>=0: H.pop()
            H.append((xi,zi))
        H=np.array(H); zh=np.interp(P[tgt,0],H[:,0],H[:,1])
        Q[tgt,2]=np.maximum(P[tgt,2],zh)
    # DRAPE>0: 가슴 밑으로 옷이 늘어지게(세로 단면도 메움). 위에서 아래로 내려가며 z가 DRAPE 기울기보다 빨리 줄지 않게(2026-12-17 K 가슴 F: 가슴 밑 티가 움푹 파이던 것)
    ds=E('DRAPE',0)
    if ds>0:
        tk2=trunk&(P[:,2]>0)&(P[:,1]>E('DY0',2.4))&(P[:,1]<E('FY1',5.3))&(np.abs(P[:,0])<E('FX',1.9))
        xb=np.round(P[:,0]/0.05).astype(int)
        for b_ in np.unique(xb[tk2]):
            sel=np.nonzero(tk2&(xb==b_))[0]; sel=sel[np.argsort(-P[sel,1])]; zr=-1e9; yp=None
            for i in sel:
                if yp is not None: zr-=ds*(yp-P[i,1])
                zr=max(zr,Q[i,2]); Q[i,2]=zr; yp=P[i,1]
    return Q
trunk=~Bs.isarm&~Bs.ishead
D=(fill(P1)-fill(P0)) if E('FILL',1)>0 else P1-P0; K=int(E('K',8)); tr0=cKDTree(P0)
# 새 몸 법선(남긴 morph 반영해 다시 계산)
F=Bn.F; fn=np.cross(P1[F[:,1]]-P1[F[:,0]],P1[F[:,2]]-P1[F[:,0]]); N1=np.zeros_like(P1)
for i in range(3): np.add.at(N1,F[:,i],fn)
g=np.unique(np.round(P1,4),axis=0,return_inverse=True)[1].ravel(); a=np.zeros((g.max()+1,3)); np.add.at(a,g,N1); N1=a[g]; N1/=np.linalg.norm(N1,axis=1)[:,None]+1e-12
fn=np.cross(P0[F[:,1]]-P0[F[:,0]],P0[F[:,2]]-P0[F[:,0]]); N0=np.zeros_like(P0)
for i in range(3): np.add.at(N0,F[:,i],fn)
g0=np.unique(np.round(P0,4),axis=0,return_inverse=True)[1].ravel(); a=np.zeros((g0.max()+1,3)); np.add.at(a,g0,N0); N0=a[g0]; N0/=np.linalg.norm(N0,axis=1)[:,None]+1e-12
# 팔·머리 점은 옷 몸통 점의 이웃에서 빼야 소매가 가슴에 끌려가지 않음 → 몸통 점 전용 나무도 둠
trunk=~Bs.isarm&~Bs.ishead
bi=[i for i,n in enumerate(Bn.bn) if n.startswith('breast_')]
CL=E('CL',0.015)   # 밀어낼 때 최소 틈
tot=0
for m in O['meshes']:
    flat=not isinstance(m['pos'][0],list); G=np.array(m['pos'],float).reshape(-1,3); n0=len(G)   # pos가 납작한 줄인 옷도 있음(2026-12-17)
    dist,j=tr0.query(G,K); w=1/(dist+1e-3)**2; w/=w.sum(1,keepdims=True)
    dG=(D[j]*w[...,None]).sum(1)
    # 가장 가까운 몸 점과의 원래 틈(법선 방향)
    _,j1=tr0.query(G); off0=((G-P0[j1])*N0[j1]).sum(1)
    # 이동량을 옷 면 위에서 고르게(골·가운데 선에서 튀는 점 없애기)
    Fm=np.array(m['idx']).reshape(-1,3); gm=np.unique(np.round(G,4),axis=0,return_inverse=True)[1].ravel(); NGm=gm.max()+1
    em=gm[Fm]; em=np.concatenate([em[:,[0,1]],em[:,[1,2]],em[:,[2,0]]]); em=np.unique(np.sort(em,1),axis=0); em=em[em[:,0]!=em[:,1]]
    dg=np.zeros((NGm,3)); dg[gm]=dG
    for _ in range(int(E('SMN',12))):
        acc=np.zeros((NGm,3)); cnt=np.zeros(NGm); np.add.at(acc,em[:,0],dg[em[:,1]]); np.add.at(acc,em[:,1],dg[em[:,0]]); np.add.at(cnt,em[:,0],1); np.add.at(cnt,em[:,1],1)
        dg=dg+(acc/np.maximum(cnt,1)[:,None]-dg)*0.5
    dG=dg[gm]
    G2=G+dG
    mv=np.linalg.norm(dG,axis=1)>1e-4
    tr1=cKDTree(P1)
    if E('PUSHVIS',0)>0 and 'hide' in O:   # 옷이 가린(지운) 몸 면의 점에는 밀어내지 않음 — 가린 살에 밀리면 옷이 움푹 파임(2026-12-17 K 가슴 F)
        h=O['hide']; kill=np.zeros(len(F),bool)
        for i in range(0,len(h),2): kill[h[i]:h[i]+h[i+1]]=True
        vis=np.zeros(len(P1),bool); vis[F[~kill].ravel()]=True; vi_=np.nonzero(vis)[0]; tr1v=cKDTree(P1[vi_])
        class _T:
            def query(self,X): d_,j_=tr1v.query(X); return d_,vi_[j_]
        tr1=_T()
    push=np.zeros(len(G),bool)
    for it in range(3 if E('PUSH',1)>0 else 0):   # PUSH=0: 밀어내기 끔(영상용 몸은 티 속에 살이 없어 필요 없고 주름만 생김)
        _,jn=tr1.query(G2); off=((G2-P1[jn])*N1[jn]).sum(1)
        want=np.maximum(np.minimum(off0,0.08),CL)
        push=mv&(off<want)&(np.linalg.norm(G2-P1[jn],axis=1)<0.5)
        G2[push]+=((want-off)[push])[:,None]*N1[jn][push]
        mv|=push
    print(m['name'],'verts',n0,'moved',int(mv.sum()),'max',round(float(np.linalg.norm(G2-G,axis=1).max()),3),'pushed',int(push.sum()))
    tot+=int(mv.sum())
    m['pos']=np.round(G2,5).ravel().tolist() if flat else np.round(G2,5).tolist()
    # 법선: 움직인 점만 다시
    if 'n' in m and mv.any():
        Fm=np.array(m['idx']).reshape(-1,3); fn=np.cross(G2[Fm[:,1]]-G2[Fm[:,0]],G2[Fm[:,2]]-G2[Fm[:,0]])
        fo=np.cross(G[Fm[:,1]]-G[Fm[:,0]],G[Fm[:,2]]-G[Fm[:,0]])
        Nn=np.zeros_like(G2); No=np.zeros_like(G)
        for i in range(3): np.add.at(Nn,Fm[:,i],fn); np.add.at(No,Fm[:,i],fo)
        gm=np.unique(np.round(G,4),axis=0,return_inverse=True)[1].ravel()
        a=np.zeros((gm.max()+1,3)); np.add.at(a,gm,Nn); Nn=a[gm]; Nn/=np.linalg.norm(Nn,axis=1)[:,None]+1e-12
        a=np.zeros((gm.max()+1,3)); np.add.at(a,gm,No); No=a[gm]; No/=np.linalg.norm(No,axis=1)[:,None]+1e-12
        Nf=np.array(m['n'],float).reshape(-1,3)
        # 원래 저장된 법선과 계산 법선의 차이(뒤집힘·부드럽게 한 것)를 회전 대신: 저장 법선 + (새 계산 − 옛 계산)
        Nf2=Nf+(Nn-No); Nf2/=np.linalg.norm(Nf2,axis=1)[:,None]+1e-12
        Nf[mv]=Nf2[mv]; m['n']=np.round(Nf,3).ravel().tolist()
    # 가슴 뼈 가중치 옮기기
    if 'skinIndex' in m:
        SI=np.array(m['skinIndex']).reshape(-1,4); SW=np.array(m['skinWeight'],float).reshape(-1,4)
        dist,j=cKDTree(P1).query(G2,K); w=1/(dist+1e-3)**2; w/=w.sum(1,keepdims=True)
        wb=np.stack([(Bn.D[j][:,:,b_]*w).sum(1) for b_ in bi],1)   # (n,2)
        wb*=(dist[:,0]<E('BR',0.35))[:,None]
        for v in np.nonzero(wb.sum(1)>0.01)[0]:
            s=SW[v]*(1-wb[v].sum()); order=np.argsort(s)
            for t,b_ in enumerate(bi):
                if wb[v,t]>0.005: k_=order[0]; order=order[1:]; s[k_]=wb[v,t]; SI[v,k_]=b_
            SW[v]=s/s.sum()
        m['skinIndex']=SI.ravel().tolist(); m['skinWeight']=np.round(SW,4).ravel().tolist()
        print('  breast-weighted',int((wb.sum(1)>0.01).sum()))
# hide 덧붙이기(run 길이 쌍)
ex={int(k):v for k,v in json.load(open(extra)).items()}
if 'hide' in O:
    h=O['hide']; s=set()
    for i in range(0,len(h),2): s.update(range(h[i],h[i]+h[i+1]))
    add=set()
    for f in s:
        if f in ex: add.update(ex[f])
    s|=add; r=[]; L=sorted(s); i=0
    while i<len(L):
        j_=i
        while j_+1<len(L) and L[j_+1]==L[j_]+1: j_+=1
        r+=[L[i],j_-i+1]; i=j_+1
    O['hide']=r; print('hide tris +',len(add))
json.dump(O,open(dst,'w'),separators=(',',':'))
