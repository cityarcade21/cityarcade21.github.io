#!/bin/bash
# 공주용 기본 몸(새 얼굴) 만들기 (2026-12-11). ../outfits/make_base.sh와 같은 순서인데 얼굴 값을 바꾼 설정을 쓰고,
# 몸뿐 아니라 눈·눈썹·속눈썹·이·혀도 새 얼굴에 맞춘 것으로 바꾼다(머리카락만 케이 것). 저장소의 preview_v2는 건드리지 않는다(복사본에서 작업)
# [HAIR=<sysx 아래 머리 폴더>] [ONLYF=1] bash make_base_p.sh <재료폴더(mpfb/mpfb/data와 sysx/)> <작업폴더> <출력폴더> <faces/이름.json: 케이 값에 덮어쓸 targets>
set -e; R=$1; T=$2; O=$3; FACE=$4; M=$R/mpfb/mpfb/data; SYS=$R/sysx; mkdir -p "$T/out" "$O"; cd "$(dirname "$0")/.."
P=$T/pv; rm -rf $P; mkdir -p $P; cp preview_v2/*.png preview_v2/*.jpg preview_v2/hero_v2.json $P/; cp preview_v2/*.png preview_v2/*.jpg "$T/out/"
python3 -c "
import json,sys;d=json.load(open('hero_v2.json'));d['parts']=[p for p in d['parts'] if p['name'] in ('eyes','brows','lashes','teeth','tongue')]
import os
if os.environ.get('HAIR'):d['parts'].append({'name':'hair','dir':os.environ['HAIR'],'tex':'hair_src.png','alpha':True,'order':3})   # 다른 머리 모양(HAIR=comm/h3542 등)
d['targets'].update(json.load(open(sys.argv[2]))['targets']);d['targets']={k:v for k,v in d['targets'].items() if v};json.dump(d,open(sys.argv[1],'w'))" "$T/full.json" "$FACE"
python3 build.py "$M" "$SYS" "$T/out" "$T/full.json" | tail -1
python3 rig.py "$M" "$T/out" "$T/out/model.json" "$T/out/r.json" >/dev/null
python3 expr.py "$M" "$T/out" "$T/out/model.json" "$T/out/r.json" "$T/out/e.json" >/dev/null
python3 scale.py "$T/out/e.json" "$T/out/f.json" 0.913
[ -n "$FHOOK" ] && python3 "$FHOOK" "$T/out/f.json"   # 얼굴·몸 점을 여기서 한 번 더 손볼 때(미도리 기본 표정: midori/expr_bake.py, 2026-12-16)
[ -n "$ONLYF" ] && exit 0   # 얼굴 모양·머리만 필요할 때(face_morph.py, hair_swap.py용)
python3 -c "
import json,sys
N=json.load(open(sys.argv[1]));H=json.load(open(sys.argv[2]));nm={m['name']:m for m in N['meshes']};out=[]
for m in H['meshes']:
    if m['name']=='shoes':continue
    if m['name'] in ('body','eyes','brows','lashes','teeth','tongue') and m['name'] in nm:
        n=nm[m['name']];n['tex']='skin_r18.jpg' if m['name']=='body' else m['tex']
        for k in ('alpha','order'):
            if k in m:n[k]=m[k]
        out.append(n)
    else:out.append(m)
H['meshes']=out;json.dump(H,open(sys.argv[3],'w'))" "$T/out/f.json" $P/hero_v2.json $P/tmp_full.json
HAT=none FOREHEAD=0.08 python3 beanie.py $P/tmp_full.json $P/tmp_oa.json >/dev/null
HIP=0.12 python3 hips.py $P/tmp_oa.json $P/tmp_ob.json >/dev/null
BUST=0.9 BUTT=0.9 python3 size.py $P/tmp_ob.json $P/tmp_oc.json >/dev/null
CLOSE=0.2 python3 eyes.py $P/tmp_oc.json $P/tmp_od.json >/dev/null
SHIFT=22 DROP=0.22 python3 hairframe.py $P/tmp_od.json $P/tmp_oe.json >/dev/null
CROWN=0.08 python3 crown.py $P/tmp_oe.json $P/tmp_of.json >/dev/null
EYE=0.9 python3 eyesize.py $P/tmp_of.json $P/tmp_og.json >/dev/null
COVERS=cap TARGET='{"body":'${BODYT:-16000}',"eyes":320,"brows":192,"lashes":368,"shorts":360,"tee":920,"hair":1160}' python3 decimate.py $P/tmp_og.json $P/tmp_oh.json | grep -E "^body"
python3 textures_game.py $P/tmp_oh.json "$T/game/" >/dev/null
python3 brows.py "$T/game" >/dev/null
python3 hairend.py "$T/game/hero_game.json" >/dev/null
python3 -c "
import json,sys;d=json.load(open(sys.argv[1]));d['meshes']=[m for m in d['meshes'] if m['name'] not in('tee','shorts')];json.dump(d,open(sys.argv[2],'w'),separators=(',',':'))" "$T/game/hero_game.json" "$O/base.json"
cp "$T/game/"*.jpg "$T/game/"*.png "$O/"; rm -rf $P
echo "공주 기본 몸: $O/base.json"
