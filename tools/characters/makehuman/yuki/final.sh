#!/bin/bash
# 확정 유키(2026-12-05, draft/p34a.json = 턱진 선 손질 + 새 가슴)를 조립 직후 모델(h0.json)에서 다시 만드는 순서 전체
# bash final.sh <h0.json이 있는 폴더(make_yuki.sh의 out)> <결과.json> [머리 그림 이름(기본 hn_y1689_m.png)]
# 먼저: set -a; . final.env; set +a; bash make_yuki.sh <폴더>.  그림(머리 그림 등)은 결과.json 옆 폴더에 있어야 한다(draft/)
# 앞머리 값은 환경 변수로 바꿀 수 있다(BN WT0 WT1 SIDE_D ...). 턱진 선 없애기(bangseam.py)는 기본으로 켜짐(SEAM=0이면 끔, 머리 그림은 <이름>_s.png). 표정 "나"는 모델이 아니라 찍을 때 넣는다(HANDOFF_YUKI.md 25차)
set -e
D=$(realpath $1); O=$(realpath -m $2); HN=${3:-hn_y1689_m.png}; Y=$(cd $(dirname $0); pwd); R=$(dirname $Y); T=$D/_final.json
NAT=${NAT-1} Y0VAR=${Y0VAR:-0.05} STYLE=wisp BN=${BN:-14} BFEA=0.004 Y0=${Y0:-7.2} Y_END=${Y_END:-6.64} WT0=${WT0:-0.004} WT1=${WT1:-0.009} ROOT=0.25 LVAR=0.04 \
  SIDE_D=${SIDE_D:-3} FAN=0.15 SIDE_L=0 SIDE_DROP=0.42 bash $Y/finish.sh $D $T
cp $D/hn_y1689_c.png $(dirname $O)/$HN
python3 - $T $HN <<'P'
import json,sys
M=json.load(open(sys.argv[1]));d={m['name']:m for m in M['meshes']}
d['body']['tex']='skin_y3.jpg';d['eyes']['tex']='eye_dark2.png';d['brows']['tex']='brow_y2.png';d['hair']['tex']=sys.argv[2]
json.dump(M,open(sys.argv[1],'w'),separators=(',',':'))
P
python3 $Y/mouthclose.py $T $T
[ -z "$PRE" ] || cp $T $PRE   # PRE=<파일>: 가슴 손질 전 단계를 따로 남김(가슴 시안을 빨리 만들 때)
cd $R
# 가슴(2026-12-05 43·44차, 사용자 선택 ② 중간 + 끝부분 정리): 티셔츠 면을 4배로 나누고(teefine) 매끈한 한 덩이 모양을 새로 올린다(bustdome). 예전 size·bustpos·bustshape(37차)는 면이 구겨져 버림
python3 yuki/teefine.py $T $T
UPK=1.5 DNK=0.95 POW=1.5 YC=3.62 H=${BH:-0.6} RX=0.72 XC=0.68 RXO=0.58 BRIDGE=0.8 DRAPE=${DRAPE:-0.35} python3 yuki/bustdome.py $T $T
python3 yuki/teehem.py $T $T   # 티셔츠 밑단 정리(2026-12-05 사용자 선택): 삐죽 나온 옆구리 밑단, 몸에서 뜬 틈
K=1.02 KY=1.02 python3 yuki/headnarrow.py $T $O; rm -f $T
# 앞머리 조각과 옆머리 사이 턱진 선 없애기(2026-12-05 사용자 선택, 기본 켬. SEAM=0이면 끔). 머리 그림은 <이름>_s.png로 따로 생긴다(설명은 bangseam.py)
# 게임용(NOSUB=1)은 면이 성겨 정수리에 살이 가늘게 비치므로 투명 띠 조건을 넓힌다(SEAM_UM 0.2)
[ -z "$NOSUB" ] || export SEAM_UM=${SEAM_UM:-0.2}
[ "$SEAM" = 0 ] || python3 yuki/bangseam.py $O $O
