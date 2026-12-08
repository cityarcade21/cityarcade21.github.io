#!/bin/bash
# 잭(남자 캐릭터) 만들기 (2026-12-07). 케이와 같은 MakeHuman 스크립트를 쓴다.
# [HAIR=short02|short04|h2445|h2809] bash make_jack.sh <재료폴더> <출력폴더>   (h2445·h2809는 커뮤니티 CC0 머리, sys/comm/에 받아 둔다)
#   재료폴더 안에 mpfb/mpfb/data(MPFB2 zip 풀기)와 sys/(makehuman_system_assets_cc0.zip 풀기)가 있어야 한다. 받는 주소는 ../README.md
# 결과: <출력>/jack.json(고해상도, 뼈대·표정 34개·안경), <출력>/game/jack_game.json(가벼운 모델, 표정 없음)
set -e; R=${1:?재료폴더}; O=${2:?출력폴더}; mkdir -p "$O"; cd "$(dirname "$0")/.."
M=$R/mpfb/mpfb/data
python3 jack/tex_jack.py $R/sys $O >/dev/null
python3 -c "import json,sys;d=json.load(open(sys.argv[1]));h=[p for p in d['parts'] if p['name']=='hair'][0];H=sys.argv[3]
if H: h['dir']={'short02':'hair/short02','short04':'hair/short04','h2445':'comm/h2445','h2809':'comm/h2809'}[H]; h['tex']='hair_'+H+'.png'
json.dump(d,open(sys.argv[2],'w'))" ${CFG:-jack/jack.json} $O/cfg.json "$HAIR"
python3 -I build.py $M $R/sys $O $O/cfg.json | tail -1
python3 -I rig.py $M $O $O/model.json $O/j.r.json >/dev/null
python3 -I expr.py $M $O $O/model.json $O/j.r.json $O/jack.json >/dev/null
[ -n "$GLASSES" ] && python3 jack/glasses.py $O/jack.json   # 안경은 2026-12-07 사용자 요청으로 뺌(GLASSES=1이면 씌움)
SC=$(python3 -c "import numpy as np,sys;b=np.load(sys.argv[1])[:13380];print(18.0/(b[:,1].max()-b[:,1].min()))" $O/base.npy)
python3 scale.py $O/jack.json $O/jack.json $SC   # 맨발 키를 18.0(180cm)으로 맞춤
cp $O/suit.jpg $O/suit_nobelt.jpg && python3 jack/belt_jack.py $O/jack.json $O/suit_nobelt.jpg $O/suit.jpg >/dev/null   # 검은 가죽 벨트 + 은색 버클(2026-12-08 사용자 선택)
rm -f $O/j.r.json
mkdir -p $O/game && HEADY=7.9 TARGET='{"body":5200,"eyes":320,"brows":192,"lashes":368,"suit":1500,"shoes":480,"hair":1100,"glasses":800,"hair":1100}' python3 decimate.py $O/jack.json $O/tmp_game.json && python3 textures_game.py $O/tmp_game.json $O/game/ && rm -f $O/tmp_game.json
[ -f $O/game/hero_game.json ] && mv $O/game/hero_game.json $O/game/jack_game.json
echo "완료: MHDIR=$O MODEL=jack.json"
