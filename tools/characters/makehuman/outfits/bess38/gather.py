# 안쪽 경계만 가운데로(점검표 8, 꼭지는 그대로): python3 gather.py 입력 출력 옮김(단위, .1=1cm)
import json,sys,numpy as np
M=json.load(open(sys.argv[1]));D=float(sys.argv[3])
sm=lambda u:np.clip(u,0,1)**2*(3-2*np.clip(u,0,1))
for m in M['meshes']:
  if m['name']!='skin':continue
  flat=not isinstance(m['pos'][0],list);P=np.array(m['pos'],float).reshape(-1,3)
  B=P[(P[:,0]>.3)&(P[:,0]<1.8)&(P[:,1]>3.2)&(P[:,1]<5.4)];t=B[np.argmax(B[:,2])]
  ax=np.abs(P[:,0]);sg=np.sign(P[:,0])
  vy=np.exp(-((P[:,1]-t[1])/.55)**2)*sm((P[:,2]-.4)/.5)        # 가슴 높이·앞쪽 살
  inner=sm((t[0]-ax)/t[0])                                        # 꼭지(0)→가운데(1)
  mv=D*inner*vy*sm(ax/.25)                                        # 가운데선 바로 위는 그대로(골 남김)
  P[:,0]=sg*(ax-mv);m['pos']=np.round(P,4).ravel().tolist() if flat else np.round(P,4).tolist()
json.dump(M,open(sys.argv[2],'w'),separators=(',',':'))
