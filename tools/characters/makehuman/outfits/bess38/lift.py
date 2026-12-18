# 가슴 덩어리만 위로(꼭지를 위팔 가운데 쪽으로, 점검표 3). python3 lift.py 입력 출력 올림(단위)
import json,sys,numpy as np
M=json.load(open(sys.argv[1]));L=float(sys.argv[3])
sm=lambda u:np.clip(u,0,1)**2*(3-2*np.clip(u,0,1))
for m in M['meshes']:
  if m['name']!='skin':continue
  flat=not isinstance(m['pos'][0],list);P=np.array(m['pos'],float).reshape(-1,3)
  ax=np.abs(P[:,0]);w=np.exp(-((ax-.95)/.7)**2-((P[:,1]-4.15)/.7)**2)*sm((P[:,2]-.5)/.6)
  P[:,1]+=L*w;m['pos']=np.round(P,4).ravel().tolist() if flat else np.round(P,4).tolist()
json.dump(M,open(sys.argv[2],'w'),separators=(',',':'))
