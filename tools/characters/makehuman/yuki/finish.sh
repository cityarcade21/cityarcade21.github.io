#!/bin/bash
# make_yuki.sh 다음 단계: h0.json(조립 + hairbob)에서 시안 모델까지(2026-12-05 기준 순서와 값)
# 가는 가닥 앞머리: STYLE=wisp BN=30 BFEA=0.004 Y0=7.3 Y_END=6.66 을 앞에 붙인다
# 양옆 가닥을 광대 높이까지 드리우기(19차): SIDE_DROP=0.42 SIDE_L=0 을 더 붙인다(SIDE_FAN 0.14 바깥으로 흐르는 정도, DRAPE_X 0.27 시작 자리). 설명은 bangs_carve.py
# bash finish.sh <h0.json이 있는 폴더> <결과.json>   (그림은 그 폴더에 같이 생긴다: hn_y1689_c.png)
set -e
D=$(realpath $1); O=$(realpath -m $2); Y=$(cd $(dirname $0); pwd); T=$D/_fin.json
python3 $Y/hairfine.py $D/h0.json $T > /dev/null
[ -z "$EAR" ] || TEXSUF=_e python3 $Y/eartuck.py $T $T   # EAR=1: 귀가 보이게
TEXSUF=_c N=${BN:-34} THIN=0.62 W0=1.15 FEA=${BFEA:-0.008} SHEER=0.75 python3 $Y/bangs_carve.py $T $T > /dev/null
ROUND=0.22 python3 $Y/headshort.py $T $T
python3 $Y/bangsin.py $T $T
K=${HEADK:-0.95} python3 $Y/headnarrow.py $T $O; rm -f $T
