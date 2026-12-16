#!/bin/bash
# 몸선 확인용 몸(옷·신발 없음, 스크래치에서만 씀, 2026-12-16 메이파커): bash maypark/nude.sh <재료폴더> <출력폴더> <looks id>
# prep→build→rig→expr→scale까지만 하고 skin_base를 skin.jpg로. 결과 <출력>/body.json
set -e; R=${1:?}; O=${2:?}; ID=${3:?}; mkdir -p "$O"; cd "$(dirname "$0")/.."
export LOOKS=maypark/looks.json; M=$R/mpfb/mpfb/data
python3 king/prep_king.py $R/sys $O $ID >/dev/null
python3 -I build.py $M $R/sys $O $O/cfg.json >/dev/null
python3 -I rig.py $M $O $O/model.json $O/r.json >/dev/null
python3 -I expr.py $M $O $O/model.json $O/r.json $O/r.json >/dev/null
CM=$(python3 -c "import json,sys;print(json.load(open(sys.argv[1]))[sys.argv[2]]['cm'])" $LOOKS $ID)
SC=$(python3 -c "import numpy as np,sys;b=np.load(sys.argv[1])[:13380];print(float(sys.argv[2])/10/(b[:,1].max()-b[:,1].min()))" $O/base.npy $CM)
python3 scale.py $O/r.json $O/body.json $SC >/dev/null; rm -f $O/r.json
python3 -c "from PIL import Image;Image.open('$O/skin_base.png').convert('RGB').save('$O/skin.jpg',quality=92)"
