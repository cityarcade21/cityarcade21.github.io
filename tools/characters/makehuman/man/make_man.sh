#!/bin/bash
# 덩치 큰 남자(케이 영상에서 맞는 상대, 2026-12-05 사용자: 유키 대신 덩치 큰 남자 캐릭터). MakeHuman 재료(CC0)로 케이와 같은 뼈대.
# bash man/make_man.sh <작업폴더> <이름> <근육·체중 설정: A|B|C> [옷=male_casualsuit04]   → <작업폴더>/out/<이름>.json (+그림). 재료(약 330MB)는 <작업폴더>/dl에 받는다
set -e
W=$(realpath -m $1); N=$2; V=${3:-A}; SUIT=${4:-male_casualsuit04}; Y=$(cd $(dirname $0); pwd); R=$(dirname $Y)
mkdir -p $W/dl $W/out; cd $W/dl
[ -f mpfb.zip ] || curl -sSL -o mpfb.zip https://files.makehumancommunity.org/plugins/mpfb2-latest.zip
[ -f sys.zip ] || curl -sSL -o sys.zip https://files.makehumancommunity.org/asset_packs/makehuman_system_assets/makehuman_system_assets_cc0.zip
[ -d mp ] || (mkdir mp && cd mp && unzip -q ../mpfb.zip)
[ -d sy ] || (mkdir sy && cd sy && unzip -q ../sys.zip)
ln -sfn $R $W/scripts; ln -sfn $W/dl/sy $W/sys; S=$W/sys; O=$W/out
python3 -c "
from PIL import Image; import sys
for a,b in zip(sys.argv[1::2],sys.argv[2::2]):
    im=Image.open(a); (im.convert('RGB') if b.endswith('.jpg') else im).save(b)" \
  $S/skins/${SKIN:-young_caucasian_male/young_lightskinned_male_diffuse.png} $O/skin.jpg $S/eyes/materials/brown_eye.png $O/eye_m.png $S/eyebrows/eyebrow001/eyebrow001.png $O/brow_m.png \
  $S/clothes/$SUIT/${SUIT}_diffuse.png $O/suit_m.png $S/clothes/shoes03/shoes03_diffuse.png $O/shoes_m.png $S/hair/short02/short02_diffuse.png $O/hair_m.png
cp $R/preview_v2/teeth.jpg $R/preview_v2/tongue.jpg $O/
python3 $Y/man_cfg.py $V $SUIT > $W/man_$N.json
export MPFB=$W/dl/mp/mpfb/data
cd $W && HT="" SC=${SC:-1.08} bash $R/yuki_pipe.sh $W $W/man_$N.json $N - -
echo "done: $O/$N.json"
python3 -c "
import json,sys;M=json.load(open(sys.argv[1]))
for m in M['meshes']:
    if m['name']=='hair': m['tex']='hair_m.png'; m.pop('nrm',None)   # 머리 그림은 원본 그대로(케이용 머리 가공은 쓰지 않음)
json.dump(M,open(sys.argv[1],'w'),separators=(',',':'))" $O/$N.json
[ -z "$RETEX" ] || CAMO=${CAMO:-1} python3 $Y/retex.py $S/clothes/$SUIT/${SUIT}_diffuse.png $O/suit_m.png   # RETEX=1: 검정 티 + 올리브 카고(CAMO=1이면 얼룩무늬)
[ -z "$RETEX" ] || python3 $Y/finish.py $O/$N.json $O/suit_m.png
