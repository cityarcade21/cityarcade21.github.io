#!/bin/bash
# 릴스·사진용 고해상도 케이 만들기 (2026-12-04): 게임용과 같은 모습에서 줄이기(decimate.py)만 뺀다.
# 게임용(game/)은 손가락 면이 적어 주먹을 쥐면 뾰족한 조각이 생긴다. 영상에는 이 모델을 쓴다.
# bash make_reel_hi.sh 출력폴더   (makehuman 폴더에서 실행, 10초쯤)
set -e; O=${1:?출력폴더}; mkdir -p "$O"; cd "$(dirname "$0")"
HAT=none FOREHEAD=0.08 python3 beanie.py preview_v2/hero_v2.json preview_v2/tmp_ra.json
HIP=0.12 python3 hips.py preview_v2/tmp_ra.json preview_v2/tmp_rb.json
BUST=0.9 BUTT=0.9 python3 size.py preview_v2/tmp_rb.json preview_v2/tmp_rb2.json
CLOSE=0.2 python3 eyes.py preview_v2/tmp_rb2.json preview_v2/tmp_rb3.json
SHIFT=22 DROP=0.22 python3 hairframe.py preview_v2/tmp_rb3.json preview_v2/tmp_rb4.json
CROWN=0.08 python3 crown.py preview_v2/tmp_rb4.json preview_v2/tmp_rb5.json
EYE=0.9 python3 eyesize.py preview_v2/tmp_rb5.json preview_v2/tmp_rb6.json
python3 textures_game.py preview_v2/tmp_rb6.json "$O"/
HOOP_DX=0.0 python3 earrings.py "$O"/hero_game.json
MOLE_X=-0.07 python3 mole.py "$O"
python3 brows.py "$O"
python3 reweight.py "$O"/hero_game.json   # 손 마디 피부 웨이트 매끄럽게(주먹 홈 줄이기)
python3 palmfill.py "$O"/hero_game.json   # 주먹 쥘 때 손바닥 채우기
python3 corrective.py "$O"/hero_game.json   # 주먹 쥘 때 마디·엄지 사이 보정
python3 armtwist.py "$O"/hero_game.json   # 아래팔 비틀림 뼈(손목 피부 꼬임 줄이기)
[ -n "$NOBAKE" ] || python3 bakefist.py "$O"/hero_game.json fist_bake.json   # (NOBAKE=1이면 굳히기 전 모델: 실험·fist_bake.json 다시 만들기용) 주먹 전용 손으로 굳히고 손가락 틈 좁히기
python3 hairend.py "$O"/hero_game.json   # 옆머리 끝 둥글게(앞 가장자리 곧은 선·뾰족한 끝)
python3 clothfit.py "$O"/hero_game.json   # 옷 다시 맞추기: 끝단 평평하게, 면 나누기, 살에서 띄우기(scipy 필요). 한 번만
python3 glute.py "$O"/hero_game.json 0.1 && python3 thigh.py "$O"/hero_game.json 0.05 && python3 calf.py "$O"/hero_game.json 0.07   # 엉덩이 1cm·허벅지 5mm·종아리 7mm(2026-12-06 사용자 승인, 케이 11)
python3 handtone.py "$O"   # 손목 피부색 경계 없애기(2026-12-06 사용자 승인, 케이 11)
rm -f preview_v2/tmp_ra.json preview_v2/tmp_rb.json preview_v2/tmp_rb2.json preview_v2/tmp_rb3.json preview_v2/tmp_rb4.json preview_v2/tmp_rb5.json preview_v2/tmp_rb6.json
echo "완료: MHDIR=$O MODEL=hero_game.json"
