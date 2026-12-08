#!/bin/bash
# 옷 갈아입히기용 K 기본 몸 만들기 (2026-12-04): 몸통·발이 있는 몸 + 머리·눈·귀걸이. 옷·신발 없음(맨발)
# 기존 hero_v2는 티셔츠·반바지·신발 속 몸이 처음부터 지워져 있어서, MakeHuman 원재료로 몸만 다시 만들어 갈아 끼운다.
# bash make_base.sh <mpfb/data> <기본재료(sys)> <작업폴더> <출력폴더>   (makehuman 폴더의 상위에서 아무 곳이나)
# 재료 받는 곳은 ../README.md 1번. scipy 필요
set -e; M=$1; SYS=$2; T=$3; O=$4; mkdir -p "$T/out" "$O"; cd "$(dirname "$0")/.."
python3 -c "
import json,sys;d=json.load(open('hero_v2.json'));d['parts']=[p for p in d['parts'] if p['name'] in ('eyes','brows','lashes','teeth','tongue')];json.dump(d,open(sys.argv[1],'w'))" "$T/full.json"
cp preview_v2/*.png preview_v2/*.jpg "$T/out/"
python3 build.py "$M" "$SYS" "$T/out" "$T/full.json" | tail -1
python3 rig.py "$M" "$T/out" "$T/out/model.json" "$T/out/r.json" >/dev/null
python3 expr.py "$M" "$T/out" "$T/out/model.json" "$T/out/r.json" "$T/out/e.json" >/dev/null
python3 scale.py "$T/out/e.json" "$T/out/f.json" 0.913
P=preview_v2
python3 -c "
import json,sys
N=json.load(open(sys.argv[1]));H=json.load(open(sys.argv[2]))
nb=[m for m in N['meshes'] if m['name']=='body'][0];nb['tex']='skin_r18.jpg'
H['meshes']=[nb if m['name']=='body' else m for m in H['meshes'] if m['name']!='shoes'];json.dump(H,open(sys.argv[3],'w'))" "$T/out/f.json" $P/hero_v2.json $P/tmp_full.json
HAT=none FOREHEAD=0.08 python3 beanie.py $P/tmp_full.json $P/tmp_oa.json >/dev/null
HIP=0.12 python3 hips.py $P/tmp_oa.json $P/tmp_ob.json >/dev/null
BUST=0.9 BUTT=0.9 python3 size.py $P/tmp_ob.json $P/tmp_oc.json >/dev/null
CLOSE=0.2 python3 eyes.py $P/tmp_oc.json $P/tmp_od.json >/dev/null
SHIFT=22 DROP=0.22 python3 hairframe.py $P/tmp_od.json $P/tmp_oe.json >/dev/null
CROWN=0.08 python3 crown.py $P/tmp_oe.json $P/tmp_of.json >/dev/null
EYE=0.9 python3 eyesize.py $P/tmp_of.json $P/tmp_og.json >/dev/null
if [ -n "$HI" ]; then cp $P/tmp_og.json $P/tmp_oh.json; else COVERS=cap TARGET='{"body":8800,"eyes":320,"brows":192,"lashes":368,"shorts":360,"tee":920,"hair":1160}' python3 decimate.py $P/tmp_og.json $P/tmp_oh.json | grep -E "^body"; fi
python3 textures_game.py $P/tmp_oh.json "$T/game/" >/dev/null
HOOP_DX=0.0 python3 earrings.py "$T/game/hero_game.json" >/dev/null
MOLE_X=-0.07 python3 mole.py "$T/game" >/dev/null
python3 brows.py "$T/game" >/dev/null
if [ -n "$HI" ]; then for s in reweight palmfill corrective armtwist; do python3 $s.py "$T/game/hero_game.json" >/dev/null; done; fi
python3 hairend.py "$T/game/hero_game.json" >/dev/null
python3 clothfit.py "$T/game/hero_game.json" >/dev/null   # 지금 옷(티·반바지)도 새 몸에 맞춰 둔다(⑩번 옷)
if [ -n "$HI" ]; then python3 glute.py "$T/game/hero_game.json" 0.1 >/dev/null && python3 thigh.py "$T/game/hero_game.json" 0.05 >/dev/null && python3 calf.py "$T/game/hero_game.json" 0.07 >/dev/null && python3 handtone.py "$T/game" >/dev/null; fi
rm -f $P/tmp_*.json
python3 -c "
import json,sys;d=json.load(open(sys.argv[1]));d['meshes']=[m for m in d['meshes'] if m['name'] not in('tee','shorts')];json.dump(d,open(sys.argv[2],'w'),separators=(',',':'))" "$T/game/hero_game.json" "$O/base.json"
cp "$T/game/"*.jpg "$T/game/"*.png "$O/"
python3 outfits/slippers.py "$O/base.json"   # 호텔 슬리퍼(모든 옷 공통)
python3 outfits/tex_slippers.py "$O/slippers.jpg"
echo "기본 몸: $O/base.json (지금 옷 포함 원본: $T/game/hero_game.json)"
