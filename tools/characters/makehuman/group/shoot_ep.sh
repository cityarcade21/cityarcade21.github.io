#!/bin/bash
# 시안 판 빨리 찍기(2026-12-12 촬영7): bash shoot_ep.sh <화 번호> <스크래치> <이름> <시각들 1.0,2.6,..>  → <S>/<이름>.jpg (5장씩 한 줄)
# 목소리 폴더 <S>/v<화>, 효과는 fx_ep2.js ~ fx_ep<화>.js 를 모두 붙임. CAMX·POSTX 환경 변수 그대로 통함
E=$1; S=$2; N=$3; T=$4; G=$(cd "$(dirname "$0")" && pwd); MH=$(cd $G/.. && pwd); R=$(cd $MH/../../.. && pwd)
cd $G && python3 ep$E.py $S/m$E.json $S/v$E meta >/dev/null && python3 ep$E.py $S/$N.json $S/v$E $T >/dev/null || exit 1
FX="wrist.js gest_hands.js"; for k in $(seq 2 $E); do [ -f fx_ep$k.js ] && FX="$FX fx_ep$k.js"; done
HELPX="$(cat $FX)" python3 mk_ep1.py $MH $S/$N.json $S/${N}s.json && rm -rf $S/$N && mkdir -p $S/$N
GNOSELF=1 GD=$MH/gallery MHDIRS=$S/m/kei,$S/m/bess,$S/m/ser MODELS=nude.json,nude.json,nude.json VW=1080 VH=1400 node group.js $R $S/$N/s $S/${N}s.json 2>&1 | grep -E "^E |Error" | head -3
a=""; i=0; for t in ${T//,/ }; do a="$a $S/$N/s_$i.png:$t"; i=$((i+1)); done; python3 sub_ep$E.py board $S/m$E.json $S/$N.jpg $a
