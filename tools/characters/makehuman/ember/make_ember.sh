#!/bin/bash
# EMBER(새로 지은 인물: 갈색 단발, 종아리 길이 빨간 트렌치코트(깊은 V) + 허리끈 + 견장, 목걸이, 검은 부츠) 3D 시안 만들기 (2026-12-11)
# bash make_ember.sh <재료폴더> <출력폴더>   재료폴더 = mpfb/data + sysx/(기본 재료, 머리는 sysx/comm/h1677), 받는 주소는 ../README.md 1번
# 결과: <출력>/ember_coat.json. 사진: MHDIR=<출력> MODEL=ember_coat.json python3 ../gallery/run.py ../jack/stand_shots.json <접두어>
set -e; R=${1:?재료폴더}; O=${2:?출력폴더}; mkdir -p "$O"; cd "$(dirname "$0")/.."
M=$R/mpfb/data; SYS=$R/sysx
cp preview_v2/*.png preview_v2/*.jpg "$O/"
python3 -I - "$O" "$SYS" <<'PY'
import sys,numpy as np
from PIL import Image
O,SYS=sys.argv[1],sys.argv[2]
def tone(src,dst,lo,hi):   # 밝기만 남기고 두 색 사이로 다시 칠함(머리·눈썹을 검게)
    a=np.asarray(Image.open(src).convert('RGBA')).astype(float);l=a[...,:3].mean(2)/255
    m=a[...,3]>40;p0,p1=np.percentile(l[m],3),np.percentile(l[m],97);t=np.clip((l-p0)/(p1-p0+1e-6),0,1)[...,None]
    Image.fromarray(np.dstack([np.array(lo)*(1-t)+np.array(hi)*t,a[...,3]]).astype(np.uint8)).save(dst)
import os
BR=os.environ.get('EM_HAIR','brown')=='brown'   # 갈색 머리·눈썹(2026-12-11 사용자 선택). EM_HAIR=black: 예전 검은 머리
tone(os.environ.get('EM_HAIRSRC',O+'/hn_c1677.png'),O+'/em_hair.png',*(((34,17,10),(150,92,56)) if BR else ((8,7,10),(74,66,72))))
tone(O+'/brow010.png',O+'/em_brow.png',*(((30,17,11),(74,46,30)) if BR else ((14,11,12),(40,32,32))))
b=np.asarray(Image.open(O+'/em_brow.png').convert('RGBA')).astype(float);b[...,3]=np.clip(b[...,3]*1.5,0,255);Image.fromarray(b.astype(np.uint8)).save(O+'/em_brow.png')   # 눈썹 진하게
k=np.asarray(Image.open(O+'/skin_r18.jpg').convert('RGB')).astype(float)*np.array((0.95,0.88,0.80));Image.fromarray(np.clip(k,0,255).astype(np.uint8)).save(O+'/skin.jpg',quality=92)   # 피부색(사용자 선택 2026-12-11: 밝기 비교 3번)
e=np.asarray(Image.open(O+'/eye.png').convert('RGBA')).astype(float);r,b=e[...,0],e[...,2]
blue=(b>r*1.12)&(b>60);l=e[...,:3].mean(2)/255;e[...,:3][blue]=np.stack([l*150,l*92,l*52],-1)[blue]   # 파란 홍채 → 짙은 갈색
Image.fromarray(e.astype(np.uint8)).save(O+'/em_eye.png')
s=np.asarray(Image.open(SYS+'/clothes/shoes03/shoes03_diffuse.png').convert('RGB')).astype(float);l=s.mean(2);l=l/max(np.median(l[l>0]),1)
Image.fromarray(np.clip(np.clip(l,.7,1.4)[...,None]*np.array([30,28,30]),0,255).astype(np.uint8)).resize((512,512)).save(O+'/em_boots.jpg')
PY
python3 -I build.py $M $SYS $O ${EM_BODY:-ember/ember.json} | tail -1
python3 -I rig.py $M $O $O/model.json $O/r.json >/dev/null
python3 -I expr.py $M $O $O/model.json $O/r.json $O/e.json >/dev/null
python3 scale.py $O/e.json $O/ember.json 0.913
python3 outfits/tex_shirt.py $O/coat_01.jpg "${EM_COAT:-#b3122e}" >/dev/null
NAME=coat LAPEL=1 LW=${EM_LW:-0.42} PN=${EM_PN:-0.6} LBR=${EM_LBR:-1.25} LCD=${EM_LCD:-0.3} LOFF=${EM_LOFF:-0.1} VK=${EM_VK:-0.3744} SIDE=0 OFF=${EM_OFF:-0.16} WAIST=${EM_WAIST:-0} SL1=1.95 PAD=${EM_PAD:-0.12} HFLARE=${EM_HFL:-0.16} SHFIT=${EM_SHFIT:-1} SHGAP=${EM_SHGAP:-0.04} SHSM=${EM_SHSM:-12} SCAP=${EM_SCAP:-0.3} CSM=${EM_CSM:-3} VJ=${EM_VJ:-0.45} HANGY=-5 SLO=0.07 HEM=-5.6 NECK=6.12 YV=${EM_YV:-3.4} VPW=${EM_VPW:-1} VR=${EM_VR:-0.15} python3 outfits/shirt.py $O/ember.json $O/coat.json | tail -1
VKEEPY0=${EM_VKEEPY0:-2.9} BELTOFF=${EM_BOFF:-0.07} python3 ember/belt_em.py $O/ember.json $O/coat.json $O/ember_coat.json $O
if [ "${EM_NECKLACE:-1}" = 1 ]; then python3 ember/necklace_em.py $O/ember_coat.json $O/ember_coat.json $O; fi   # 목걸이(EM_NECKLACE=0: 뺌)
if [ "${EM_EPAULET:-1}" = 1 ]; then EPW=${EPW:-1.0} EPXI=${EPXI:-1.05} EPTH=${EPTH:-0.13} EPOVER=${EPOVER:-0.2} EPFLAT=${EPFLAT:-1} python3 ember/epaulet_em.py $O/ember_coat.json $O/ember_coat.json $O; fi   # 견장 크기: 사용자 선택 c(2026-12-11 세리나4)   # 견장(EM_EPAULET=0: 뺌)
# 게임용 가벼운 모델(2026-12-11 세리나4, 블랙레드 방식): 이·혀 빼고 삼각형 약 1만 개 → <출력>/game/ember_game.json + 그림
if [ "${EM_GAME:-1}" = 1 ]; then
mkdir -p $O/game && LOCKUV=${EM_LOCKUV-coat:0.98} COVERS=shoes LIPS=0 SHARP=0 TARGET='{"body":5000,"eyes":200,"brows":120,"lashes":200,"hair":1100,"shoes":600,"coat":'"${EM_COATT:-3300}"',"belt":258,"necklace":160,"epaulet":404}' python3 decimate.py $O/ember_coat.json $O/tmp_game.json | tail -1 && LIPS=0 SHARP=0 python3 textures_game.py $O/tmp_game.json $O/game/ | tail -1 && rm -f $O/tmp_game.json
mv $O/game/hero_game.json $O/game/ember_game.json
[ "${EM_LAPTEX:-shade}" = 0 ] || python3 -I ember/lapeltex.py $O/game/coat.jpg $O/game/coat.jpg ${EM_LAPTEX:-shade}   # 깃 띠 칠하기(2026-12-13 세리나8: 깃이 코트와 같은 색이라 안 보임)
fi
