# 메이 어깨 모양 A(2026-12-17 메이5, 사용자 선택 1): MakeHuman 자료실 1597 "Shoulder Shape"(CC0) 1.0만큼의 점 이동을
# 이미 만든 게임 모델·댄스 옷에 그대로 더함(모델을 처음부터 다시 만들지 않음 — 촘촘한 몸·짧은 머리·옷 맞춤을 지키려고).
# 이동량은 tools/characters/makehuman/mayparker/shoulder_A.json(맨몸 MAY_BARE 몸에서 조절값 0과 1.0의 차이, 최대 0.9cm).
# 각 점은 가장 가까운 이동 점(몸 위)에서 R 안이면 거리만큼 줄여 따라감(옷·머리도 같이 움직여 뚫림이 없게).
# python3 tools/may_shoulder.py chars/mayparker/may_game.json chars/mayparker/maybare_game.json chars/mayparker/outfits/*.json   (한 번만 돌릴 것)
import json,sys,numpy as np
from scipy.spatial import cKDTree
D=json.load(open(__file__.replace('may_shoulder.py','characters/makehuman/mayparker/shoulder_A.json')))['pts'];D=np.array(D);P0,DL=D[:,:3],D[:,3:]
T=cKDTree(P0);R=0.35
for f in sys.argv[1:]:
  M=json.load(open(f));tot=0
  for m in M.get('meshes',[]):
    if 'pos' not in m or not m['pos']:continue
    P=np.array(m['pos'],float);dd,ii=T.query(P);w=np.clip(1-dd/R,0,1);w=w*w*(3-2*w);ch=w>0
    if not ch.any():continue
    P[ch]+=DL[ii[ch]]*w[ch,None];m['pos']=[[round(float(x),4) for x in p] for p in P];tot+=int(ch.sum())
  json.dump(M,open(f,'w'),separators=(',',':'));print(f,'움직인 점',tot)
