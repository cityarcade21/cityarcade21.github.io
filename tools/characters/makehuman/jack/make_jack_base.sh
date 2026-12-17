#!/bin/bash
# 옷 갈아입히기용 잭 기본 몸 (2026-12-10, "잭 의상" 세션): make_jack.sh에서 셔츠·바지(suit)만 뺀다. 몸통·팔·다리가 다 있고 구두 shoes04는 그대로
# bash make_jack_base.sh <재료폴더> <출력폴더>   (재료는 ../README.md 1번)
# 결과: <출력>/jack.json(고해상도, 옷 없음). 사진: MHDIR=<출력> MODEL=jack.json python3 ../gallery/run.py stand_shots.json <접두어>
set -e; R=${1:?재료폴더}; O=${2:?출력폴더}; mkdir -p "$O"; cd "$(dirname "$0")/.."
M=$R/mpfb/mpfb/data
python3 jack/tex_jack.py $R/sys $O >/dev/null
python3 -c "import json,sys;d=json.load(open(sys.argv[2]));d['parts']=[p for p in d['parts'] if p['name']!='suit'];json.dump(d,open(sys.argv[1],'w'))" $O/cfg.json ${CFG:-jack/jack.json}
python3 -I build.py $M $R/sys $O $O/cfg.json | tail -1
python3 -I rig.py $M $O $O/model.json $O/j.r.json >/dev/null
python3 -I expr.py $M $O $O/model.json $O/j.r.json $O/jack.json >/dev/null
SC=$(python3 -c "import numpy as np,sys;b=np.load(sys.argv[1])[:13380];print(18.0/(b[:,1].max()-b[:,1].min()))" $O/base.npy)
python3 scale.py $O/jack.json $O/jack.json $SC
rm -f $O/j.r.json; echo "완료: MHDIR=$O MODEL=jack.json"
