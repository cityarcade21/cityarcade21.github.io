#!/bin/bash
# 단체 셀카 찍기(2026-12-13 단체셀카1): bash selfie.sh <스크래치> <이름> [컷 번호들 0,1,..]  (DIAG=phone 이면 휴대폰 점검 컷)
# 모델은 rebuild_models.sh <스크래치>로 먼저. 결과 <S>/<이름>/s_<k>.png (1080×1440). 18번 컷 화면은 <S>/m/kei/sel_shot2.png(2번 사진)를 씀
S=$1; N=$2; C=$3; G=$(cd "$(dirname "$0")" && pwd); MH=$(cd $G/.. && pwd); R=$(cd $MH/../../.. && pwd)
cd $G && python3 ${SELFIE_PY:-selfie.py} $S/$N.json $C >/dev/null || exit 1
HELPX="$(cat fx_ep2.js wrist.js gest_hands.js fx_ep1n.js selfie.js)" python3 mk_ep1.py $MH $S/$N.json $S/${N}s.json && python3 ${SELFIE_PY:-selfie.py} --async $S/${N}s.json && rm -rf $S/$N && mkdir -p $S/$N
GNOSELF=1 GD=$MH/gallery MHDIRS=$S/m/kei,$S/m/bess,$S/m/ser MODELS=nude.json,nude.json,nude.json VW=${VW:-1080} VH=${VH:-1440} node group.js $R $S/$N/s $S/${N}s.json 2>&1 | grep -E "^E |Error|LOG" | head -8
