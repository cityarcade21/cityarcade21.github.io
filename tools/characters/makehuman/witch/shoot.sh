#!/bin/bash
# 마녀 사진 4장(앞·비스듬히·뒤·얼굴)을 한 장으로: bash shoot.sh <모델 폴더> <모델.json> <저장.jpg> [가로 세로]  (COLS=2면 2줄)
set -e; cd "$(dirname "$0")/.."; T=$(mktemp -d)
VW=${4:-480} VH=${5:-720} MHDIR=$1 MODEL=$2 python3 gallery/run.py witch/shots.json $T/s >/dev/null 2>&1
python3 -c "
from PIL import Image;import glob,sys
f=sorted(glob.glob(sys.argv[1]+'/s_*.*'))[1:5];im=[Image.open(x) for x in f];w,h=im[0].size
C=int(sys.argv[3]);o=Image.new('RGB',(w*C,h*(-(-len(im)//C))))
for i,x in enumerate(im):o.paste(x,(i%C*w,i//C*h))
o.save(sys.argv[2],quality=90)" $T "$3" ${COLS:-4}; rm -rf $T
