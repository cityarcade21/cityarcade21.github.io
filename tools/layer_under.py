# 속옷감(셔츠)이 겉옷(재킷) 밖으로 삐져나온 점을 겉옷 안쪽으로 넣기 (2026-12-17 어려운 일 30, 메이 승무원 재킷 가슴 흰 점)
# 옷을 다른 몸으로 옮길 때(tools/fit_other.py) 겉·속 간격(약 .03)이 군데군데 뒤집혀 속옷감이 겉옷을 뚫음.
# 겉옷 면을 촘촘히 찍은 점에서 속옷감 점까지의 높이를 재, 겉옷 면 바로 위·아래(옆으로 LAT 안)인데 -GAP보다 높으면 -GAP로 내림. 겉옷 가장자리 밖(보이는 셔츠)은 그대로.
# python3 tools/layer_under.py <옷.json> [속=sshirt] [겉=jacket]   또는 fit_other.py에서 under(ms)
import json,sys,numpy as np
from scipy.spatial import cKDTree
GAP=.06;LAT=.03;EDGE=.1
def _samples(P,F,n=6):
  bw=np.array([((a+.33)/n,(b+.33)/n,1-(a+.33)/n-(b+.33)/n) for a in range(n) for b in range(n-a)])
  Q=np.einsum('kj,fjd->fkd',bw,P[F]).reshape(-1,3);fn=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]);fn/=np.linalg.norm(fn,axis=1,keepdims=True)+1e-12
  return Q,np.repeat(fn,len(bw),0)
def under(ms,inner='sshirt',outer='jacket',it=8,top=0):   # top: 속옷감 맨 위에서 이만큼(깃)은 건드리지 않음
  M={m['name']:m for m in ms}
  if inner not in M or outer not in M:return 0
  J=np.array(M[outer]['pos'],float).reshape(-1,3);JF=np.array(M[outer]['idx']).reshape(-1,3);S=np.array(M[inner]['pos'],float).reshape(-1,3);SF=np.array(M[inner]['idx']).reshape(-1,3)
  # 겉옷 바깥 방향: 면 법선이 뒤집힌 겹(깃 안쪽)도 있으니 겉옷 중심축에서 바깥을 향하게 맞춤
  YT=S[:,1].max()-top if top else 1e9
  Q,N=_samples(J,JF);c=J.mean(0);out=Q-c;out[:,1]=0;N=np.where(((N*out).sum(1)<0)[:,None],-N,N);t=cKDTree(Q);tot=0
  for _ in range(it):
    # 점 + 면 가운데가 뚫는 면의 세 점
    dd,jj=t.query(S);v=S-Q[jj];h=(v*N[jj]).sum(1);lat=np.linalg.norm(v-h[:,None]*N[jj],axis=1);bad=(lat<LAT)&(h>-GAP)&(h<.5)&(S[:,1]<YT)
    C=S[SF].mean(1);dc,jc=t.query(C);vc=C-Q[jc];hc=(vc*N[jc]).sum(1);lc=np.linalg.norm(vc-hc[:,None]*N[jc],axis=1);bf=(lc<LAT)&(hc>-GAP*.5)&(hc<.5)&(C[:,1]<YT)
    push=np.zeros(len(S));push[bad]=h[bad]+GAP
    for k in range(3):np.maximum.at(push,SF[bf,k],hc[bf]+GAP)
    mv=push>0
    if not mv.any():break
    S[mv]-=push[mv,None]*N[jj[mv]];tot+=int(mv.sum())
  # 겉옷에 완전히 덮인 속옷감 면은 뺌(자세가 바뀌어도 뚫고 나올 일이 없게). 겉옷 가장자리(한 면만 붙은 변)에서 EDGE 넘게 안쪽인 곳만
  key={};w=np.array([key.setdefault(tuple(p),len(key)) for p in J.round(3)]);E={}
  for f in w[JF]:
    for a,b in ((f[0],f[1]),(f[1],f[2]),(f[2],f[0])):
      if a!=b:E[(min(a,b),max(a,b))]=E.get((min(a,b),max(a,b)),0)+1
  WP=np.zeros((len(key),3));WP[w]=J;B=np.array([e for e,c in E.items() if c==1])
  if len(B):
    bt=cKDTree(np.concatenate([WP[B[:,0]]*(1-u)+WP[B[:,1]]*u for u in np.linspace(0,1,9)]))
    dd,jj=t.query(S);v=S-Q[jj];h=(v*N[jj]).sum(1);lat=np.linalg.norm(v-h[:,None]*N[jj],axis=1);cov=(lat<LAT)&(np.abs(h)<.5)&(S[:,1]<YT)&(bt.query(S)[0]>EDGE)
    keep=~cov[SF].all(1);M[inner]['idx']=SF[keep].tolist() if isinstance(M[inner]['idx'][0],list) else SF[keep].reshape(-1).tolist();print(' cut faces',int((~keep).sum()),'/',len(SF))
  M[inner]['pos']=S.round(4).tolist() if isinstance(M[inner]['pos'][0],list) else S.round(4).reshape(-1).tolist()
  return tot
if __name__=='__main__':
  f=sys.argv[1];d=json.load(open(f));n=under(d['meshes'],*sys.argv[2:4]);print(f,'moved',n);json.dump(d,open(f,'w'),separators=(',',':'))
