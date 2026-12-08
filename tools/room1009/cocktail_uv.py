# 칵테일 원피스 u(가로 무늬 좌표)를 고리마다 실제 둘레 길이로 다시 매김 (2026-12-07 사용자 요청: 가슴 사이가 들어가 보이지 않고 한 덩어리처럼)
# 원인: 점이 가슴 사이에 촘촘히 몰려 있는데 u는 점마다 같은 간격이라, 가운데 무늬가 좁게 눌려 골처럼 보였음
# 사용: python3 tools/room1009/cocktail_uv.py room1009/outfits/cocktail.json  (고리 52개 × 점 65개 구조 전제)
import json,sys,numpy as np
f=sys.argv[1];d=json.load(open(f));m=d['meshes'][0]
P=np.array(m['pos']);U=np.array(m['uv'],float);W=65;H=len(P)//W;assert H*W==len(P)
for i in range(H):
    r=P[i*W:(i+1)*W];s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(r,axis=0),axis=1))]
    U[i*W:(i+1)*W,0]=s/s[-1]
m['uv']=[[round(a,4),round(b,4)] for a,b in U]
json.dump(d,open(f,'w'),separators=(',',':'))
