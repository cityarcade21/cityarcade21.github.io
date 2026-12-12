#!/bin/bash
# 9명 소개 쇼츠(34초) 만들기: bash tools/shorts/cast9/run.sh <작업폴더> <목소리 모델폴더> [kokoro가 깔린 python]
# 결과: <작업폴더>/cast9.mp4 (1080×1920, 24fps, 소리 포함). 영상은 저장소에 넣지 않는다
set -e;W=$(realpath $1);VM=$2;PY=${3:-python3};R=$(cd $(dirname $0)/../../..;pwd);H=$R/tools/shorts;MH=$R/tools/characters/makehuman;C=$H/cast9/cast.py
mkdir -p $W/model $W/sg;export NODE_PATH=$(npm root -g)
[ -f $W/font/nk9.ttf ] || bash $H/fetch_fonts.sh $W/font
[ -f $W/model/blackred_talk.json ] || { cp $R/chars/blackred/* $W/model/;python3 $H/face_transfer.py $MH/preview_v2/hero_v2.json $W/model/blackred_game.json $W/model/blackred_talk.json; }
CITIES=$(python3 -c "import sys;sys.path.insert(0,'$H/cast9');import cast;print(' '.join(sorted(set(s['city'] for s in cast.SEG))))")
NEED=0;for c in $CITIES;do [ -f $W/bg_$c.png ] || NEED=1;done
if [ $NEED = 1 ];then (cd $R && exec python3 -m http.server 8802 >/dev/null 2>&1) & SRV=$!;sleep 1;for c in $CITIES;do [ -f $W/bg_$c.png ] || node $H/bg.js $W/bg_$c.png 12 $c;done;kill $SRV;fi   # 시험 서버는 찍고 바로 끈다
$PY $C voice $W $VM
python3 $C anim $W
cd $MH
MHDIR=$W/model MODEL=blackred_talk.json VW=1080 VH=1920 python3 gallery/run.py $W/full.json $W/sg/f
MHDIR=$W/model MODEL=blackred_talk.json VW=480 VH=480 python3 gallery/run.py $W/cam.json $W/sg/c
for x in $(python3 $C mdir $W);do IFS=: read i d f <<<"$x";MHDIR=$d MODEL=$f VW=1080 VH=1920 python3 gallery/run.py $W/por_$i.json $W/sg/p$i;done
cd $R
python3 $C compose $W $W/font
python3 $C audio $W
ffmpeg -y -loglevel error -framerate 24 -i $W/frames/f_%04d.jpg -i $W/audio.wav -c:v libx264 -pix_fmt yuv420p -crf 20 -c:a aac -b:a 160k -shortest -movflags +faststart $W/cast9.mp4
echo done $W/cast9.mp4
