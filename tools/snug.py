# 속옷처럼 얇은 옷이 살에서 떠 보일 때 살 가까이로 당기기 (2026-12-17 어려운 일 30, 메이 팬티 mh338 골반 옆 끈이 뜸)
# 옷 점마다 몸 면까지의 높이를 재어 MAXH보다 높으면 MAXH로 내림.   python3 tools/snug.py <몸.json> <옷.json> <옷 이름> [MAXH=.085]
import json,sys,numpy as np
from scipy.spatial import cKDTree
def snug(ms,BP,BF,name,MAXH=.085):
  n=6;bw=np.array([((a+.33)/n,(c+.33)/n,1-(a+.33)/n-(c+.33)/n) for a in range(n) for c in range(n-a)])
  Q=np.einsum('kj,fjd->fkd',bw,BP[BF]).reshape(-1,3);fn=np.cross(BP[BF[:,1]]-BP[BF[:,0]],BP[BF[:,2]]-BP[BF[:,0]]);fn/=np.linalg.norm(fn,axis=1,keepdims=True)+1e-12;N=np.repeat(fn,len(bw),0);t=cKDTree(Q);k=0
  for m in ms:
    if m['name']!=name:continue
    P=np.array(m['pos'],float).reshape(-1,3);dd,jj=t.query(P);h=((P-Q[jj])*N[jj]).sum(1);s=h>MAXH;P[s]-=(h[s]-MAXH)[:,None]*N[jj[s]];k+=int(s.sum())
    m['pos']=P.round(4).tolist() if isinstance(m['pos'][0],list) else P.round(4).reshape(-1).tolist()
  return k
if __name__=='__main__':
  b=next(m for m in json.load(open(sys.argv[1]))['meshes'] if m['name']=='body');d=json.load(open(sys.argv[2]))
  print('moved',snug(d['meshes'],np.array(b['pos'],float).reshape(-1,3),np.array(b['idx']).reshape(-1,3),sys.argv[3],float(sys.argv[4]) if len(sys.argv)>4 else .085));json.dump(d,open(sys.argv[2],'w'),separators=(',',':'))
