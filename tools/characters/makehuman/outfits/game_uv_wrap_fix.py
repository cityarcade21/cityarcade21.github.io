# game_uv_seam_fix.py로 고친 면 가운데 '그림판 좌우 끝이 맞닿는 이음매(u 0↔W)'를 가로지르던 면을 다시 고침(2026-12-13 세리나비키니5: 장교 군복 벨트 뒤 가운데 끊김)
#  원인: seam_fix는 이웃 면 한가운데 색을 써서, 벨트처럼 가는 띠 높이의 면은 띠 위·아래 바탕색을 집어 띠가 끊김
#  고침: 그 면의 세 점이 원래 가진 높이(v)는 그대로 두고, u만 많은 쪽 점들의 값으로 모음 → 띠가 제 높이로 이어짐
# python3 game_uv_wrap_fix.py <지금 옷.json> <seam_fix 전 옷.json(git show로 꺼냄)> <조각> [W=0.5] [vmax=0.9]
import json,sys,numpy as np
cur,old,name=sys.argv[1:4];W=float(sys.argv[4]) if len(sys.argv)>4 else .5;vmax=float(sys.argv[5]) if len(sys.argv)>5 else .9
N=json.load(open(cur));O=json.load(open(old));n=[x for x in N['meshes'] if x['name']==name][0];o=[x for x in O['meshes'] if x['name']==name][0]
n0=len(o['pos']);assert n['pos'][:n0]==o['pos']
In=np.array(n['idx']).reshape(-1,3);Io=np.array(o['idx']).reshape(-1,3);U=np.array(o['uv']);c=0
for f in np.where((In!=Io).any(1))[0]:
  u,v=U[Io[f],0],U[Io[f],1];lo=u<.07*W;hi=u>.93*W
  if not((lo|hi).all() and lo.any() and hi.any() and np.ptp(v)<.06 and v.max()<vmax):continue
  maj=lo if lo.sum()>=2 else hi;e=float(u[maj].mean())      # 끝값(0·W)은 섬 밖 바탕색을 집으므로 많은 쪽 점들의 u를 씀
  for k in range(3):n['uv'][In[f,k]]=[float(np.clip(u[k] if maj[k] else e,.024*W,.976*W)),float(v[k])]   # 그림판 칸 끝에서는 옆 칸 색(셔츠 등)이 번지므로 조금 안쪽으로
  c+=1
json.dump(N,open(cur,'w'),separators=(',',':'));print('다시 고친 면',c)
