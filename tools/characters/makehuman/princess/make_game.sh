#!/bin/bash
# 공주(엘리자베스, 베스) 게임용 가벼운 모델 만들기 (2026-12-11 공주3). make_all.sh를 먼저 돌린 <작업>에서
# bash make_game.sh <작업> [출력=game]   → <출력>/hero_game.json + 그림 9장 (삼각형 약 1만 5천, 표정·치아·혀 없음)
set -e; W=$(cd "$1" && pwd); O=${2:-game}; cd "$(dirname "$0")"; mkdir -p $O; O=$(cd $O && pwd)
python3 make_princess.py $W/n $W/g0 looks/game.json                                  # 드레스 격자 성기게(C2 72·R2 44), 그림 1024, 어깨 피부 넣기
M=$(cd .. && pwd)
(cd $W/g0 && TARGET='{"body":5600,"hair":1200,"eyes":320,"gown":6000,"tiara":1200,"shoes":500}' COVERS=gown,shoes NORMAL_MESHES=body,gown python3 $M/decimate.py princess.json game_tmp.json | tail -2)
(cd $W/g0 && LIPS=0 BROW=1 python3 $M/textures_game.py game_tmp.json $O | tail -1)                      # 피부 1024, 옷·머리 512, 눈 256. 입술·눈썹은 이미 칠해져 있어 더 손대지 않음
