# 미진 몸이 바뀌었을 때 입던 옷을 새 몸으로 옮기기 (2026-12-27 미진6, 사용자 "4" = 172cm 몸으로 확정)
# python3 tools/mijin_refit.py <옛 몸.json> <새 몸.json> <옷 입은 옛 모델.json> <저장.json>
#  옛 몸·새 몸은 점 순서가 같다 → 옷 점마다 가장 가까운 옛 몸 삼각형 위 자리·살에서 뜬 높이를 재고 새 몸의 같은 자리에 같은 높이로 놓는다(tools/mijin_lace.py와 같은 방법).
#  몸에 없는 메시(옷)만 옮기고, 나머지 메시의 점·표정과 뼈는 새 몸 것으로 바꾼다. 가려 숨긴 몸 면(idx)과 옷의 뼈 무게는 그대로
import json,sys,numpy as np
from scipy.spatial import cKDTree
OB,NB,OM=[json.load(open(f)) for f in sys.argv[1:4]];A=lambda m,k,n:np.array(m[k],float).reshape(-1,n)
ob=next(m for m in OB['meshes'] if m['name']=='body');nb=next(m for m in NB['meshes'] if m['name']=='body');kp,tp=A(ob,'pos',3),A(nb,'pos',3);kt=np.array(ob['idx']).reshape(-1,3);assert len(kp)==len(tp)
def vnorm(p,t):
  _,inv=np.unique(p.round(3),axis=0,return_inverse=True);inv=inv.ravel();fn=np.cross(p[t[:,1]]-p[t[:,0]],p[t[:,2]]-p[t[:,0]]);n=np.zeros((inv.max()+1,3))
  for c in range(3):np.add.at(n,inv[t[:,c]],fn)
  n=n[inv];return n/(np.linalg.norm(n,axis=1,keepdims=True)+1e-9)
kN,tN=vnorm(kp,kt),vnorm(tp,kt);tc=cKDTree(kp[kt].mean(1))
def bind(x):
  _,c=tc.query(x,k=24);tr=kt[c];a,b,c_=kp[tr[...,0]],kp[tr[...,1]],kp[tr[...,2]]
  v0,v1,v2=b-a,c_-a,x[:,None]-a;d00=(v0*v0).sum(-1);d01=(v0*v1).sum(-1);d11=(v1*v1).sum(-1);d20=(v2*v0).sum(-1);d21=(v2*v1).sum(-1);den=d00*d11-d01*d01+1e-12
  v=(d11*d20-d01*d21)/den;w=(d00*d21-d01*d20)/den;B=np.stack([1-v-w,v,w],-1).clip(0);B/=B.sum(-1,keepdims=True)
  P=B[...,0:1]*a+B[...,1:2]*b+B[...,2:3]*c_;m=np.linalg.norm(x[:,None]-P,axis=-1).argmin(1);r=np.arange(len(x));return tr[r,m],B[r,m]
NM={m['name']:m for m in NB['meshes']}
for m in OM['meshes']:
  if m['name'] in NM:
    for k in('pos','morph'):
      if k in NM[m['name']]:m[k]=NM[m['name']][k]
    m.pop('n',None);m.pop('nrm',None);continue
  x=A(m,'pos',3);tr,B=bind(x);mix=lambda a:(a[tr]*B[...,None]).sum(1);un=lambda a:a/(np.linalg.norm(a,axis=1,keepdims=True)+1e-9)
  Nk=un(mix(kN));off=x-mix(kp);sd=(off*Nk).sum(1);tan=off-sd[:,None]*Nk;D=mix(tp)+sd[:,None]*un(mix(tN))+tan-x
  _,inv=np.unique(x.round(3),axis=0,return_inverse=True);inv=inv.ravel();t=inv[np.array(m['idx']).reshape(-1,3)]   # 이동량을 이웃과 조금 고르게(가장자리 톱니 막기)
  E=np.unique(np.concatenate([t[:,[i,j]] for i in range(3) for j in range(3) if i!=j]),axis=0);nn=inv.max()+1;cnt=np.bincount(inv,minlength=nn)[:,None];deg=np.maximum(np.bincount(E[:,0],minlength=nn),1)[:,None]
  u=np.zeros((nn,3));np.add.at(u,inv,D);u/=cnt
  for _ in range(4):
    a=np.zeros_like(u);np.add.at(a,E[:,0],u[E[:,1]]);u=.5*u+.5*a/deg
  y=x+u[inv];L=isinstance(m['pos'][0],list);m['pos']=y.round(4).tolist() if L else y.round(4).ravel().tolist()
  if 'n' in m:
    n=vnorm(y,np.array(m['idx']).reshape(-1,3)).round(3);m['n']=n.tolist() if isinstance(m['n'][0],list) else n.ravel().tolist()
  print(m['name'],'점',len(y),'옮긴 거리 중간 %.3f 최대 %.3f'%(np.median(np.linalg.norm(y-x,axis=1)),np.linalg.norm(y-x,axis=1).max()))
OM['bones']=NB['bones'];json.dump(OM,open(sys.argv[4],'w'),separators=(',',':'))
