# 치마 아랫단 톱니 없애기(70차, 2026-12-06). skirthem.py는 가운데값보다 낮은 점만 올려서 높은 점(-0.67)과 낮은 점(-0.8)이 번갈아 톱니가 됐다.
# 아랫단 둘레(가장자리) 점을 모두 가장 낮은 높이로 맞춘다. python3 skirthem2.py 입력.json 출력.json  (치마 = 이름 shorts)
import json,sys,numpy as np
from collections import Counter
M=json.load(open(sys.argv[1])); m=[x for x in M['meshes'] if x['name']=='shorts'][0]
flat=not isinstance(m['pos'][0],list)
S=np.array(m['pos'],float).reshape(-1,3); I=np.array(m['idx']).reshape(-1,3)
K={}; W=np.array([K.setdefault(tuple(np.round(p,3)),len(K)) for p in S]); J=W[I]
E=Counter(tuple(sorted(e)) for t in J for e in ((t[0],t[1]),(t[1],t[2]),(t[2],t[0])))
bw=set(v for e,c in E.items() if c==1 for v in e)
y0=S[:,1].min(); hem=np.array([i for i in range(len(S)) if W[i] in bw and S[i,1]<y0+0.25])
S[hem,1]=y0
m['pos']=np.round(S,5).ravel().tolist() if flat else np.round(S,5).tolist(); m.pop('n',None)
json.dump(M,open(sys.argv[2],'w'),separators=(',',':'))
print('hem2',len(hem),'->',round(y0,3))
