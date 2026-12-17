#!/bin/bash
# 참나무 인물 OAK 만들기 (2026-12-12). 블랙레드와 같은 방식(make_br.sh).
# bash make_oak.sh <재료폴더> <출력폴더>   (재료폴더 = mpfb/mpfb/data + sys/, 받는 주소는 ../README.md)
# 모양 후보: OAK_LOOK=oak/looks/b.json bash make_oak.sh ...   결과: <출력>/oak.json(몸 + crown + bigeye + leaves)
set -e; R=${1:?재료폴더}; O=${2:?출력폴더}; mkdir -p "$O"; cd "$(dirname "$0")/.."
M=$R/mpfb/mpfb/data
export OAK_LOOK=$(realpath "${OAK_LOOK:-oak/looks/final.json}")   # 확정 모양(2026-12-12 사용자 선택: 몸 B + 얼굴 D 작은 눈·잔가지 눈썹)
python3 -I -c "
from PIL import Image;import sys,glob
R,O=sys.argv[1],sys.argv[2]
Image.new('RGB',(64,64),(104,68,40)).save(O+'/oak_eye.png')   # 눈알은 껍질색(검은 눈판 뒤에 숨김)
for src,dst in [('teeth/teeth_base','teeth.jpg'),('tongue/tongue01','tongue.jpg')]:
  f=[x for x in glob.glob(R+'/sys/'+src+'/*') if x.endswith(('png','jpg')) and 'normal' not in x and 'spec' not in x][0]
  im=Image.open(f).convert('RGB');im.thumbnail((256,256));im.save(O+'/'+dst)
Image.new('RGB',(8,8),(138,90,52)).save(O+'/skin.jpg')" $R $O
# 체형 덮어쓰기: OAK_BODY=oak/bodies/m_b.json (근육·몸무게 조절값을 통째로 바꿈 + 그 밖의 조절값 더함)
python3 -c "
import json,sys,os
j=json.load(open('oak/oak.json')); b=os.environ.get('OAK_BODY') or 'oak/bodies/final.json'
if os.path.exists(b):
    j['targets']={k:v for k,v in j['targets'].items() if 'universal' not in k}; j['targets'].update(json.load(open(b)))
json.dump(j,open(sys.argv[1],'w'))" $O/body_cfg.json
python3 -I build.py $M $R/sys $O $O/body_cfg.json | tail -1
python3 -I rig.py $M $O $O/model.json $O/r.json >/dev/null
SC=$(python3 -c "import numpy as np,sys;b=np.load(sys.argv[1])[:13380];print(18.8/(b[:,1].max()-b[:,1].min()))" $O/base.npy)
python3 scale.py $O/r.json $O/r.json $SC   # 머리 늘리기 전 키 188cm
python3 -I oak/shape_oak.py $O/r.json $O/r.json
python3 -I oak/paint_oak.py $O/r.json $O/skin.jpg
python3 -I oak/gear_oak.py $O/r.json $O/oak.json $O
rm -f $O/r.json

# 게임용 가벼운 모델(2026-12-12): 이·혀 빼고 삼각형 약 6,600개 → <출력>/game/oak_game.json + 그림 6장
mkdir -p $O/game && HEADY=8.3 FACEW=100000 LIPS=0 SHARP=0 TARGET='{"body":5600,"eyes":120,"crown":420,"roots":180,"bigeye":260,"leaves":60}' python3 decimate.py $O/oak.json $O/tmp_game.json | tail -1 && LIPS=0 SHARP=0 python3 textures_game.py $O/tmp_game.json $O/game/ | tail -1 && rm -f $O/tmp_game.json
mv $O/game/hero_game.json $O/game/oak_game.json
echo "완료: MHDIR=$O MODEL=oak.json python3 gallery/run.py oak/stand_shots.json <접두어>"
