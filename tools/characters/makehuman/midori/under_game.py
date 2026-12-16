# 미도리 저장소용 바탕 게임 모델 만들기(2026-12-16 어려운 일 25). 맨몸 모델은 공개 저장소에 넣지 않으므로
# 온전한 몸 게임 모델에 케이 비키니 윗도리(bikiniwide의 bktop)와 속옷 mh23(팬티)을 입히고, 이 둘이 조금이라도 덮는 몸 면은 빼 버린다(2단계에서 고해상도 살로 테두리를 메움).
# 1단계: python3 under_game.py cut <온전한 몸.json> <bikiniwide 옮긴 것.json> <mh23 옮긴 것.json> <출력.json>
#   옮긴 것 = BASE=<온전한 몸> UVFULL=<고해상도 온전한 몸> FULL=<같은 것> python3 tools/fit_other.py midori bikiniwide 23 의 결과(chars/midori/outfits/)
# 2단계: python3 under_game.py add <1단계.json> <1단계를 BASE로 다시 옮긴 bikiniwide.json> <출력 under_game.json>
#   → 1단계 몸 + bktop(bikiniwide_01.jpg)·mh23(mh23.jpg) + 덮이지 않은 테두리 살(skinb, body.jpg)
import json,sys,numpy as np
from scipy.spatial import cKDTree
mode,A=sys.argv[1:3];OUT=sys.argv[-1];M=json.load(open(A))
KEEP={'bktop':'bikiniwide_01.jpg','mh23':'mh23.jpg'}
OS=[json.load(open(f)) for f in sys.argv[3:-1]];O={'meshes':[m for o in OS for m in o['meshes'] if mode!='cut' or m['name'] in KEEP]}
if mode!='cut':O=OS[0]
if mode=='cut':
  body=next(m for m in M['meshes'] if m['name']=='body');P=np.array(body['pos']);F=np.array(body['idx']).reshape(-1,3)
  N=np.zeros_like(P);fn=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]])
  for k in range(3):np.add.at(N,F[:,k],fn)
  N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9
  T=[];
  for m in O['meshes']:
    if m['name'] in('skin','heels'):continue
    Q=np.array(m['pos']);G=np.array(m['idx']).reshape(-1,3);T.append(Q[G])
  T=np.concatenate(T);ta,tb,tc=T[:,0],T[:,1],T[:,2];tt=cKDTree(T.mean(1))
  RAY=.6;cov=np.zeros(len(P),bool)
  for i,(o,d) in enumerate(zip(P,N)):
    for s in (1,-1):   # 바깥·안쪽 두 방향(속옷이 살 안쪽으로 조금 묻힌 곳도)
      c=tt.query_ball_point(o+s*d*RAY*.5,RAY*.5+.4)
      if not c:continue
      a,b,cc=ta[c],tb[c],tc[c];e1=b-a;e2=cc-a;dv=s*d;pv=np.cross(dv,e2);det=(e1*pv).sum(1);ok=np.abs(det)>1e-9;inv=np.where(ok,1/np.where(ok,det,1),0)
      tv=o-a;u=(tv*pv).sum(1)*inv;qv=np.cross(tv,e1);v=(qv*dv).sum(1)*inv;t=(qv*e2).sum(1)*inv
      if np.any(ok&(u>=0)&(v>=0)&(u+v<=1)&(t>-.02)&(t<RAY)):cov[i]=True;break
  keep=~cov[F].any(1)
  # 덮인 면에 둘러싸인 작은 섬(가슴 끝 등)도 빼기: 빠진 면과 점을 두 개 이상 나누는 남은 면을 두 번 더 뺌
  for _ in range(2):
    rm=np.zeros(len(P),int);np.add.at(rm,F[~keep].ravel(),1);keep&=~((rm[F]>0).sum(1)>=2)
  body['idx']=F[keep].ravel().tolist()
  for m in O['meshes']:
    m=dict(m);m['tex']=KEEP[m['name']];M['meshes'].append(m)
  print('body faces',len(F),'->',int(keep.sum()))
else:
  for m in O['meshes']:
    if m['name']=='skin':m=dict(m);m['name']='skinb';m['tex']='body.jpg';M['meshes'].insert(1,m);print('skinb tris',len(m['idx'])//3)
json.dump(M,open(OUT,'w'),separators=(',',':'))
