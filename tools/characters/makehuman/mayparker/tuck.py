# 귀 옆 머리카락을 귀 뒤로 넘기기(2026-12-17 메이파커, 귀걸이가 머리카락에 가려져서): python3 -I mayparker/tuck.py <king.json> [세기]
# 귓불(lobe.py) 둘레의 머리카락 점을 뒤(z-)로 밀어 귀 뒤에 걸친 모양으로. 위·아래로 갈수록 덜 민다
import json,sys,numpy as np
f=sys.argv[1]; K=float(sys.argv[2]) if len(sys.argv)>2 else 1.0
M=json.load(open(f)); sm=lambda t:np.clip(t,0,1)**2*(3-2*np.clip(t,0,1))
e=[m for m in M['meshes'] if m['name']=='earrings'][0]; E=np.array(e['pos']).reshape(-1,3)
ly,lz=E[:,1].max(),E[:,2].min()   # 고리 윗끝 높이, 고리 뒤끝
h=[m for m in M['meshes'] if m['name']=='hair'][0]; P=np.array(h['pos'],float).reshape(-1,3)
u=np.abs(P[:,0]); dy=P[:,1]-ly
w=sm((u-0.55)/0.2)*sm(1-np.abs(dy+0.2)/1.1)*sm((P[:,2]-(lz-0.35))/0.3)*K
zt=lz-0.12   # 귀걸이 뒤로
P[:,2]=P[:,2]+w*np.minimum(0,zt-P[:,2])
h['pos']=P.reshape(np.array(h['pos']).shape).tolist(); json.dump(M,open(f,'w'))
print('tuck moved',int((w>0.05).sum()))
