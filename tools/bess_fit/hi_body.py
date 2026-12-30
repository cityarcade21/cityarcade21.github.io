# 베스 몸을 촘촘한 몸(약 2만 8천 면)으로 바꾸기 (2026-12-30 프린세스토크2, 사용자 선택 "촘촘한 몸으로 변경")
# 까닭: 게임 몸이 5,600면이라 턱선이 각져 보임. 미도리(tools/midori_fit/hi_body.py)와 달리 MakeHuman 기본 몸이 아니라
#       줄이기 전 원본 베스 몸을 바탕으로 쓴다(얼굴 모양·표정 자료·뼈 무게가 원본 그대로). 그 위에 게임 몸의 손질(가슴·어깨·허리·치수 맞춤)만 고르게 옮김.
# 원본 몸 만들기: bash tools/characters/makehuman/princess/make_all.sh <작업>  →  cd 그 폴더 && KEEPBODY=1 python3 make_princess.py <작업>/n <작업>/hb looks/v1_nobun.json
# python3 tools/bess_fit/hi_body.py <작업>/hb/princess.json <게임 모델.json> <저장.json>   환경값 SM(이동 고르게 횟수 12) KEEPALL=1(옷에 가려 지운 면도 살림)
# 몸 면 번호가 바뀌므로 옷 hide는 tools/midori_fit/remap_hide.py로 옮길 것
import sys,os,json,numpy as np
from scipy.spatial import cKDTree
hi,game,out=sys.argv[1:4]
H=json.load(open(hi));hb=next(m for m in H['meshes'] if m['name']=='body')
B=json.load(open(game));G=next(m for m in B['meshes'] if m['name']=='body')
A=lambda m,k,n:np.array(m[k],float).reshape(-1,n)
HP=A(hb,'pos',3);HU=A(hb,'uv',2);HI=np.array(hb['idx']).reshape(-1,3);HSI=np.array(hb['skinIndex']).reshape(len(HP),-1);HSW=A(hb,'skinWeight',HSI.shape[1])
GP=A(G,'pos',3);GU=A(G,'uv',2);GI=np.array(G['idx']).reshape(-1,3)
# uv로 원본 몸 점 → 게임 몸 자리
tr=cKDTree(GU[GI].mean(1));K=min(16,len(GI))
def locate(Q):
    _,ks=tr.query(Q,K);best=np.full(len(Q),-9.);gp=np.zeros((len(Q),3))
    for j in range(K):
        T=GI[ks[:,j]];a,b,c=GU[T[:,0]],GU[T[:,1]],GU[T[:,2]];v0,v1,v2=b-a,c-a,Q-a
        d00=(v0*v0).sum(1);d01=(v0*v1).sum(1);d11=(v1*v1).sum(1);d20=(v2*v0).sum(1);d21=(v2*v1).sum(1);den=d00*d11-d01*d01
        ok=np.abs(den)>1e-14;den=np.where(ok,den,1);v=(d11*d20-d01*d21)/den;w=(d00*d21-d01*d20)/den;l=np.stack([1-v-w,v,w],1);e=np.where(ok,l.min(1),-9)
        up=e>best;lc=np.clip(l,0,None);lc/=lc.sum(1,keepdims=True)+1e-12
        gp[up]=(lc[up][:,:,None]*GP[T[up]]).sum(1);best[up]=e[up]
    return gp,best
gp,e=locate(HU);D=gp-HP;ok=(e>-.02)&(np.linalg.norm(D,axis=1)<1.2)
# 이음매에서 갈라진 점은 자리로 묶어 함께 움직임
_,w=np.unique(np.round(HP,4),axis=0,return_inverse=True);w=w.ravel();nw=w.max()+1
Dw=np.zeros((nw,3));cnt=np.zeros(nw);np.add.at(Dw,w[ok],D[ok]);np.add.at(cnt,w[ok],1);has=cnt>0;Dw[has]/=cnt[has][:,None]
Pw=np.zeros((nw,3));Pw[w]=HP
if (~has).any():_,nn=cKDTree(Pw[has]).query(Pw[~has]);Dw[~has]=Dw[np.where(has)[0][nn]]
E_=np.unique(np.sort(np.concatenate([w[HI[:,[0,1]]],w[HI[:,[1,2]]],w[HI[:,[2,0]]]]),1),axis=0);E_=E_[E_[:,0]!=E_[:,1]]
deg=np.zeros(nw);np.add.at(deg,E_[:,0],1);np.add.at(deg,E_[:,1],1);deg=np.maximum(deg,1)
for it in range(int(os.environ.get('SM',12))):
    S=np.zeros((nw,3));np.add.at(S,E_[:,0],Dw[E_[:,1]]);np.add.at(S,E_[:,1],Dw[E_[:,0]]);Dw=.5*Dw+.5*S/deg[:,None]
P=HP+Dw[w]
# 게임 몸에서 옷에 가려 지운 면은 그대로 지움
if os.environ.get('KEEPALL')=='1':keep=np.ones(len(HI),bool)
else:
    _,fe=locate(HU[HI].mean(1));keep=fe>-.02
    # 작은 구멍(60면 아래)은 메우고 작은 섬은 지움
    from scipy.sparse import coo_matrix
    from scipy.sparse.csgraph import connected_components
    ed={}
    for fi,t in enumerate(w[HI]):
        for a,b in ((t[0],t[1]),(t[1],t[2]),(t[2],t[0])):ed.setdefault((min(a,b),max(a,b)),[]).append(fi)
    pr=np.array([p for p in ed.values() if len(p)==2])
    for val in (False,True):
        q=pr[(keep[pr[:,0]]==val)&(keep[pr[:,1]]==val)];_,lab=connected_components(coo_matrix((np.ones(len(q)),(q[:,0],q[:,1])),shape=(len(HI),)*2),directed=False)
        sz=np.bincount(lab);keep[(keep==val)&(sz[lab]<60)]=not val
if os.environ.get('DUMP'):np.save(os.environ['DUMP'],np.stack([keep,fe if os.environ.get('KEEPALL')!='1' else keep]))
F=HI[keep];used=np.unique(F);re=np.full(len(HP),-1);re[used]=np.arange(len(used));F=re[F]
N=np.zeros((nw,3));fn=np.cross(P[HI[:,1]]-P[HI[:,0]],P[HI[:,2]]-P[HI[:,0]])
for k in range(3):np.add.at(N,w[HI[:,k]],fn)
N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9
pk=lambda k,a,r:(np.round(a,r).tolist() if isinstance(G[k][0],list) else np.round(a,r).ravel().tolist())   # 칸마다 게임 모델의 적는 꼴을 따름
m=dict(G);m.update(pos=pk('pos',P[used],4),uv=pk('uv',HU[used],5),idx=F.ravel().tolist(),skinIndex=HSI[used].ravel().astype(int).tolist(),skinWeight=np.round(HSW[used],4).ravel().tolist())
if 'n' in G:m['n']=pk('n',N[w[used]],3)
m.pop('wA',None)
if 'morph' in G:   # 표정: 원본 몸의 것(게임 몸에 있던 이름만)
    mo={}
    for k in G['morph']:
        s=hb['morph'][k];i=np.array(s['i']);d=np.array(s['d'],float).reshape(-1,3);q=re[i]>=0;mo[k]={**s,'i':re[i[q]].tolist(),'d':np.round(d[q],4).ravel().tolist()}
    m['morph']=mo
B['meshes']=[m if x['name']=='body' else x for x in B['meshes']];B['HIBODY']=1
json.dump(B,open(out,'w'),separators=(',',':'))
hd=HP[:,1]>6.6
print(os.path.basename(game),'점',len(used),'면',len(F),'/ 못 찾은 점',int((~ok).sum()),'지운 면',int((~keep).sum()),'/ 이동 평균',np.linalg.norm(Dw[w],axis=1).mean().round(4),'최대',np.linalg.norm(Dw[w],axis=1).max().round(3),'머리 평균',np.linalg.norm(Dw[w][hd],axis=1).mean().round(4),'머리 고르기 전',np.linalg.norm(D[ok&hd],axis=1).mean().round(4))
