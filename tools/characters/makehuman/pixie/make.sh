#!/bin/bash
# 요정 한 벌 만들기(README 'v8 확정' 4~8번): bash pixie/make.sh <재료 R> <텍스처가 든 폴더 O0> <새 출력 O> <cfg>
# makehuman 폴더에서 실행. O0에는 1~3번(tex·hairtint·dresstex·browthin·skinwhite)을 마친 그림들이 있어야 한다.
# 원피스 조절은 환경변수 FLARE·GAP·SM·HEMD(dress.py 참고), 눈화장 세기는 LID(기본 0.12), 옆·뒷머리 길이는 HLEN(기본 2.4)
set -e; R=$1; O0=$2; O=$3; CFG=$4; D=$R/mpfb/mpfb/data; mkdir -p $O
cp $O0/skin.jpg $O0/brow.png $O0/hair.png $O0/dress.jpg $O0/eye.png $O0/lash.png $O/
python3 -I build.py $D $R/sys $O $CFG | tail -1
LID=${LID:-0.12} python3 -I makeup.py $D $O $O/model.json skin_mk.jpg 0.9 | tail -1
python3 -I pixie/hairlen.py $O/model.json $O/model.json ${HLEN:-2.4} | tail -1
python3 -I pixie/dress.py $D $O $O/model.json $O/model2.json | tail -1
python3 -I rig.py $D $O $O/model2.json $O/r.json | tail -1
python3 -I expr.py $D $O $O/model2.json $O/r.json $O/m.json | tail -c 60
CHEEK=0 S=0.4 python3 -I youth.py $O/m.json $O/m.json | tail -1
cp $O/skin_mk.jpg $O/_mk0.jpg; python3 -I pixie/scalp.py $O/model2.json $O/_mk0.jpg $O/hair.png $O/skin_mk.jpg | tail -1
