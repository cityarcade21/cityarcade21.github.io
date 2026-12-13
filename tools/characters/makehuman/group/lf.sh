#!/bin/bash
# 롱폼 스틸(2026-12-13 단셀5): bash lf.sh <스크래치> <5|10|20> [컷 번호들]  → <S>/lf<판>/s_<k>.png (1920×880, 자막 전)
# 모델은 rebuild_models.sh <S>로 먼저. 픽시·딥다크·잭·블랙레이·네이비스·오크는 저장소 chars/의 게임 모델(옷 입음)
S=$1; V=$2; C=$3; G=$(cd "$(dirname "$0")" && pwd); MH=$(cd $G/.. && pwd); R=$(cd $MH/../../.. && pwd); N=lf$V
cd $G && python3 longform.py $S/$N.json $V $C >/dev/null || exit 1
HELPX="$(cat fx_ep2.js wrist.js gest_hands.js fx_ep1n.js selfie.js lf_sets.js)" python3 mk_ep1.py $MH $S/$N.json $S/${N}s.json || exit 1
python3 -c "
import json,sys;p=sys.argv[1];d=json.load(open(p));d['shots']=[s.replace('(()=>{PLACE','(async()=>{PLACE',1) if 'await ' in s else s for s in d['shots']];json.dump(d,open(p,'w'))" $S/${N}s.json
D=$S/m/kei,$S/m/bess,$S/m/ser,$R/chars/pixie,$R/chars/deepdark; M=nude.json,nude.json,nude.json,pixie_game.json,deepdark_game.json
# 갇히기 전(옥상) 장면은 옷 입은 모델: CLOTHED=1 (케이 cocktail, 베스 드레스, 세리나 코트)
[ "$CLOTHED" = 1 ] && { D=$S/m/keic,$R/chars/bess,$R/chars/ember,$R/chars/pixie,$R/chars/deepdark; M=cocktail.json,hero_game.json,ember_game.json,pixie_game.json,deepdark_game.json; }
[ "$V" = 20 ] && { D=$D,$R/chars/jack,$R/chars/blackred,$R/chars/navis,$R/chars/oak; M=$M,jack_game.json,blackred_game.json,navis_game.json,oak_game.json; }
rm -rf $S/$N.tmp && mkdir -p $S/$N.tmp $S/$N
GNOSELF=1 GD=$MH/gallery MHDIRS=$D MODELS=$M VW=${VW:-1920} VH=${VH:-880} node group.js $R $S/$N.tmp/s $S/${N}s.json 2>&1 | grep -E "^E |Error|LOG" | head -8
python3 -c "
import json,sys,shutil;sel=sys.argv[3];ks=[int(x) for x in sel.split(',')] if sel else None
import glob,os
fs=sorted(glob.glob(sys.argv[1]+'/s_*.png'),key=lambda f:int(f.split('_')[-1][:-4]))
for j,f in enumerate(fs): shutil.move(f,'%s/s_%d.png'%(sys.argv[2],ks[j] if ks else j))" $S/$N.tmp $S/$N "$C"
