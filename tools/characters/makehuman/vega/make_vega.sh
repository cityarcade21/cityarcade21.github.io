#!/bin/bash
# 베가(VEGA, 분홍 피부 사이보그 여성 캐릭터) 만들기 (2026-12-11). 블랙레드와 같은 방식(make_br.sh).
# bash make_vega.sh <재료폴더> <출력폴더>   (재료폴더 = mpfb/mpfb/data + sys/, 받는 주소는 ../README.md)
# 결과: <출력>/vega.json(고해상도: 몸 + 머리 줄(crest) + 금속 부품(gear))
set -e; R=${1:?재료폴더}; O=${2:?출력폴더}; mkdir -p "$O"; cd "$(dirname "$0")/.."
M=$R/mpfb/mpfb/data
export VG_LOOK=${VG_LOOK:-$PWD/vega/looks/final.json}   # 확정 모양(2026-12-11 사용자 선택: 보라 피부 + 검정 장갑판)
python3 -I -c "
from PIL import Image;import numpy as np,sys,glob
R,O=sys.argv[1],sys.argv[2]
e=np.asarray(Image.open(R+'/sys/eyes/materials/brown_eye.png').convert('RGBA')).astype(float)
rgb=e[...,:3];l=rgb.mean(2,keepdims=True)/255;sat=(rgb.max(2)-rgb.min(2))[...,None]/255
iris=np.clip(sat*3,0,1)                                   # 색 있는 곳 = 홍채
out=(1-iris)*l*np.array([70,50,95])+iris*np.clip(l*2.2,0,1)*np.array([255,190,60])   # 흰자는 어두운 보라, 홍채는 호박색
out[l[...,0]<.12]=[8,6,12]
Image.fromarray(np.dstack([np.clip(out,0,255),e[...,3]]).astype(np.uint8)).save(O+'/vg_eye.png')
la=np.asarray(Image.open(R+'/sys/eyelashes/eyelashes02/eyelashes02.png').convert('RGBA')).copy();la[...,:3]=[30,14,40];Image.fromarray(la).save(O+'/vg_lash.png')
s=np.asarray(Image.open(R+'/sys/clothes/shoes03/shoes03_diffuse.png').convert('RGB')).astype(float);l=s.mean(2);l=l/np.median(l)
Image.fromarray(np.clip(np.clip(l,.75,1.25)[...,None]*np.array([36,38,50]),0,255).astype(np.uint8)).resize((512,512)).save(O+'/vg_shoes.jpg')
for src,dst in [('teeth/teeth_base','teeth.jpg'),('tongue/tongue01','tongue.jpg')]:
  f=[x for x in glob.glob(R+'/sys/'+src+'/*') if x.endswith(('png','jpg')) and 'normal' not in x and 'spec' not in x][0]
  im=Image.open(f).convert('RGB');im.thumbnail((256,256));im.save(O+'/'+dst)
Image.new('RGB',(8,8),(210,123,208)).save(O+'/skin.jpg')
" $R $O
# 체형 덮어쓰기: VG_BODY=bodies/b03.json (조절값 이름 → 값)
python3 -c "
import json,sys,os
j=json.load(open('vega/vega.json'))
b=os.environ.get('VG_BODY') or 'vega/bodies/final.json'   # 확정 체형(2026-12-11 사용자: 4x3의 3번 + 가슴 안 처지게)
if b: j['targets'].update(json.load(open(b)))
json.dump(j,open(sys.argv[1],'w'))" $O/body_cfg.json
python3 -I build.py $M $R/sys $O $O/body_cfg.json | tail -1
python3 -I rig.py $M $O $O/model.json $O/r.json >/dev/null
SC=$(python3 -c "import numpy as np,sys;b=np.load(sys.argv[1])[:13380];print(17.2/(b[:,1].max()-b[:,1].min()))" $O/base.npy)
python3 scale.py $O/r.json $O/r.json $SC   # 맨발 키 172cm
# 가슴 부피만 줄이기(2026-12-11): VG_BUSTZ=0.7 이면 가슴이 앞으로 솟은 양만 0.7배(밑면 넓이 그대로). 가슴 밑면 안쪽을 둘레로 채운 벽을 기준으로 함
VG_BUSTZ=${VG_BUSTZ-0.65}   # 확정 65%(2026-12-11 사용자 선택 B). 끄려면 VG_BUSTZ=""
if [ -n "$VG_BUSTZ" ]; then python3 -I vega/bust_volume.py $O/r.json $O/r.json $VG_BUSTZ; fi
[ -n "$STAGE1" ] && exit 0
python3 -I vega/paint_vega.py $O/r.json $R/sys $O/skin.jpg
python3 -I vega/gear_vega.py $O/r.json $O/vega.json $O
rm -f $O/r.json
# 게임용 가벼운 모델(2026-12-11): 이·혀 빼고, 판·부츠 속 몸 면 지움
mkdir -p $O/game && HEADY=6.9 FACEW=2000 LIPS=0 SHARP=0 COVERS=shoes,armor TARGET='{"body":5600,"eyes":320,"lashes":160,"shoes":480,"armor":1700,"gear":1400}' python3 decimate.py $O/vega.json $O/tmp_game.json | tail -2 && LIPS=0 SHARP=0 python3 textures_game.py $O/tmp_game.json $O/game/ | tail -1 && rm -f $O/tmp_game.json
mv $O/game/hero_game.json $O/game/navis_game.json   # 게임 안 이름은 NAVIS(네이비스, 2026-12-11 사용자). 도구 폴더 이름만 vega로 남음
echo "완료: MHDIR=$O MODEL=vega.json"
