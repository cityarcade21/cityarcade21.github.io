#!/bin/bash
# 공주: 지금까지 정해진 모습을 처음부터 한 번에 만들기 (2026-12-11). 재료를 내려받고(약 330MB) 약 1분
# bash make_all.sh <작업폴더> [looks/이름.json=looks/v1_nobun.json]   → <작업>/out/princess.json + 그림
# 전신사진 3장: VW=1440 VH=2160 MHDIR=<작업>/out MODEL=princess.json python3 ../gallery/run.py princess_shots.json <접두어>   (scipy·PIL·node playwright 필요)
set -e; W=$(mkdir -p "$1" && cd "$1" && pwd); LOOK=${2:-looks/v1_nobun.json}; cd "$(dirname "$0")"; R=$W/mh; mkdir -p $R
[ -d $R/mpfb/mpfb/data ] || { curl -sSL -o $R/mpfb.zip https://files.makehumancommunity.org/plugins/mpfb2-latest.zip; unzip -q -o $R/mpfb.zip -d $R/mpfb; }
[ -d $R/sysx/hair ] || { curl -sSL -o $R/sys.zip https://files.makehumancommunity.org/asset_packs/makehuman_system_assets/makehuman_system_assets_cc0.zip; unzip -q -o $R/sys.zip -d $R/sysx; }
H=$R/sysx/comm/h2477; U=https://files.makehumancommunity.org/sites/default/files   # 머리: Brown hair with bun (CC0, 자료 번호 2477)
if [ ! -f $H/Hair_bun_brown.png ]; then mkdir -p $H; curl -sSL -o $R/assets.json https://www.makehumancommunity.org/sites/default/files/assets.json
  python3 -c "
import json,sys,subprocess,os
a=[x for x in json.load(open(sys.argv[1])).values() if x['nid']==2477][0]
for k,u in a['files'].items():
    if k not in('thumb','render'):subprocess.run(['curl','-sSL','-o',os.path.join(sys.argv[2],os.path.basename(u)),u.replace('http://','https://')],check=True)" $R/assets.json $H; fi
bash make_base_p.sh $R $W/t0 $W/b0 $PWD/faces/f0.json >/dev/null                                  # 케이 기준(얼굴 차이 계산용)
HAIR=comm/h2477 ONLYF=1 bash make_base_p.sh $R $W/t1 $W/b1 $PWD/faces/lips/l04.json >/dev/null    # 얼굴 2번 + 입술 4번 + 머리
python3 face_morph.py ../../../../room1009/outfits $W/t0/out/f.json $W/t1/out/f.json $W/m 1.4
python3 hair_swap.py $W/m $W/t1/out/f.json $H/Hair_bun_brown.png $W/h
EAR=0.55 python3 face_oval.py $W/h $W/n 0.10 1.7 0.07 0.09                                            # 얼굴 윤곽을 달걀형으로(사용자 선택 4번) + 광대 좌우·앞뒤 들임
python3 bust_adj.py $W/n $W/n 0.2 0.12                                                               # 가슴 한 단계 줄이고 안쪽으로 모으기(사용자 선택 B)
rm -rf $W/out; python3 make_princess.py $W/n $W/out $LOOK
