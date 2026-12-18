#!/bin/bash
# 블랙레이 개인 쇼츠 1편 "작가한테 한마디" 만들기: bash tools/shorts/blackred_ep1/run.sh <작업폴더> <목소리 모델폴더> [kokoro가 깔린 python]
# 결과: <작업폴더>/B/blackred_B.mp4 (1080×1920, 24fps, 소리 포함). 영상은 저장소에 넣지 않는다
set -e;EP=B;W=$(realpath $1);VM=$2;PY=${3:-python3};R=$(cd $(dirname $0)/../../..;pwd);H=$R/tools/shorts;MH=$R/tools/characters/makehuman;K=$H/blackred_ep1/blackred.py
mkdir -p $W/model $W/$EP/sg;export NODE_PATH=$(npm root -g)
[ -f $W/font/nk9.ttf ] || bash $H/fetch_fonts.sh $W/font
[ -f $W/model/blackred_talk.json ] || { cp $R/chars/blackred/* $W/model/;python3 $H/face_transfer.py $MH/preview_v2/hero_v2.json $W/model/blackred_game.json $W/model/blackred_talk.json; }
CITY=$(python3 -c "import sys;sys.path.insert(0,'$H/blackred_ep1');import blackred;print(blackred.EPS['$EP']['city'])")
if [ ! -f $W/bg_$CITY.png ];then (cd $R && exec python3 -m http.server 8802 >/dev/null 2>&1) & SRV=$!;sleep 1;node $H/bg.js $W/bg_$CITY.png 12 $CITY;kill $SRV;fi   # 시험 서버는 찍고 바로 끈다
$PY $K voice $EP $W/$EP $VM
python3 $K anim $EP $W/$EP
(cd $MH && MHDIR=$W/model MODEL=blackred_talk.json VW=1080 VH=1920 python3 gallery/run.py $W/$EP/anim.json $W/$EP/sg/a)
[ -s $W/$EP/mid_anim.json ] && [ "$(cat $W/$EP/mid_anim.json)" != "[]" ] && (mkdir -p $W/$EP/sm && cd $MH && MHDIR=$R/chars/midori MODEL=kal_game.json EXTRA=yoga.js,$H/blackred_ep1/walk.js VW=1080 VH=1920 python3 gallery/run.py $W/$EP/mid_anim.json $W/$EP/sm/m)   # 7장면 미도리(승무원복) 걷기
python3 $K compose $EP $W/$EP $W/font
python3 $K audio $EP $W/$EP
ffmpeg -y -loglevel error -framerate 24 -i $W/$EP/frames/f_%04d.jpg -i $W/$EP/audio.wav -c:v libx264 -pix_fmt yuv420p -crf 20 -c:a aac -b:a 160k -shortest -movflags +faststart $W/$EP/blackred_$EP.mp4
echo done $W/$EP/blackred_$EP.mp4
