# 미도리 골격 새로 넣기(2026-12-17 어려운 일 27, 사용자 "케이 뼈로 만든 게 문제라면 새로 골격을 제작")
# 원인: make_base_p.sh가 케이 뼈를 붙였고, midori_bones.py(살 무게로 잰 값)는 어깨·쇄골을 좌우 다르게·낮게 잡아 팔을 들면 어깨가 꺼짐.
# 방법: 미도리 몸 값(settings/fix_b162.json)으로 MakeHuman 골격(rig.game_engine)을 다시 계산한 것 = tools/characters/makehuman/midori/rig_fix_b162.json(×0.913)
#   (만드는 법: hero_v2.json targets + fix_b162 targets, parts 없이 build.py → base.npy의 joint 상자 가운데. 케이로 같은 계산을 하면 케이 게임 뼈와 똑같이 나옴)
#   머리 뼈는 목 늘이기(midori_neck.py +0.3)만큼 올림. Root는 그대로(발 자리)
# python3 tools/midori_rig.py 파일.json …   (bones가 있는 파일을 그 자리에서 고침)
import json,sys,os
R=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'characters/makehuman/midori/rig_fix_b162.json')));UP=0.3
for f in sys.argv[1:]:
  M=json.load(open(f));n=0
  for b in M.get('bones',[]):
    r=R.get(b['name'])
    if not r or b['name']=='Root':continue
    h,t=list(r[0]),list(r[1])
    if b['name']=='neck_01':t[1]+=UP
    elif h[1]>=6.5:h[1]+=UP;t[1]+=UP
    b['head']=h;b['tail']=t;n+=1
  json.dump(M,open(f,'w'),separators=(',',':'));print(f,'뼈',n)
