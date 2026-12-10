#!/bin/bash
# 블랙레드(가면 쓴 용병 캐릭터) 만들기 (2026-12-10). 잭과 같은 MakeHuman 스크립트를 쓴다.
# bash make_br.sh <재료폴더> <출력폴더>   (재료폴더 = mpfb/mpfb/data + sys/, 받는 주소는 ../README.md)
# 결과: <출력>/blackred.json(고해상도: 몸 + 후드(cap) + 등의 칼(swords)), <출력>/game/blackred_game.json(가벼운 모델)
set -e; R=${1:?재료폴더}; O=${2:?출력폴더}; mkdir -p "$O"; cd "$(dirname "$0")/.."
M=$R/mpfb/mpfb/data
export BR_LOOK=${BR_LOOK:-$PWD/blackred/looks/final.json}   # 확정 모양(2026-12-10 사용자 선택: 5번 + 배 빨강 3 앞판 전체)
cp $R/sys/teeth/teeth_base/*.png $O/teeth.jpg 2>/dev/null || true
python3 -I -c "
from PIL import Image;import numpy as np,sys,glob
R,O=sys.argv[1],sys.argv[2]
Image.new('RGB',(64,64),(244,244,238)).save(O+'/br_eye.png')                 # 눈알은 흰 렌즈처럼
s=np.asarray(Image.open(R+'/sys/clothes/shoes03/shoes03_diffuse.png').convert('RGB')).astype(float);l=s.mean(2);l=l/np.median(l)
Image.fromarray(np.clip(np.clip(l,.5,2)[...,None]*np.array([28,27,28]),0,255).astype(np.uint8)).resize((512,512)).save(O+'/br_shoes.jpg')
for src,dst in [('teeth/teeth_base','teeth.jpg'),('tongue/tongue01','tongue.jpg')]:
  f=[x for x in glob.glob(R+'/sys/'+src+'/*') if x.endswith(('png','jpg')) and 'normal' not in x and 'spec' not in x][0]
  im=Image.open(f).convert('RGB');im.thumbnail((256,256));im.save(O+'/'+dst)
Image.new('RGB',(8,8),(30,30,36)).save(O+'/skin.jpg')
" $R $O
python3 -I build.py $M $R/sys $O blackred/blackred.json | tail -1
python3 -I rig.py $M $O $O/model.json $O/r.json >/dev/null
SC=$(python3 -c "import numpy as np,sys;b=np.load(sys.argv[1])[:13380];print(18.3/(b[:,1].max()-b[:,1].min()))" $O/base.npy)
python3 scale.py $O/r.json $O/r.json $SC   # 맨발 키 183cm
python3 -I blackred/paint_br.py $O/r.json $R/sys $O/skin.jpg
python3 -I blackred/gear_br.py $O/r.json $O/blackred.json $O
rm -f $O/r.json
# 게임용 가벼운 모델(2026-12-10): 이·혀 빼고 삼각형 약 7,600개, 후드·부츠 속 몸 면 지움
mkdir -p $O/game && HEADY=7.9 LIPS=0 SHARP=0 TARGET='{"body":5200,"eyes":200,"shoes":480,"cap":900,"swords":96,"lens":168}' python3 decimate.py $O/blackred.json $O/tmp_game.json | tail -1 && LIPS=0 SHARP=0 python3 textures_game.py $O/tmp_game.json $O/game/ | tail -1 && rm -f $O/tmp_game.json
mv $O/game/hero_game.json $O/game/blackred_game.json
echo "완료: MHDIR=$O MODEL=blackred.json"
