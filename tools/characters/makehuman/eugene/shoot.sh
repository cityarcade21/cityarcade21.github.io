#!/bin/bash
# 유진 한 벌 만들고 찍기: bash eugene/shoot.sh <재료> <출력> <옷> <머리>  → <출력>/<옷><머리>/shot_0001(전신)·_0002(얼굴)
set -e;R=$1;O=$2/$3$4;cd "$(dirname "$0")/.."
python3 eugene/make_eugene.py $R $O $3 $4 >/dev/null
MHDIR=$O MODEL=eugene.json VW=600 VH=900 python3 gallery/run.py eugene/shots.json $O/shot >/dev/null 2>&1
echo $3$4
