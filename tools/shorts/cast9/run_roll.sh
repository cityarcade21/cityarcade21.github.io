#!/bin/bash
# 9명 소개(다 같이 무대, 말하는 사람 줌인): bash tools/shorts/cast9/run_roll.sh <작업폴더> <목소리 모델폴더> <kokoro가 깔린 python>
# 결과: <작업폴더>/cast9_roll.mp4 (1080×1920, 24fps, 소리 포함). 영상은 저장소에 넣지 않는다
set -e;W=$(realpath $1);VM=$2;PY=${3:-python3};R=$(cd $(dirname $0)/../../..;pwd);H=$R/tools/shorts;C=$H/cast9/roll.py
mkdir -p $W;export NODE_PATH=$(npm root -g)
[ -f $W/font/nk9.ttf ] || bash $H/fetch_fonts.sh $W/font
$PY $C voice $W $VM
(cd $R && exec python3 -m http.server 8802 --bind 127.0.0.1 >/dev/null 2>&1) & SRV=$!;sleep 1
node $H/cast9/roll.js $W;kill $SRV   # 시험 서버는 찍고 바로 끈다
$PY $C compose $W $W/font
$PY $C audio $W
ffmpeg -y -loglevel error -framerate 24 -i $W/frames/f_%05d.jpg -i $W/audio.wav -c:v libx264 -pix_fmt yuv420p -crf 20 -c:a aac -b:a 160k -shortest -movflags +faststart $W/cast9_roll.mp4
echo done $W/cast9_roll.mp4
