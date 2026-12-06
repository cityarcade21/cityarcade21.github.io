import json,sys,numpy as np
from collections import Counter
src,dst,name=sys.argv[1:4]
M=json.load(open(src)); d={m['name']:m for m in M['meshes']}; m=d[name]
S=np.array(m['pos'],float).reshape(-1,3); I=np.array(m['idx']).reshape(-1,3)
K={};W=np.array([K.setdefault(tuple(np.round(p,4)),len(K)) for p in S]);J=W[I]
E=Counter(tuple(sorted(e)) for t in J for e in ((t[0],t[1]),(t[1],t[2]),(t[2],t[0])))
bw=set(v for e,c in E.items() if c==1 for v in e);bd=set(i for i in range(len(S)) if W[i] in bw)
y0=S[:,1].min(); hem=[v for v in bd if S[v,1]<y0+0.6]
ys=S[hem,1]; tgt=np.percentile(ys,50)
print('hem',len(hem),ys.min().round(3),ys.max().round(3),'->',tgt.round(3))
# 아랫단 둘레를 같은 높이로, 바로 위 줄은 절반만 따라 올라감
for v in hem: S[v,1]=max(S[v,1],tgt)
lo=[v for v in range(len(S)) if v not in bd and S[v,1]<tgt+0.05]
for v in lo: S[v,1]=tgt+0.05
m['pos']=S.round(5).tolist()
json.dump(M,open(dst,'w'),separators=(',',':'))
