#!/bin/bash
# 유키 만들기(2026-12-05). 작업폴더 W 아래에 원재료를 받고 조립한다. 케이 파일은 건드리지 않는다.
# bash make_yuki.sh <작업폴더>   → <작업폴더>/out/h0.json(지금 시안의 앞머리 전 단계, draft/yuki_d3.json과 같음)
set -e
W=$(realpath -m $1); Y=$(cd $(dirname $0); pwd); R=$(dirname $Y)
mkdir -p $W/dl $W/out; cd $W/dl
[ -f mpfb.zip ] || curl -sSL -o mpfb.zip https://files.makehumancommunity.org/plugins/mpfb2-latest.zip
[ -f sys.zip ] || curl -sSL -o sys.zip https://files.makehumancommunity.org/asset_packs/makehuman_system_assets/makehuman_system_assets_cc0.zip
[ -d mp ] || (mkdir mp && cd mp && unzip -q ../mpfb.zip)
[ -d sy ] || (mkdir sy && cd sy && unzip -q ../sys.zip)
[ -f assets.json ] || curl -sSL -o assets.json https://www.makehumancommunity.org/sites/default/files/assets.json
python3 -I -c "
import json,os,urllib.request;d=json.load(open('assets.json'))
for a in (d.values() if isinstance(d,dict) else d):
  n=str(a.get('nid'))
  if n=='1689':
    os.makedirs('sy/comm/h'+n,exist_ok=True)
    for k,u in a['files'].items():
      if k!='render': urllib.request.urlretrieve(u.replace('http://','https://'),'sy/comm/h'+n+'/'+u.split('/')[-1])"
ln -sfn $R $W/scripts; ln -sfn $W/dl/sy $W/sys
cp $R/preview_v2/*.jpg $R/preview_v2/*.png $W/out/; cp $W/out/skin_r18.jpg $W/out/skin.jpg   # 케이 피부(화장 포함) 그대로
[ -z "$SKIN" ] || python3 $Y/skin_y.py $W/out/skin.jpg   # SKIN=1: 피부를 밝고 매끈하게(skin_y.py)
cp $W/sys/eyes/materials/brown_eye.png $W/out/eye_brown.png
mkdir -p $W/bt && cp $W/out/brow010.png $W/bt/brows.png && BROW_A=${BROW_A:-0.7} BROW_TINT=0.1 python3 $R/brows.py $W/bt && cp $W/bt/brows.png $W/out/brow_y.png
HAIR_COL=${HAIR_COL:-brown} python3 $Y/hairtex_y.py $W/sys/comm/h1689/BlondHair.png $W/out y1689
AMIX=0.2 EYE_ADD=0.15 ONLY=D CURVY=1 HAIR=1689 python3 $Y/make_cfg.py $R/hero_v2.json $W
export MPFB=$W/dl/mp/mpfb/data
# 머리는 hairslim(HT)으로 좁히지 않는다: 살 쪽으로 당기면 귀에서 불룩하고 턱 아래에서 꺾인다. 윤곽은 아래 hairbob.py가 잡는다(2026-12-05)
cd $W && HT="" SC=0.874 bash $Y/pipe.sh $W $W/yuki_D_1689.json h0 y1689 hm_y1689.png
cd $R && HIP=0.08 python3 hips.py $W/out/h0.json $W/out/h0.json && BUST=1.1 BUTT=1.12 python3 size.py $W/out/h0.json $W/out/h0.json
python3 $Y/hairbob.py $W/out/h0.json $W/out/h0.json
echo "done: $W/out/h0.json  (앞머리: python3 $Y/bangs_carve.py $W/out/h0.json $W/out/p.json)"
