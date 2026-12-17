# 뼈 자리 점검(2026-12-17 어려운 일 27, 미도리 팔 재발 방지): 게임 모델의 뼈가 그 인물 몸에 맞는 MakeHuman 골격과 같은지, 좌우가 같은지 봄.
# python3 tools/bone_check.py <게임 모델.json> [맞는 골격.json(이름:[head,tail], 예 tools/characters/makehuman/midori/rig_fix_b162.json)]
# 맞는 골격 만드는 법: hero_v2.json targets에 그 인물 몸 값(settings)을 덮고 parts 없이 build.py → base.npy의 joint 상자 가운데 × 0.913 (tools/midori_rig.py 머리말)
# 0.05를 넘는 줄이 나오면 고칠 것(머리 쪽은 목 늘이기만큼 차이 날 수 있음). 끝 코드 1 = 문제 있음
import json,sys,numpy as np
B={b['name']:b for b in json.load(open(sys.argv[1]))['bones']};bad=0
for n,b in B.items():
  if n.endswith('_l') and n[:-2]+'_r' in B:
    h=np.array(b['head']);r=np.array(B[n[:-2]+'_r']['head'])*[-1,1,1]
    if np.abs(h-r).max()>0.05:print('좌우 다름',n,np.round(h,2).tolist(),np.round(r,2).tolist());bad=1
if len(sys.argv)>2:
  R=json.load(open(sys.argv[2]))
  for n,b in B.items():
    if n in R and n!='Root' and np.abs(np.array(b['head'])-np.array(R[n][0])).max()>0.05:print('골격과 다름',n,np.round(b['head'],2).tolist(),np.round(R[n][0],2).tolist());bad=1
print('문제 없음' if not bad else '문제 있음');sys.exit(bad)
