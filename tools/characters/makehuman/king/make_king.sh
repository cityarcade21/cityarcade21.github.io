#!/bin/bash
# 위대한 왕 한 명 만들기(2026-12-12, 새 인물 킹 후보): bash make_king.sh <재료폴더> <출력폴더> <왕 id>
# 왕 목록·값은 kings.json. 재료(mpfb/mpfb/data + sys/)는 ../README.md 1번. 결과 <출력>/king.json
set -e; R=${1:?재료폴더}; O=${2:?출력폴더}; ID=${3:?왕id}; mkdir -p "$O"; cd "$(dirname "$0")/.."
M=$R/mpfb/mpfb/data
python3 king/prep_king.py $R/sys $O $ID
python3 -I build.py $M $R/sys $O $O/cfg.json | tail -1
python3 -I rig.py $M $O $O/model.json $O/r.json >/dev/null
CM=$(python3 -c "import json,sys;print(json.load(open(sys.argv[1]))[sys.argv[2]]['cm'])" ${LOOKS:-king/kings.json} $ID)
SC=$(python3 -c "import numpy as np,sys;b=np.load(sys.argv[1])[:13380];print(float(sys.argv[2])/10/(b[:,1].max()-b[:,1].min()))" $O/base.npy $CM)
python3 scale.py $O/r.json $O/r.json $SC >/dev/null
python3 -I king/dress_king.py $O/r.json $O/king.json $O $ID
rm -f $O/r.json
