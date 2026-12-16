#!/bin/bash
# 확정 얼굴은 그대로 두고 머리 모양만 바꿔 씌운다(머리 후보를 많이 볼 때. 한 가지에 약 40초)
# bash make_hair.sh <make_face.sh를 한 번 돌린 작업폴더> <출력폴더> <머리=hair/long01 또는 comm/h482> [설정=settings/face2_b.json]
# 결과: <출력>/face/base.json (얼굴 다듬기 확정값까지 적용). 환경값 SWEEP=얼굴 앞 머리 넘기는 세기(도), HAIRLINE=이마 머리선 칠하기(makeup_k.py)
set -e; B=$(cd "$1" && pwd); W=$(mkdir -p "$2" && cd "$2" && pwd); HAIR=$3; S=$(cd "$(dirname "$0")" && pwd); SET=$S/${4:-settings/face2_b.json}; P=$S/../princess; R=$B/mh; export PYTHONDONTWRITEBYTECODE=1
if [[ $HAIR == comm/* ]] && [ ! -d $R/sysx/$HAIR ]; then n=${HAIR#comm/h}; mkdir -p $R/sysx/$HAIR
  python3 -c "
import json,sys,subprocess,os
a=[x for x in json.load(open(sys.argv[1])).values() if x['nid']==int(sys.argv[3])][0]
for k,u in a['files'].items():
    if k not in('thumb','render'):subprocess.run(['curl','-sSL','-o',os.path.join(sys.argv[2],os.path.basename(u)),u.replace('http://','https://')],check=True)" $R/assets.json $R/sysx/$HAIR $n; fi
D=$R/sysx/$HAIR; TX=$(ls $D | grep -i -E '\.(png|jpg)$' | grep -v -i -E 'normal|spec|displace|objnorm|thumb|bump' | head -1)
HAIR=$HAIR ONLYF=1 FHOOK=$S/expr_bake.py EXPR=${EXPR:-'{"mouth-corner-puller":0.5,"eye-left-slit":0.15,"eye-right-slit":0.15}'} bash $P/make_base_p.sh $R $W/x $W/y0 $SET >/dev/null
python3 -c "
from PIL import Image;import numpy as np
a=np.array(Image.open('$D/$TX').convert('RGBA')).astype(float);l=a[...,:3].mean(2,keepdims=True)
lo,hi=np.percentile(l,5),np.percentile(l,95);n=np.clip((l-lo)/max(hi-lo,1),0,1)
a[...,:3]=8+n*34*np.array([1,0.9,1.0]);Image.fromarray(a.astype('uint8')).save('$W/hair_black.png')"
python3 $P/hair_swap.py $B/y $W/x/out/f.json $W/hair_black.png $W/z >/dev/null
for f in eyes.png brows.png body.jpg; do rm -f $W/z/$f; done; cp $B/y/body.jpg $W/z/; cp $B/eyes_brown.png $W/z/eyes.png; cp $B/brows_dark.png $W/z/brows.png
python3 $S/../pixie/gather.py $W/z/base.json $W/z/base.json 0.2 >/dev/null
DY=0.631 SOFT=0.35 python3 $S/face_narrow_dy.py $W/z $W/n 0.55 0.7 >/dev/null
if [ -n "$SWEEP" ]; then python3 $S/sweep_hair.py $W/n $W/n2 $SWEEP >/dev/null; else cp -rL $W/n $W/n2; fi   # SWEEP=얼굴 앞 머리를 양옆으로 넘기는 세기(도)
HAIRLINE=$HAIRLINE python3 $S/makeup_k.py $W/n2 >/dev/null
FILL=0.06 TEMPLE=0.15 MOUTH=0.24 HEADV=0.10 python3 $S/cheek_slim.py $W/n2 $W/face 5
echo "머리 $HAIR: $W/face/base.json"
