#!/bin/bash
# 마녀(고스 마녀, 2026-12-11) 만들기. 케이·잭과 같은 MakeHuman 스크립트를 쓴다.
# bash make_witch.sh <재료폴더> <출력폴더>   (재료폴더 = mpfb/mpfb/data + sys/, 받는 주소는 ../README.md)
# 결과: <출력>/witch.json(고해상도)
export LIFT=${LIFT-} SOFT=${SOFT-2} CTOP=${CTOP:-5.0} CBC=${CBC-none} JIG=${JIG-1} DRAPE=${DRAPE-0.35}   # 확정 가슴: E, 맨몸은 올리기 없음, 옷 입은 모델만 SOFT 2cm(2026-12-11 마녀7 사용자: "옷을 입어서 올라가는 걸로"), 코르셋 윗선, 코트 떨어짐 B(2026-12-11)
export HAIRSRC=${HAIRSRC:-comm/h2667/hair.png} HAIRFIX=${HAIRFIX-1}   # 확정 머리 Q(커뮤니티 CC0 hair1, sys/comm/h2667에 받아 둔다)
set -e; R=${1:?재료폴더}; O=${2:?출력폴더}; mkdir -p "$O"; cd "$(dirname "$0")/.."
M=$R/mpfb/mpfb/data
python3 witch/tex_witch.py $R/sys $O >/dev/null && cp $O/skin_base.jpg $O/skin.jpg
python3 -I build.py $M $R/sys $O ${CFG:-witch/witch.json} | tail -1
python3 -I rig.py $M $O $O/model.json $O/r.json >/dev/null
SC=$(python3 -c "import numpy as np,sys;b=np.load(sys.argv[1])[:13380];print(17.4/(b[:,1].max()-b[:,1].min()))" $O/base.npy)
python3 scale.py $O/r.json $O/r.json $SC   # 맨발 키 174cm
SEAML=${SEAML:-90} SPOTS=${SPOTS-0.32071,0.69321,4} LIGHTEN=${LIGHTEN-0.32535,0.69907,32,6,0.8;0.43625,0.69907,32,6,0.8} python3 witch/skinfix.py $O/r.json $O/skin_base.png $O/skin_base.png >/dev/null && python3 -c "import sys;from PIL import Image;Image.open(sys.argv[1]).save(sys.argv[2],quality=92)" $O/skin_base.png $O/skin_base.jpg   # 피부 이음선 색 맞춤 + 가슴 점·멍 같은 그늘 지움(2026-12-11 딥다크8)
python3 witch/hairmix.py $O/r.json   # 머리 섞기(MIX·TAIL 없으면 그대로)
[ -n "$HAIRFIX" ] && python3 witch/hairfix.py $O/r.json $O   # 고른 머리 다듬기(HAIRFIX=1)
python3 -I witch/paint_witch.py $O/r.json $O/skin_base.png $O/skin.jpg
[ -n "$LIFT" ] && python3 witch/lift.py $O/r.json $LIFT   # 가슴 올리기(cm)
[ -n "$SOFT" ] && python3 witch/softlift.py $O/r.json $O/r.json $SOFT   # 부드럽게 올리기(cm, 2026-12-11 마녀7)
python3 -I witch/gear_witch.py $O/r.json $O/witch.json $O
[ -n "$JIG" ] && MIDX=${MIDX:-0.35} python3 outfits/bust_jiggle_rig.py $O/witch.json $O/witch.json $O/witch.json | tail -1 && python3 witch/jig_gear.py $O/witch.json   # 가슴 출렁임 뼈(2026-12-11 마녀7)
rm -f $O/r.json
# 게임용 가벼운 모델(2026-12-11): 이·혀 빼고 삼각형 약 12,800개, 코트·부츠 속 몸 면 지움. 고양이는 줄이면 귀가 사라져 그대로 둠
mkdir -p $O/game && COVERS=coat,shoes TARGET='{"body":5200,"eyes":320,"shoes":480,"hair":1600,"coat":2200}' python3 decimate.py $O/witch.json $O/tmp_game.json | tail -1
KEEPTEX=w_gear.png LIPS=0 SHARP=0 python3 -I textures_game.py $O/tmp_game.json $O/game/ | tail -1 && rm -f $O/tmp_game.json
mv $O/game/hero_game.json $O/game/witch_game.json
# 사진용 고해상도 모델만(게임용은 위에서 이미 만듦): 가슴 둘레 면 나누기(아랫선 각짐, 2026-12-11 딥다크8 사용자 선택) + 이음선 법선 맞춤(등 가운데 선)
[ -n "${BUSTSD-2}" ] && python3 witch/subdiv_bust.py $O/witch.json ${BUSTSD-2} >/dev/null
python3 witch/weldn.py $O/witch.json >/dev/null
echo "완료: MHDIR=$O MODEL=witch.json (게임용 MHDIR=$O/game MODEL=witch_game.json)"
