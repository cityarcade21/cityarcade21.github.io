# 존윅풍 새 인물 확정 모습 만들고 찍기: S=<재료·출력 폴더> bash make_wick.sh <이름> [CUT] [SWEEP]  (기본: 앞머리 자르기 없이 쓰려면 CUT=0,0,0)
set -e; S=${S:?재료폴더}; cd /home/user/cityarcade21.github.io/tools/characters/makehuman
LOOKS=king/wick.json bash king/make_king.sh $S $S/o_$1 W_G >/dev/null 2>&1
CUT=${2:-9.95,1.15,1.0} SWEEP=${3:-0.75,10.95,9.9,1.0} python3 king/hair_mirror.py $S/o_$1/king.json $S/o_$1/king.json 1 >/dev/null
MHDIR=$S/o_$1 MODEL=king.json python3 gallery/run.py king/shots4.json $S/r_$1 >/dev/null 2>&1
cd $S && python3 - $1 <<'P'
import sys
from PIL import Image
n=sys.argv[1];ims=[]
for i in range(1,5):
  x=Image.open(f'r_{n}_{i:04d}.png').convert('RGB');W,H=x.size;ims.append(x.crop((int(W*.28),int(H*.28),int(W*.72),int(H*.98))))
f=Image.open(f'r_{n}_0005.png').convert('RGB');f=f.resize((int(f.width*ims[0].height/f.height),ims[0].height))
c=Image.new('RGB',(sum(i.width for i in ims)+f.width,ims[0].height));x=0
for im in ims+[f]: c.paste(im,(x,0));x+=im.width
c.save(f'r_{n}.jpg',quality=88)
P
