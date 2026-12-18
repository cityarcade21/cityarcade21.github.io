#!/bin/bash
# 세리나 EP.1 "내 불 마법" 쇼츠를 처음부터 만든다(약 5분). 실행: bash tools/shorts/serena_ep1/run.sh <작업폴더> <목소리 모델폴더> [kokoro venv python]
# 결과: <작업폴더>/serena_ep1.mp4 (1080×1920, 24fps, 12.2초, 소리 포함)
set -e;W=$(realpath $1);VM=$2;PY=${3:-python3};R=$(cd $(dirname $0)/../../..;pwd);H=$R/tools/shorts;MH=$R/tools/characters/makehuman
mkdir -p $W/model $W/anim2 $W/frames;export NODE_PATH=$(npm root -g)
[ -f $W/font/nk9.ttf ] || bash $H/fetch_fonts.sh $W/font
[ -f $W/voice/v4.wav ] || $PY $H/serena_ep1/voice.py $VM $W/voice
# 말하는 모델
cp $R/chars/ember/* $W/model/;python3 $H/face_transfer.py $MH/preview_v2/hero_v2.json $W/model/ember_game.json $W/model/ember_talk.json
# 배경(게임 낮 거리)
if [ ! -f $W/bg1.png ];then (cd $R && exec python3 -m http.server 8802 >/dev/null 2>&1) & SRV=$!;sleep 1;node $H/bg.js $W/bg1.png 12 manhattan;kill $SRV;fi   # 시험 서버는 찍고 바로 끈다
# 인물 프레임(초록 배경) → 합치기 → 소리 → 영상
python3 $H/serena_ep1/make_anim.py $W
(cd $MH && MHDIR=$W/model MODEL=ember_talk.json VW=1080 VH=1920 python3 gallery/run.py $W/anim2.json $W/anim2/a)
WORK=$W FONTS=$W/font python3 $H/serena_ep1/compose.py
WORK=$W python3 $H/serena_ep1/audio.py
ffmpeg -y -loglevel error -framerate 24 -i $W/frames/f_%04d.jpg -i $W/audio.wav -c:v libx264 -pix_fmt yuv420p -crf 20 -c:a aac -b:a 160k -shortest -movflags +faststart $W/serena_ep1.mp4
echo done $W/serena_ep1.mp4
