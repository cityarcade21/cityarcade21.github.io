#!/bin/bash
# 고화질 미도리(MakeHuman 원본 점 수)에도 게임 모델과 같은 다듬기를 넣는다(2026-12-17 미도리7, 사용자 "고화질에도 반영돼야").
# bash finish_hi.sh <가슴 반영 폴더(bust_mix.py model 결과, 예 <작업>/b65)> <출력폴더>
# 순서 = 게임 모델과 같음: 목 +0.3 → 눈썹 안쪽 +0.08 → 아랫입술 60% → 턱 0.13 → 아이라인 B(chars/midori/lashes.png, 같은 UV)
set -e; I=$(cd "$1" && pwd); O=$2; R=$(cd "$(dirname "$0")/../../../.." && pwd)
rm -rf "$O"; cp -r "$I" "$O"; rm -f "$O/full.json"; B=$O/base.json
python3 $R/tools/midori_neck.py 0.3 $B $B
python3 $R/tools/midori_face_soft.py 0 0 0.08 $B $B
python3 $R/tools/midori_lip_thin.py 0.6 $B $B
python3 $R/tools/midori_chin.py 0.13 $B $B
python3 $R/tools/midori_face_soft.py 0 0 -0.06 $B $B   # 눈썹 안쪽 내림 C(2026-12-17 미도리7 사용자 선택, 풀 죽은 표정에 화난 기운)
cp $R/chars/midori/lashes.png $O/lashes.png
python3 -c "
from PIL import Image
for a,b in [('body.jpg','k_body.jpg'),('eyes.png','eyes.png'),('brows.png','brows.png')]:
  s=Image.open('$O/'+b).size;Image.open('$R/chars/midori/'+a).resize(s,Image.LANCZOS).save('$O/'+b)"   # 피부·눈·눈썹 그림도 게임 것(textures_game 결과, 화장이 덜 진함)
python3 -c "
import json
M=json.load(open('$B'))
for m in M['meshes']:
  if m['name']=='brows':
    for q in m['pos']:
      t=min(1,max(0,(.36-abs(q[0]))/.24));q[1]+=.02*t*t*(3-2*t)
json.dump(M,open('$B','w'),separators=(',',':'))"   # 게임 BROW 규칙(dance/index.html BROW.lift .02, 사용자 선택)과 같은 눈썹 안쪽 올림
echo "고화질 미도리: $B"
