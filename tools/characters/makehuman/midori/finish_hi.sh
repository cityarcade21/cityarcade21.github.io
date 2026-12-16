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
cp $R/chars/midori/lashes.png $O/lashes.png
echo "고화질 미도리: $B"
