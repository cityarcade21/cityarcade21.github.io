import json,sys,numpy as np
from scipy.spatial import cKDTree
p=sys.argv[1];d=json.load(open(p))
for m in d['meshes']:
  W=np.array(m['skinWeight'],float).reshape(-1,4);I=np.array(m['skinIndex']).reshape(-1,4);P=np.array(m['pos'],float).reshape(-1,3)
  bad=np.isnan(W).any(1)|(W.sum(1)<1e-6)
  if bad.any():
    t=cKDTree(P[~bad]);_,j=t.query(P[bad]);gi=np.nonzero(~bad)[0][j]
    W[bad]=W[gi];I[bad]=I[gi];print(m['name'],'fixed',int(bad.sum()))
    nested=isinstance(m['skinWeight'][0],list)
    m['skinWeight']=W.round(4).tolist() if nested else W.round(4).ravel().tolist();m['skinIndex']=I.tolist() if nested else I.ravel().tolist()
json.dump(d,open(p,'w'),separators=(',',':'))
