#!/bin/bash
# ※ 표준 치수는 tools/body_size.py(2026-12-18 몸표준화). 이 도구가 내는 둘레는 재는 높이·방법이 달라 표준과 다를 수 있음 → 사용자에게 말하는 수치는 body_size.py 값, 표는 docs/body_sizes.md
# 새 인물 메이파커 후보 한 명 만들기(2026-12-16): bash maypark/make_may.sh <재료폴더> <출력폴더> <id>
# king/make_king.sh와 같고, 값은 maypark/looks.json, "glasses":1이면 크기 줄이기 전에 jack/glasses.py로 안경을 씌운다
set -e; R=${1:?재료폴더}; O=${2:?출력폴더}; ID=${3:?id}; mkdir -p "$O"; cd "$(dirname "$0")/.."
export LOOKS=maypark/looks.json; M=$R/mpfb/mpfb/data
python3 king/prep_king.py $R/sys $O $ID
python3 -I build.py $M $R/sys $O $O/cfg.json | tail -1
python3 -I rig.py $M $O $O/model.json $O/r.json >/dev/null
python3 -I expr.py $M $O $O/model.json $O/r.json $O/r.json >/dev/null   # 표정(웃는 얼굴 사진용)
GL=$(python3 -c "import json,sys;print(json.load(open(sys.argv[1]))[sys.argv[2]].get('glasses',0))" $LOOKS $ID)
[ "$GL" = 1 ] && GL_W=${GL_W:-0.44} GL_H=${GL_H:-0.34} python3 jack/glasses.py $O/r.json
GE=$(python3 -c "import json,sys;g=json.load(open(sys.argv[1]))[sys.argv[2]].get('glasses_env');print(' '.join(f'{k}={v}' for k,v in g.items()) if g else '')" $LOOKS $ID)
[ -n "$GE" ] && env $GE python3 jack/glasses.py $O/r.json >/dev/null   # 안경 모양 값(동그란 안경 후보 등, 2026-12-17)
CM=$(python3 -c "import json,sys;print(json.load(open(sys.argv[1]))[sys.argv[2]]['cm'])" $LOOKS $ID)
SC=$(python3 -c "import numpy as np,sys;b=np.load(sys.argv[1])[:13380];print(float(sys.argv[2])/10/(b[:,1].max()-b[:,1].min()))" $O/base.npy $CM)
python3 scale.py $O/r.json $O/r.json $SC >/dev/null
PT=$(python3 -c "import json,sys;t=json.load(open(sys.argv[1]))[sys.argv[2]].get('post_targets');print(json.dumps(t) if t else '')" $LOOKS $ID)
[ -n "$PT" ] && MPFB_DATA=$M python3 outfits/kmorph_nn.py $O/r.json $O/r.json "$PT" >/dev/null   # 몸통 치수 맞춤(가슴·밑가슴·허리·엉덩이, 2026-12-17 메이4 사용자 31-20-19-36인치)
BE=$(python3 -c "import json,sys;b=json.load(open(sys.argv[1]))[sys.argv[2]].get('bust');print(' '.join(f'{k}={v}' for k,v in b.items()) if b else '')" $LOOKS $ID)
[ -n "$BE" ] && env $BE python3 -I pixie/dome.py $O/r.json $O/r.json >/dev/null   # 가슴 모양(사용자 선택 D, 2026-12-16)
JW=$(python3 -c "import json,sys;print(json.load(open(sys.argv[1]))[sys.argv[2]].get('jaw',''))" $LOOKS $ID)
[ -n "$JW" ] && JAW=$JW python3 -I maypark/jaw.py $O/r.json $O/r.json   # 사각턱만 깎기
NF=$(python3 -c "import json,sys;print(json.load(open(sys.argv[1]))[sys.argv[2]].get('nipflat',''))" $LOOKS $ID)
[ -n "$NF" ] && NR=$NF python3 -I maypark/nipflat.py $O/r.json $O/r.json   # 옷 입은 모델만 꼭지 끝 펴기(셔츠 겉 비침, 2026-12-17)
python3 -I king/dress_king.py $O/r.json $O/king.json $O $ID
HP=$(python3 -c "import json,sys;print(json.load(open(sys.argv[1]))[sys.argv[2]].get('hoops',0))" $LOOKS $ID)
[ "$HP" = 1 ] && HOOP_LOBE=$(python3 maypark/lobe.py $O/king.json) HOOP_R=${HOOP_R:-0.22} HOOP_DX=${HOOP_DX:-0.1} python3 earrings.py $O/king.json
rm -f $O/r.json
