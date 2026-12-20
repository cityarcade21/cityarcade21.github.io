#!/bin/bash
# 몸선 확인용 몸(옷·신발 없음, 스크래치에서만 씀, 2026-12-16 메이파커): bash mayparker/nude.sh <재료폴더> <출력폴더> <looks id>
# 신발 자리 발이 지워지지 않게 신발 없는 looks를 쓴다: 이 스크립트가 shoes를 빼서 임시 looks로 만든다(2026-12-17). prep→build→rig→expr→scale까지만 하고 skin_base를 skin.jpg로. 결과 <출력>/body.json
set -e; R=${1:?}; O=${2:?}; ID=${3:?}; mkdir -p "$O"; cd "$(dirname "$0")/.."
M=$R/mpfb/mpfb/data
python3 -c "import json,sys;L=json.load(open('mayparker/looks.json'));L[sys.argv[2]]['shoes']=None;json.dump(L,open(sys.argv[1],'w'))" $O/looks_nude.json $ID
export LOOKS=$O/looks_nude.json
python3 king/prep_king.py $R/sys $O $ID >/dev/null
python3 -I build.py $M $R/sys $O $O/cfg.json >/dev/null
python3 -I rig.py $M $O $O/model.json $O/r.json >/dev/null
python3 -I expr.py $M $O $O/model.json $O/r.json $O/r.json >/dev/null
CM=$(python3 -c "import json,sys;print(json.load(open(sys.argv[1]))[sys.argv[2]]['cm'])" $LOOKS $ID)
SC=$(python3 -c "import numpy as np,sys;b=np.load(sys.argv[1])[:13380];print(float(sys.argv[2])/10/(b[:,1].max()-b[:,1].min()))" $O/base.npy $CM)
python3 scale.py $O/r.json $O/body.json $SC >/dev/null; rm -f $O/r.json
BE=$(python3 -c "import json,sys;b=json.load(open(sys.argv[1]))[sys.argv[2]].get('bust');print(' '.join(f'{k}={v}' for k,v in b.items()) if b else '')" $LOOKS $ID)
[ -n "$BE" ] && env $BE python3 -I pixie/dome.py $O/body.json $O/body.json >/dev/null   # 확정 가슴(dome)도 맨몸에 (2026-12-17)
JW=$(python3 -c "import json,sys;print(json.load(open(sys.argv[1]))[sys.argv[2]].get('jaw',''))" $LOOKS $ID)
[ -n "$JW" ] && JAW=$JW python3 -I mayparker/jaw.py $O/body.json $O/body.json >/dev/null   # 확정 턱선도
python3 -c "from PIL import Image;Image.open('$O/skin_base.png').convert('RGB').save('$O/skin.jpg',quality=92)"
