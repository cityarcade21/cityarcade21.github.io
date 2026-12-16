#!/bin/bash
# 미도리 얼굴 확정본(얼굴 B 둥글게 + D 아주 많이 갸름하게) 다시 만들기. 약 2분 + 재료 내려받기(약 370MB)
# bash make_face.sh <작업폴더> [머리=hair/long01 또는 comm/h492] [설정=settings/face_b_round.json]
# 환경값: SWEEP=앞머리 넘기는 세기(도, 492 머리 확정값 45. 없으면 안 넘김), EXPR=기본 표정(expr_bake.py), 화장 값은 makeup_k.py 머리말
# 결과: <작업>/final/base.json (+그림). 사진: cd ../gallery; VW=600 VH=800 MHDIR=<작업>/final MODEL=base.json python3 run.py ../princess/face_shot.json <접두어>
set -e; W=$(mkdir -p "$1" && cd "$1" && pwd); HAIR=${2:-hair/long01}; S=$(cd "$(dirname "$0")" && pwd); SET=$S/${3:-settings/face_b_round.json}; P=$S/../princess; R=$W/mh; export PYTHONDONTWRITEBYTECODE=1
mkdir -p $R
[ -d $R/mpfb/mpfb/data ] || { curl -sSL -o $R/mpfb.zip https://files.makehumancommunity.org/plugins/mpfb2-latest.zip; unzip -q -o $R/mpfb.zip -d $R/mpfb; rm $R/mpfb.zip; }
[ -d $R/sysx/hair ] || { curl -sSL -o $R/sys.zip https://files.makehumancommunity.org/asset_packs/makehuman_system_assets/makehuman_system_assets_cc0.zip; unzip -q -o $R/sys.zip -d $R/sysx; rm $R/sys.zip; }
if [[ $HAIR == comm/* ]] && [ ! -d $R/sysx/$HAIR ]; then n=${HAIR#comm/h}; mkdir -p $R/sysx/$HAIR; [ -f $R/assets.json ] || curl -sSL -o $R/assets.json https://www.makehumancommunity.org/sites/default/files/assets.json
  python3 -c "
import json,sys,subprocess,os
a=[x for x in json.load(open(sys.argv[1])).values() if x['nid']==int(sys.argv[3])][0]
for k,u in a['files'].items():
    if k not in('thumb','render'):subprocess.run(['curl','-sSL','-o',os.path.join(sys.argv[2],os.path.basename(u)),u.replace('http://','https://')],check=True)" $R/assets.json $R/sysx/$HAIR $n; fi
D=$R/sysx/$HAIR; TX=$(ls $D | grep -i -E '\.(png|jpg)$' | grep -v -i -E 'normal|spec|displace|objnorm|thumb' | head -1)
rm -rf $W/x $W/y; HAIR=$HAIR FHOOK=$S/expr_bake.py bash $P/make_base_p.sh $R $W/x $W/y $SET >/dev/null
python3 -c "
from PIL import Image;import numpy as np
a=np.array(Image.open('$D/$TX').convert('RGBA')).astype(float);l=a[...,:3].mean(2,keepdims=True)
lo,hi=np.percentile(l,5),np.percentile(l,95);n=np.clip((l-lo)/max(hi-lo,1),0,1)
a[...,:3]=8+n*34*np.array([1,0.9,1.0]);Image.fromarray(a.astype('uint8')).save('$W/hair_black.png')
e=np.array(Image.open('$W/y/eyes.png').convert('RGBA')).astype(float);r,g,b=e[...,0],e[...,1],e[...,2];iris=(g>r+15)&(g>b-10)
L=e[...,:3].mean(2);e[...,:3]=np.where(iris[...,None],np.stack([L*0.42+18,L*0.30+10,L*0.24+6],2),e[...,:3]);Image.fromarray(e.clip(0,255).astype('uint8')).save('$W/eyes_brown.png')
b=np.array(Image.open('$W/y/brows.png').convert('RGBA')).astype(float);b[...,:3]=b[...,:3]*0.2+8;b[...,3]=np.clip(b[...,3]*1.6,0,255);Image.fromarray(b.astype('uint8')).save('$W/brows_dark.png')"
rm -rf $W/z; python3 $P/hair_swap.py $W/y $W/x/out/f.json $W/hair_black.png $W/z >/dev/null
for f in eyes.png brows.png body.jpg; do rm -f $W/z/$f; done; cp $W/y/body.jpg $W/z/; cp $W/eyes_brown.png $W/z/eyes.png; cp $W/brows_dark.png $W/z/brows.png
python3 $S/../pixie/gather.py $W/z/base.json $W/z/base.json 0.2 >/dev/null     # 가슴 모으기(임시. 가슴 모양은 아직 안 정함)
rm -rf $W/final $W/n; DY=0.631 SOFT=0.35 python3 $S/face_narrow_dy.py $W/z $W/n 0.55 0.7 >/dev/null   # 얼굴 D(아주 많이 갸름하게)
if [ -n "$SWEEP" ]; then python3 $S/sweep_hair.py $W/n $W/final $SWEEP >/dev/null; else cp -rL $W/n $W/final; fi   # 앞머리 가운데 가르마로 넘기기
HAIRLINE=${HAIRLINE:-${SWEEP:+0.58}} python3 $S/makeup_k.py $W/final ${MK:-1} >/dev/null                              # 색조 화장 + 두피 칠(머리를 넘긴 뒤에 칠해야 이마에 두피 색이 안 남음)
echo "미도리 얼굴: $W/final/base.json"
