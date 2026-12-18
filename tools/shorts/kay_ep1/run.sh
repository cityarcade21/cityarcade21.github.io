#!/bin/bash
# 케이 개인 쇼츠 한 편 만들기: bash tools/shorts/kay_ep1/run.sh <편 A|B|C|D> <작업폴더> <목소리 모델폴더>
# 작업폴더에 model/(chars/kay 복사 + face_transfer.py로 만든 kay_talk.json), font/, bg_<도시>.png 가 있어야 한다(없으면 만든다)
# 결과: <작업폴더>/<편>/kay_<편>.mp4 (1080×1920, 24fps, 소리 포함). 영상은 저장소에 넣지 않는다
set -e;EP=$1;W=$(realpath $2);VM=$3;R=$(cd $(dirname $0)/../../..;pwd);H=$R/tools/shorts;MH=$R/tools/characters/makehuman;K=$H/kay_ep1/kay.py
mkdir -p $W/model $W/$EP/sg;export NODE_PATH=$(npm root -g)
[ -f $W/font/nk9.ttf ] || bash $H/fetch_fonts.sh $W/font
[ -f $W/model/kay_talk.json ] || { cp $R/chars/kay/* $W/model/ 2>/dev/null||true;python3 $H/face_transfer.py $MH/preview_v2/hero_v2.json $W/model/hero_game.json $W/model/kay_talk.json; }
CITY=$(python3 -c "import sys;sys.path.insert(0,'$H/kay_ep1');import kay;print(kay.EPS['$EP']['city'])")
if [ ! -f $W/bg_$CITY.png ];then (cd $R && exec python3 -m http.server 8802 >/dev/null 2>&1) & SRV=$!;sleep 1;node $H/bg.js $W/bg_$CITY.png 12 $CITY;kill $SRV;fi
python3 $K voice $EP $W/$EP $VM
python3 $K anim $EP $W/$EP
(cd $MH && MHDIR=$W/model MODEL=kay_talk.json VW=1080 VH=1920 python3 gallery/run.py $W/$EP/anim.json $W/$EP/sg/a)
python3 $K compose $EP $W/$EP $W/font
python3 $K audio $EP $W/$EP
ffmpeg -y -loglevel error -framerate 24 -i $W/$EP/frames/f_%04d.jpg -i $W/$EP/audio.wav -c:v libx264 -pix_fmt yuv420p -crf 20 -c:a aac -b:a 160k -shortest -movflags +faststart $W/$EP/kay_$EP.mp4
echo done $W/$EP/kay_$EP.mp4
