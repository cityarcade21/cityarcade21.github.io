#!/bin/bash
# 영상 한 편 찍기(2026-12-12 촬영8): bash render_ep.sh <화> <스크래치>  → <S>/ep<화>.mp4 (맨몸 영상이라 커밋 금지, 스크래치에만)
# 목소리 <S>/v<화>, 모델 <S>/m/{kei,bess,ser}(rebuild_models.sh). 프레임을 4등분해 group.js 4개 동시(약 2분 반)
E=$1; S=$2; G=$(cd "$(dirname "$0")" && pwd); MH=$(cd $G/.. && pwd); R=$(cd $MH/../../.. && pwd); O=$S/r$E
cd $G && rm -rf $O && mkdir -p $O && python3 ep$E.py $S/m$E.json $S/v$E meta >/dev/null && python3 ep$E.py $O/all.json $S/v$E all >/dev/null || exit 1
python3 -c "
import json;a=json.load(open('$O/all.json'));n=len(a);k=(n+3)//4
for j in range(4): json.dump(a[j*k:(j+1)*k],open('$O/p%d.json'%j,'w'))"
if [ -n "$FXL" ]; then FX="$FXL"; else FX="wrist.js gest_hands.js"; for k in $(seq 2 $E); do [ -f fx_ep$k.js ] && FX="$FX fx_ep$k.js"; done; fi   # FXL: 효과 파일 목록을 직접(1n 같은 새판)
for j in 0 1 2 3; do HELPX="$(cat $FX)" python3 mk_ep1.py $MH $O/p$j.json $O/s$j.json; done
for j in 0 1 2 3; do GNOSELF=1 GD=$MH/gallery MHDIRS=$S/m/kei,$S/m/bess,$S/m/ser MODELS=nude.json,nude.json,nude.json VW=1080 VH=${VH:-1400} node group.js $R $O/q$j $O/s$j.json > $O/log$j.txt 2>&1 & done; wait
mkdir -p $O/fr; i=0; for j in 0 1 2 3; do for f in $(ls $O/q${j}_*.png | sort -t_ -k2 -n); do ln -sf $f $O/fr/f_$i.png; i=$((i+1)); done; done
python3 sub_ep$E.py frames $O/fr/f $S/v$E $S/m$E.json $O/out >/dev/null && ffmpeg -y -loglevel error -framerate 24 -i $O/out/f_%05d.png -i $O/out/audio.wav -c:v libx264 -crf 20 -pix_fmt yuv420p -c:a aac -b:a 160k -shortest $S/ep$E.mp4 && echo "$S/ep$E.mp4 ($i frames)"
