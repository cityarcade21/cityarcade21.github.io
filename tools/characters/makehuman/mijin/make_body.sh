#!/bin/bash
# 미진 체형 하나 만들기: MPFB_DATA=<mpfb/data> bash make_body.sh <이름> <다리 배수> '<조절값 json>' <얼굴·머리 얹은 유진 키 모델.json> <출력 폴더>
# → <출력>/body<이름>.json(드레스 입은 모델), nude<이름>.json(치수 재기용, 커밋 금지)
set -e; n=$1 k=$2 t=$3 HF=$4 O=$5; cd "$(dirname "$0")/.."; R=$PWD/../../..; mkdir -p $O
python3 outfits/kmorph.py $R/chars/eugene/eugene_game.json $O/n$n.json "$t" >/dev/null; python3 outfits/kmorph.py $HF $O/f$n.json "$t" >/dev/null
TOPC=4.15 TOPS=4.15 TOPA=4.15 TOPSD=4.15 TOPB=4.15 HEM=-0.58 python3 outfits/cocktail.py $O/n$n.json $O/d$n.json >/dev/null
THK=.3 TUBE=.5,.3,.27 python3 -I $R/tools/eugene_game.py $O/n$n.json $O/d$n.json $O/g$n.json >/dev/null
python3 - $O/f$n.json $O/g$n.json $O/m$n.json <<'P'
import sys,json
a,g=[json.load(open(x)) for x in sys.argv[1:3]];G={m['name']:m for m in g['meshes']}
for m in a['meshes']:
    if m['name']=='body':
        for k in('idx','skinIndex','skinWeight'):m[k]=G['body'][k]
a['meshes']=[G['cocktail'] if m['name']=='cocktail' else m for m in a['meshes']];json.dump(a,open(sys.argv[3],'w'))
P
python3 mijin/legs.py $O/m$n.json $O/body$n.json $k 160 >/dev/null; python3 mijin/legs.py $O/n$n.json $O/nude$n.json $k 160 >/dev/null
echo "== $n"; python3 $R/tools/body_size.py --file $O/nude$n.json | cut -c1-150; python3 $R/tools/bone_check.py $O/body$n.json | tail -1; python3 $R/tools/body_density_check.py $O/body$n.json | tail -1
