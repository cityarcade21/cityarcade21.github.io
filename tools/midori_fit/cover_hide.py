# 옷에 덮인 몸 면 숨기기(2026-12-17 어려운 일 28): 자료실 옷은 delete_verts가 없는 것이 많아 팔을 들면 옷 밑 살이 얼룩처럼 뚫고 나옴.
# 몸 점에서 바깥(법선)으로 쏜 선이 RAY 안에서 옷 면에 닿으면 덮인 점, 세 점 모두 덮인 몸 면만 hide에 더함(밑단·소매 끝 한 줄은 남음. 헐렁한 치마 속 다리는 멀어서 남음).
# python3 tools/midori_fit/cover_hide.py <몸.json> <옷.json> …   환경값 RAY(기본 0.35)
import json,sys,os,numpy as np
from scipy.spatial import cKDTree
RAY=float(os.environ.get('RAY',.35))
b=next(m for m in json.load(open(sys.argv[1]))['meshes'] if m['name']=='body');BP=np.array(b['pos'],float).reshape(-1,3);BF=np.array(b['idx']).reshape(-1,3)
# 같은 자리 점(이음매)은 법선을 함께 씀
key=np.round(BP,4);_,inv=np.unique(key,axis=0,return_inverse=True);inv=inv.ravel()
fn=np.cross(BP[BF[:,1]]-BP[BF[:,0]],BP[BF[:,2]]-BP[BF[:,0]]);WN=np.zeros((inv.max()+1,3))
for k in range(3):np.add.at(WN,inv[BF[:,k]],fn)
VN=WN[inv];VN/=np.linalg.norm(VN,axis=1,keepdims=True)+1e-9
for f in sys.argv[2:]:
  O=json.load(open(f));TA=[];TB=[];TC=[]
  for m in O['meshes']:
    if m['name']=='heels':continue
    P=np.array(m['pos'],float).reshape(-1,3);F=np.array(m['idx']).reshape(-1,3);TA.append(P[F[:,0]]);TB.append(P[F[:,1]]);TC.append(P[F[:,2]])
  TA=np.concatenate(TA);TB=np.concatenate(TB);TC=np.concatenate(TC);cen=(TA+TB+TC)/3;tct=cKDTree(cen)
  rad=np.percentile(np.linalg.norm(TA-cen,axis=1),99)
  cov=np.zeros(len(BP),bool)
  near=tct.query_ball_point(BP+VN*RAY*.5,RAY*.5+rad)
  for i,c in enumerate(near):
    if not c:continue
    o=BP[i];dv=VN[i];a,b_,cc=TA[c],TB[c],TC[c];e1=b_-a;e2=cc-a;pv=np.cross(dv,e2);det=(e1*pv).sum(1);ok=np.abs(det)>1e-12;iv=np.where(ok,1/np.where(ok,det,1),0)
    tv=o-a;u=(tv*pv).sum(1)*iv;qv=np.cross(tv,e1);v=(qv*dv).sum(1)*iv;t=(qv*e2).sum(1)*iv
    cov[i]=np.any(ok&(u>=0)&(v>=0)&(u+v<=1)&(t>-.02)&(t<RAY))
  hid=set(np.where(cov[BF].all(1))[0].tolist());n0=len(hid)
  H=O.get('hide',[])
  for s,n in zip(H[0::2],H[1::2]):hid.update(range(s,s+n))
  L=sorted(hid);out=[];i=0
  while i<len(L):
    j=i
    while j+1<len(L) and L[j+1]==L[j]+1:j+=1
    out+=[L[i],j-i+1];i=j+1
  O['hide']=out;json.dump(O,open(f,'w'),separators=(',',':'));print(os.path.basename(f),'덮인 면',n0,'숨김 합',len(L),'/',len(BF))
