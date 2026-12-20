#!/bin/bash
# 유진 확정본 한 번에 만들기(2026-12-18 유진3 "확정 및 전체 반영"): bash eugene/make_final.sh <재료> <출력> [옷 키, 기본 G]
# 순서: make_eugene(R16 웨이브 보브) → brow_shape(지금과 A 중간) → face_tweak(코·인중 A+) → neck(목 +1.2cm·굵기 .9·케이 어깨선 .6)
# 아이라인은 그대로. 사진 표정 = faces_pure E + mouth-compression .4·mouth-corner-puller .3(입 다묾)
set -e;R=$1;O=$2;OK=${3:-G};cd "$(dirname "$0")/..";J=$O/eugene.json
python3 eugene/make_eugene.py $R $O $OK R16 >/dev/null
python3 -I eugene/brow_shape.py $J $J .012 0 .5 >/dev/null
python3 -I eugene/face_tweak.py $R/mpfb/mpfb/data $J $J 'nose/nose-scale-vert-decr:.3,mouth/mouth-trans-up:.45' >/dev/null
python3 -I eugene/neck.py $J $J 1.2 .9 .6 >/dev/null
echo 유진 확정본 $OK $O
