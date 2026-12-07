# 게임 속 K(chars/kay/hero_game.json, 가벼운 몸 + 티·반바지)에 Room1009 새 가슴을 옮긴다(K 반영 1, 2026-12-06).
# python3 bust_game_move.py 나눈몸(base_sub.json) 새몸(base_jig.json) hero_game.json 출력.json
#  몸: 고해상도 옛 몸 → 새 몸 이동량을 가까운 점 K개 거리 가중 평균으로 옮기고 몸 면 위에서 고르게
#  티: 가슴 사이 골을 메운 이동량(옷이 골로 파고들지 않음) + 고르게 + 새 몸보다 안쪽이면 밀어냄
#  BS: 가슴 크기 세기(1 = Room1009와 같음)
import json,os,sys,numpy as np
from scipy.spatial import cKDTree
E=lambda k,d: float(os.environ.get(k,d))
sub,new,src,dst=sys.argv[1:5]
def body(M):
    b=next(m for m in M['meshes'] if m['name']=='body'); return np.array(b['pos'],float)
Ms=json.load(open(sub)); P0=body(Ms); P1=body(json.load(open(new)))
bn=[b['name'] for b in Ms['bones']]; bs=next(m for m in Ms['meshes'] if m['name']=='body')
I=np.array(bs['skinIndex']).reshape(-1,4); W=np.array(bs['skinWeight'],float).reshape(-1,4)
def bw(pref):
    sel=np.array([any(n.startswith(p) for p in pref) for n in bn]); return (W*sel[I]).sum(1)
trunk=(bw(('clavicle','upperarm','lowerarm','hand','thumb','index','middle','ring','pinky'))<0.5)&(bw(('neck','head'))<0.5)
def fill(P):
    Q=P.copy(); tk=trunk&(P[:,2]>0)&(P[:,1]>3.2)&(P[:,1]<5.3)&(np.abs(P[:,0])<1.9); yb=np.round(P[:,1]/0.04).astype(int)
    for b_ in np.unique(yb[tk]):
        sel=np.nonzero(tk&(np.abs(yb-b_)<=1))[0]; tgt=np.nonzero(tk&(yb==b_))[0]
        if len(sel)<4: continue
        x=P[sel,0]; z=P[sel,2]; o=np.argsort(x); H=[]
        for xi,zi in zip(x[o],z[o]):
            while len(H)>=2 and (H[-1][0]-H[-2][0])*(zi-H[-2][1])-(H[-1][1]-H[-2][1])*(xi-H[-2][0])>=0: H.pop()
            H.append((xi,zi))
        H=np.array(H); Q[tgt,2]=np.maximum(P[tgt,2],np.interp(P[tgt,0],H[:,0],H[:,1]))
    return Q
BS=E('BS',1)
D=(P1-P0)*BS; DF=(fill(P1)-fill(P0))*BS; tr=cKDTree(P0)
def field(G,DD,K=8):
    d,j=tr.query(G,K); w=1/(d+1e-3)**2; w/=w.sum(1,keepdims=True); return (DD[j]*w[...,None]).sum(1)
def smooth(m,G,dG,n):
    F=np.array(m['idx']).reshape(-1,3); g=np.unique(np.round(G,4),axis=0,return_inverse=True)[1].ravel(); NG=g.max()+1
    e=g[F]; e=np.concatenate([e[:,[0,1]],e[:,[1,2]],e[:,[2,0]]]); e=np.unique(np.sort(e,1),axis=0); e=e[e[:,0]!=e[:,1]]
    dg=np.zeros((NG,3)); dg[g]=dG
    for _ in range(n):
        a=np.zeros((NG,3)); c=np.zeros(NG); np.add.at(a,e[:,0],dg[e[:,1]]); np.add.at(a,e[:,1],dg[e[:,0]]); np.add.at(c,e[:,0],1); np.add.at(c,e[:,1],1)
        dg=dg+(a/np.maximum(c,1)[:,None]-dg)*0.5
    return dg[g]
def normals(m,G):
    F=np.array(m['idx']).reshape(-1,3); fn=np.cross(G[F[:,1]]-G[F[:,0]],G[F[:,2]]-G[F[:,0]]); N=np.zeros_like(G)
    for i in range(3): np.add.at(N,F[:,i],fn)
    g=np.unique(np.round(G,4),axis=0,return_inverse=True)[1].ravel(); a=np.zeros((g.max()+1,3)); np.add.at(a,g,N); N=a[g]
    return N/(np.linalg.norm(N,axis=1)[:,None]+1e-12)
def renorm(m,G,G2,mv):
    if 'n' not in m or not mv.any(): return
    Nf=np.array(m['n'],float).reshape(-1,3); N2=Nf+(normals(m,G2)-normals(m,G)); N2/=np.linalg.norm(N2,axis=1)[:,None]+1e-12
    Nf[mv]=N2[mv]; m['n']=np.round(Nf,3).ravel().tolist()
M=json.load(open(src)); mb=next(m for m in M['meshes'] if m['name']=='body')
G=np.array(mb['pos'],float); dG=smooth(mb,G,field(G,D),int(E('SMB',3))); Gb=G+dG; mvb=np.linalg.norm(dG,axis=1)>1e-4
renorm(mb,G,Gb,mvb); mb['pos']=np.round(Gb,5).tolist(); print('body moved',int(mvb.sum()),'max',round(float(np.linalg.norm(dG,axis=1).max()),3))
# 새 게임 몸(가슴 쪽 점이 적어 고해상도 새 몸으로 밀어냄 기준을 잡음)
from_hi=cKDTree(P1); N1=None
bsF=np.array(bs['idx']).reshape(-1,3); fnn=np.cross(P1[bsF[:,1]]-P1[bsF[:,0]],P1[bsF[:,2]]-P1[bsF[:,0]]); N1=np.zeros_like(P1)
for i in range(3): np.add.at(N1,bsF[:,i],fnn)
g=np.unique(np.round(P1,4),axis=0,return_inverse=True)[1].ravel(); a=np.zeros((g.max()+1,3)); np.add.at(a,g,N1); N1=a[g]; N1/=np.linalg.norm(N1,axis=1)[:,None]+1e-12
fo=np.cross(P0[bsF[:,1]]-P0[bsF[:,0]],P0[bsF[:,2]]-P0[bsF[:,0]]); N0=np.zeros_like(P0)
for i in range(3): np.add.at(N0,bsF[:,i],fo)
g0=np.unique(np.round(P0,4),axis=0,return_inverse=True)[1].ravel(); a=np.zeros((g0.max()+1,3)); np.add.at(a,g0,N0); N0=a[g0]; N0/=np.linalg.norm(N0,axis=1)[:,None]+1e-12
for name in os.environ.get('CLOTH','tee').split(','):
    m=next(x for x in M['meshes'] if x['name']==name); G=np.array(m['pos'],float)
    dG=smooth(m,G,field(G,DF),int(E('SMN',12))); G2=G+dG; mv=np.linalg.norm(dG,axis=1)>1e-4
    _,j=tr.query(G); off0=((G-P0[j])*N0[j]).sum(1)
    for _ in range(3):
        _,j=from_hi.query(G2); off=((G2-P1[j])*N1[j]).sum(1); want=np.maximum(np.minimum(off0,0.1),E('CL',0.03))
        push=mv&(off<want)&(np.linalg.norm(G2-P1[j],axis=1)<0.5); G2[push]+=((want-off)[push])[:,None]*N1[j][push]
    renorm(m,G,G2,mv); m['pos']=np.round(G2,5).tolist(); print(name,'moved',int(mv.sum()),'max',round(float(np.linalg.norm(G2-G,axis=1).max()),3))
json.dump(M,open(dst,'w'),separators=(',',':'))
# RIG=1: 출렁임 뼈(breast_l·r, 새 몸과 같은 자리)를 뼈 목록 맨 뒤에 붙이고, 옷(티) 점에 가까운 새 몸 점의 breast 가중치를 옮김
if E('RIG',1)>0:
    Mn=json.load(open(new)); nb=[b['name'] for b in Mn['bones']]; bnb=next(m for m in Mn['meshes'] if m['name']=='body')
    In=np.array(bnb['skinIndex']).reshape(-1,4); Wn=np.array(bnb['skinWeight'],float).reshape(-1,4)
    bi=[]
    for s in ('l','r'):
        bd=next(b for b in Mn['bones'] if b['name']=='breast_'+s); M['bones'].append(dict(bd)); bi.append((nb.index('breast_'+s),len(M['bones'])-1))
    trn=cKDTree(P1)
    for name in os.environ.get('CLOTH','tee').split(','):
        m=next(x for x in M['meshes'] if x['name']==name); G=np.array(m['pos'],float)
        d,j=trn.query(G,8); w=1/(d+1e-3)**2; w/=w.sum(1,keepdims=True)
        wb=np.stack([((Wn[j]*(In[j]==src_)).sum(2)*w).sum(1) for src_,_ in bi],1)*(d[:,0]<0.35)[:,None]
        SI=np.array(m['skinIndex']).reshape(-1,4); SW=np.array(m['skinWeight'],float).reshape(-1,4); n_=0
        for v in np.nonzero(wb.sum(1)>0.01)[0]:
            s_=SW[v]*(1-wb[v].sum()); order=list(np.argsort(s_))
            for t,(_,dst_) in enumerate(bi):
                if wb[v,t]>0.005: k_=order.pop(0); s_[k_]=wb[v,t]; SI[v,k_]=dst_
            SW[v]=s_/s_.sum(); n_+=1
        m['skinIndex']=SI.ravel().tolist(); m['skinWeight']=np.round(SW,4).ravel().tolist(); print(name,'breast-weighted',n_)
    json.dump(M,open(dst,'w'),separators=(',',':')); print('bones',len(M['bones']))
