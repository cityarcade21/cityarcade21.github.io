#!/bin/bash
# 확정 유키(2026-12-05, draft/p34a.json = 턱진 선 손질 + 새 가슴)를 조립 직후 모델(h0.json)에서 다시 만드는 순서 전체
# bash final.sh <h0.json이 있는 폴더(make_yuki.sh의 out)> <결과.json> [머리 그림 이름(기본 hn_y1689_m.png)]
# 먼저: set -a; . final.env; set +a; bash make_yuki.sh <폴더>.  그림(머리 그림 등)은 결과.json 옆 폴더에 있어야 한다(draft/)
# 앞머리 값은 환경 변수로 바꿀 수 있다(BN WT0 WT1 SIDE_D ...). 2026-12-06 얼굴 8번부터 기본은 이마가 비치는 가는 앞머리(BN 28, WT0 0.003, WT1 0.006. 예전은 14·0.004·0.009). 턱진 선 없애기(bangseam.py)는 기본으로 켜짐(SEAM=0이면 끔, 머리 그림은 <이름>_s.png). 표정 "나"는 모델이 아니라 찍을 때 넣는다(HANDOFF_YUKI.md 25차)
set -e
D=$(realpath $1); O=$(realpath -m $2); HN=${3:-hn_y1689_m.png}; Y=$(cd $(dirname $0); pwd); R=$(dirname $Y); T=$D/_final.json
NAT=${NAT-1} Y0VAR=${Y0VAR:-0.05} STYLE=wisp BN=${BN:-28} BFEA=0.004 Y0=${Y0:-7.2} Y_END=${Y_END:-6.64} WT0=${WT0:-0.003} WT1=${WT1:-0.006} ROOT=0.25 LVAR=0.04 \
  SIDE_D=${SIDE_D:-3} FAN=0.15 SIDE_L=0 SIDE_DROP=0.42 bash $Y/finish.sh $D $T
cp $D/hn_y1689_c.png $(dirname $O)/$HN
python3 $Y/browthick.py $D/brow010.png $(dirname $O)/brow_y4.png   # 도톰한 갈색 일자 눈썹 그림(2026-12-06 얼굴 8번)
python3 - $T $HN <<'P'
import json,sys
M=json.load(open(sys.argv[1]));d={m['name']:m for m in M['meshes']}
d['body']['tex']='skin_y3.jpg';d['eyes']['tex']='eye_dark2.png';d['brows']['tex']='brow_y4.png';d['hair']['tex']=sys.argv[2]
json.dump(M,open(sys.argv[1],'w'),separators=(',',':'))
P
python3 $Y/mouthclose.py $T $T
[ -z "$PRE" ] || cp $T $PRE   # PRE=<파일>: 가슴 손질 전 단계를 따로 남김(가슴 시안을 빨리 만들 때)
cd $R
# 가슴(2026-12-05 43·44차, 사용자 선택 ② 중간 + 끝부분 정리): 티셔츠 면을 4배로 나누고(teefine) 매끈한 한 덩이 모양을 새로 올린다(bustdome). 예전 size·bustpos·bustshape(37차)는 면이 구겨져 버림
python3 yuki/teefine.py $T $T
# 2026-12-05 48차 1번(천을 당겨 씌우는 방식) + 50차 1번(가슴 솟는 방향을 앞쪽으로 기울여 옆으로 덜 나오게, FWD 0.4) 사용자 선택. 예전 bustdome.py는 테두리 그늘 줄이 생겨 버림
UPK=1.5 DNK=0.95 POW=1.5 YC=3.62 RX=0.72 XC=0.68 RXO=0.58 BRIDGE=0.8 TENT=0.14 TENTD=0.3 FWD=${FWD:-0.4} python3 yuki/bustcloth.py $T $T
python3 yuki/teehem.py $T $T   # 티셔츠 밑단 정리(2026-12-05 사용자 선택): 삐죽 나온 옆구리 밑단, 몸에서 뜬 틈
K=1.02 KY=1.02 python3 yuki/headnarrow.py $T $O; rm -f $T
python3 yuki/teenorm.py $O $O   # 티셔츠 이음매 너머로 이어진 빛 방향(48차). 점을 옮기는 단계 뒤에
# 앞머리 조각과 옆머리 사이 턱진 선 없애기(2026-12-05 사용자 선택, 기본 켬. SEAM=0이면 끔). 머리 그림은 <이름>_s.png로 따로 생긴다(설명은 bangseam.py)
# 게임용(NOSUB=1)은 면이 성겨 정수리에 살이 가늘게 비치므로 투명 띠 조건을 넓힌다(SEAM_UM 0.2)
[ -z "$NOSUB" ] || export SEAM_UM=${SEAM_UM:-0.2}
[ "$SEAM" = 0 ] || python3 yuki/bangseam.py $O $O
[ "$HAIRLIGHT" = 0 ] || python3 yuki/hairlight.py $O   # 머리색을 조금 밝은 갈색으로(2026-12-06 얼굴 8번). 머리 그림 파일을 그 자리에서 밝힘
# 반바지 대신 짧은 회색 미니스커트(66차, 2026-12-06 사용자 선택). SKIRT=0이면 반바지 그대로
[ "$SKIRT" = 0 ] || python3 yuki/skirtswap.py $O $O
[ "$SKIRT" = 0 ] || python3 yuki/skirthem2.py $O $O   # 치마 아랫단 톱니 없애기(70차 아랫단, 2026-12-06 사용자 선택)
# 치마 엉덩이를 줄인 뒤(2026-12-06, skirt64.json에 이미 들어 있음) 치마 밖에 남는 몸 면을 지운다(안 지우면 살이 치마를 뚫음)
[ "$SKIRT" = 0 ] || NOMOVE=1 python3 yuki/skirtflat.py $O $O
# 치마가 걷기·앉기에서 다리 따라 둘로 갈라지지 않게 허벅지 묶음값을 좌우로 부드럽게 섞는다(2026-12-06 사용자 선택 3번: BL 0.95, PV 0. BL 1.3 이상·PV>0은 허벅지가 치마를 뚫음)
[ "$SKIRT" = 0 ] || BL=0.95 PV=0 python3 yuki/skirtweight.py $O $O
# 치마 한 통(2026-12-06 사용자 선택 2번: 앉으면 뒤가 조금 늘어짐). 도움 뼈 skirt_f·skirt_b와 어두운 안감. 이 뒤 사진은 EXTRA에 ../yuki/skirtbones.js를 넣어 찍을 것
[ "$SKIRT" = 0 ] || [ "$SKIRTBONES" = 0 ] || CAND=2 python3 yuki/skirtbones.py $O $O   # 게임용은 SKIRTBONES=0으로 만들고 decimate 뒤에 따로 돌림
# 이마 가운데 가는 세로 줄 없애기(77차, 2026-12-06 사용자 선택): 머리 그림의 면 밖 칸을 이웃 칸 값으로 채움(<이름>_p.png). 게임용은 textures_game 뒤 hair.png에 같은 처리
[ "$HAIRPAD" = 0 ] || PAD=40 python3 yuki/hairpad.py $O $O
