#!/bin/bash
# 셀카 릴스 움직이는 판 찍기(2026-12-13 단셀3): bash selfie_motion.sh <스크래치> <A|B|C> [시각들 t1,t2..(시험)] → <S>/mo<릴스>/q*_*.png
# 모델 rebuild_models.sh, 목소리 <S>/v<릴스>(lines.json + tts.py), 18번 사진 <S>/m/kei/sel_shot2.png. 프레임을 4등분해 group.js 4개 동시
S=$1; R=$2; T=${3:-all}; G=$(cd "$(dirname "$0")" && pwd); MH=$(cd $G/.. && pwd); RP=$(cd $MH/../../.. && pwd); O=$S/mo$R
cd $G && rm -rf $O && mkdir -p $O && python3 selfie_motion.py $O/all.json $R $S/v$R $T >/dev/null || exit 1
N=${NP:-4}; python3 -c "
import json;a=json.load(open('$O/all.json'));n=len(a);k=(n+$N-1)//$N
for j in range($N): json.dump(a[j*k:(j+1)*k],open('$O/p%d.json'%j,'w'))"
FX="fx_ep2.js fx_ep3.js wrist.js gest_hands.js wake.js haircol.js fx_ep1n.js selfie.js"
for j in $(seq 0 $((N-1))); do HELPX="$(cat $FX)" python3 mk_ep1.py $MH $O/p$j.json $O/s$j.json && python3 selfie.py --async $O/s$j.json; done
for j in $(seq 0 $((N-1))); do GNOSELF=1 GD=$MH/gallery MHDIRS=$S/m/kei,$S/m/bess,$S/m/ser MODELS=nude.json,nude.json,nude.json VW=${VW:-1080} VH=${VH:-1920} node group.js $RP $O/q$j $O/s$j.json > $O/log$j.txt 2>&1 & done; wait
grep -hE "^E |Error" $O/log*.txt | head -5; mkdir -p $O/fr; i=0; for j in $(seq 0 $((N-1))); do for f in $(ls $O/q${j}_*.png 2>/dev/null | sort -t_ -k2 -n); do ln -sf $f $O/fr/f_$(printf %05d $i).png; i=$((i+1)); done; done; echo "$O/fr $i frames"
