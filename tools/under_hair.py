# 긴 뒷머리 밖으로 튀어나온 옷(후드 모자 등)을 머리카락 안쪽으로 넣기 (2026-12-17 어려운 일 30, 메이 후드 모자가 뒷머리를 뚫음)
# 등 쪽(z<0) 옷 점이 그 자리 머리카락 바깥 면(가까운 머리카락 점들의 가장 뒤 z)보다 GAP 안쪽에 오도록 z를 당김. 머리카락이 없는 자리는 그대로.
# python3 tools/under_hair.py <인물 몸.json> <옷.json>   또는 fit_other.py에서 tuck(ms,HAIR점)
import json,sys,numpy as np
from scipy.spatial import cKDTree
GAP=.14;RAD=.14
def tuck(ms,H):
  H=H[H[:,2]<-.3]
  if not len(H):return 0
  t=cKDTree(H[:,:2]);n=0
  for m in ms:
    if m['name']=='heels':continue
    P=np.array(m['pos'],float).reshape(-1,3);c=np.where(P[:,2]<-.3)[0];nb=t.query_ball_point(P[c,:2],RAD)
    for i,q in zip(c,nb):
      if len(q)<3:continue
      lim=H[q,2].min()+GAP
      if P[i,2]<lim:P[i,2]=lim;n+=1
    m['pos']=P.round(4).tolist() if isinstance(m['pos'][0],list) else P.round(4).reshape(-1).tolist()
  return n
def hair(f):   # 머리카락은 길쭉한 면이 드문드문 → 면 위를 촘촘히 찍은 점
  m=next(m for m in json.load(open(f))['meshes'] if m['name']=='hair');P=np.array(m['pos'],float).reshape(-1,3);F=np.array(m['idx']).reshape(-1,3);n=8
  bw=np.array([(a/n,b/n,1-a/n-b/n) for a in range(n+1) for b in range(n+1-a)]);return np.einsum('kj,fjd->fkd',bw,P[F]).reshape(-1,3)
if __name__=='__main__':
  d=json.load(open(sys.argv[2]));print(sys.argv[2],'moved',tuck(d['meshes'],hair(sys.argv[1])));json.dump(d,open(sys.argv[2],'w'),separators=(',',':'))
