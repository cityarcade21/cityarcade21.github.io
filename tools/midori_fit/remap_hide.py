# 몸 면 번호가 바뀐 뒤(낮은 면 → 촘촘한 몸) 옷의 hide(숨길 몸 면 범위)를 새 몸 번호로 옮기기 (2026-12-17 어려운 일 28)
# 새 몸 면의 가운데에서 가장 가까운 옛 몸 면이 숨겨져 있었으면 숨김. python3 tools/midori_fit/remap_hide.py <옛 몸.json> <새 몸.json> <옷.json> …
import json,sys,numpy as np
from scipy.spatial import cKDTree
def body(f):
    b=next(m for m in json.load(open(f))['meshes'] if m['name']=='body');P=np.array(b['pos'],float).reshape(-1,3);F=np.array(b['idx']).reshape(-1,3);return P[F].mean(1)
CO=body(sys.argv[1]);CN=body(sys.argv[2]);_,nn=cKDTree(CO).query(CN)
for f in sys.argv[3:]:
    O=json.load(open(f))
    if not isinstance(O,dict) or not O.get('hide'):continue
    H=O['hide'];old=np.zeros(len(CO),bool)
    for s,n in zip(H[0::2],H[1::2]):old[s:s+n]=True
    L=np.where(old[nn])[0].tolist();out=[];i=0
    while i<len(L):
        j=i
        while j+1<len(L) and L[j+1]==L[j]+1:j+=1
        out+=[L[i],j-i+1];i=j+1
    O['hide']=out;json.dump(O,open(f,'w'),separators=(',',':'));print(f.split('/')[-1],'옛',int(old.sum()),'새',len(L))
