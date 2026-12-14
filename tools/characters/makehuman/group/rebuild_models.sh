#!/bin/bash
# 케이·베스·세리나 맨몸 모델과 Kokoro를 처음부터 다시 만들기(2026-12-12 촬영7, 약 5분). 결과는 스크래치에만(커밋 금지)
# bash rebuild_models.sh <스크래치 폴더>   → <S>/m/{kei,bess,ser}/nude.json, <S>/kk/kokoro-v1.0.onnx·voices-v1.0.bin
# 베스 재료(princess 폴더)는 claude/eloquent-mendel-rekkd3 브랜치에서 꺼내고 .git/info/exclude로 커밋에서 뺀다
set -e; S=$(mkdir -p "$1" && cd "$1" && pwd); MH=$(cd "$(dirname "$0")/.." && pwd); R=$(cd "$MH/../../.." && pwd); M=$S/mat
pip install -q scipy kokoro-onnx soundfile 2>/dev/null || true
mkdir -p $M $S/kk $S/m
[ -d $M/mpfb/mpfb/data ] || { curl -sSL -o $M/mpfb2.zip https://files.makehumancommunity.org/plugins/mpfb2-latest.zip; mkdir -p $M/mpfb; unzip -q -o $M/mpfb2.zip -d $M/mpfb; }
[ -d $M/sys/skins ] || { curl -sSL -o $M/sys.zip https://files.makehumancommunity.org/asset_packs/makehuman_system_assets/makehuman_system_assets_cc0.zip; mkdir -p $M/sys; unzip -q -o $M/sys.zip -d $M/sys; }
[ -f $M/sys/comm/h1677/bob_curled_under.obj ] || { curl -sSL -o $M/assets.json https://www.makehumancommunity.org/sites/default/files/assets.json
  python3 - $M <<'P'
import json,os,sys,urllib.request
M=sys.argv[1];a=json.load(open(M+'/assets.json'))
for it in (a.values() if isinstance(a,dict) else a):
  n=str(it.get('nid'))
  if n in ('2667','1677'):
    d=f'{M}/sys/comm/h{n}';os.makedirs(d,exist_ok=True)
    for k,u in it['files'].items(): urllib.request.urlretrieve(u.replace('http://','https://'),os.path.join(d,os.path.basename(u)))
P
}
U=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
[ -f $S/kk/kokoro-v1.0.onnx ] || curl -sSL -o $S/kk/kokoro-v1.0.onnx $U/kokoro-v1.0.onnx
[ -f $S/kk/voices-v1.0.bin ] || curl -sSL -o $S/kk/voices-v1.0.bin $U/voices-v1.0.bin
mkdir -p $S/r2 && ln -sfn $M/mpfb/mpfb $S/r2/mpfb && ln -sfn $M/sys $S/r2/sysx
# 케이
mkdir -p $S/m/kei && cp $R/room1009/outfits/*.jpg $R/room1009/outfits/*.png $S/m/kei/ 2>/dev/null || true
python3 $MH/group/strip.py $R/room1009/outfits/base.json $S/m/kei/nude.json slippers >/dev/null
# 세리나(가슴 다듬기: 임시 노멀 n(점 수×3) 넣고 잘게 나누기 → 부드럽게)
cd $MH && EM_GAME=0 bash ember/make_ember.sh $S/r2 $S/m/ser >/dev/null
python3 group/strip.py $S/m/ser/ember.json $S/m/ser/s0.json shoes >/dev/null
python3 - $S/m/ser/s0.json <<'P'
import json,sys;d=json.load(open(sys.argv[1]))
for m in d['meshes']:
  if m['name']=='body': p=m['pos']; m['n']=[0.0]*((len(p) if isinstance(p[0],list) else len(p)//3)*3)
json.dump(d,open(sys.argv[1],'w'))
P
python3 outfits/bust_subdiv.py $S/m/ser/s0.json $S/m/ser/s1.json $S/m/ser/extra.json
N=40 R=1.3 python3 group/bust_smooth.py $S/m/ser/s1.json $S/m/ser/nude.json
python3 - $S/m/ser/nude.json <<'P'
import json,sys;d=json.load(open(sys.argv[1]))
for m in d['meshes']:
  if m['name']=='body': m.pop('n',None)
json.dump(d,open(sys.argv[1],'w'))
P
# 베스
cd $R && { [ -d $MH/princess ] || { git fetch -q origin claude/eloquent-mendel-rekkd3 && git archive FETCH_HEAD tools/characters/makehuman/princess | tar -x; }; grep -q "princess/" .git/info/exclude || echo "tools/characters/makehuman/princess/" >> .git/info/exclude; }
cd $MH/princess && mkdir -p $S/pw/mh && ln -sfn $M/mpfb $S/pw/mh/mpfb && ln -sfn $M/sys $S/pw/mh/sysx
bash make_all.sh $S/pw >/dev/null
python3 -c "import json;d=json.load(open('looks/v1_nobun.json'));d['glove']=1.5;json.dump(d,open('$S/look_bess.json','w'),indent=1)"
KEEPBODY=1 python3 make_princess.py $S/pw/n $S/m/bess $S/look_bess.json >/dev/null
cp $S/pw/out/*.png $S/pw/out/*.jpg $S/m/bess/ 2>/dev/null || true
python3 $MH/group/strip.py $S/m/bess/princess.json $S/m/bess/nude.json gown,piping,shoes >/dev/null
cd $R && git checkout -q -- tools/characters/makehuman/outfits/__pycache__ 2>/dev/null || true   # 실행하며 바뀐 캐시 되돌리기
# 어깨 피부 무게 펴기(2026-12-13 신체오류수정1, 사용자 선택 D: 팔 들 때 겨드랑이·가슴 위 주름 없앰)
for w in kei bess ser; do N=60 K=0.6 R=4 python3 $MH/group/shoulder_smooth.py $S/m/$w/nude.json $S/m/$w/nude.json >/dev/null; done
# 세리나 가슴 바깥 위·겨드랑이 앞 혹 펴기(2026-12-13 감독14, 사용자 선택 C). 끄려면 AXILLA=0
[ "${AXILLA:-1}" = 1 ] && CX=1.28 CY=4.72 CZ=0.95 R=0.45 N=60 python3 $MH/group/axilla_smooth.py $S/m/ser/nude.json $S/m/ser/nude.json >/dev/null
# 케이·베스 겨드랑이 앞 주름 펴기 보정(2026-12-13 어려운 일 17: 두 팔을 머리 뒤로 올리면 남던 뾰족한 살 조각. group.js가 팔 든 각도에 맞춰 섞음)
for w in kei bess; do python3 $MH/group/armpit_fix.py $S/m/$w/nude.json $S/m/$w/nude.json $MH/group/armup_$w.json >/dev/null; done
# 머리카락 패치 2개는 기본 끔(2026-12-13 감독12, 사용자: 가까이 찍으면 전보다 이상함 → 원복). 켜려면 HAIRFIX=1 HAIRRIGID=1
# 케이·베스 머리카락 다듬기(2026-12-13 어려운 일 17: 가까이 찍으면 겹 끝이 조각처럼 보이고 틈으로 두피 살색이 보이던 것): 가장자리 펴기 + 잘게 나눠 다듬기 + 두피 덮개
[ "${HAIRFIX:-0}" = 1 ] && for w in kei bess; do python3 $MH/group/hair_edge.py $S/m/$w/nude.json $S/m/$w/nude.json >/dev/null; python3 $MH/group/hair_subdiv.py $S/m/$w/nude.json $S/m/$w/nude.json >/dev/null; ERODE=3 python3 $MH/group/scalp_cap.py $S/m/$w/nude.json $S/m/$w/nude.json >/dev/null; done
# 케이 관자놀이 머리카락 매듭·가로 주름 펴기(2026-12-13 어려운 일 18: 얼굴 가까운 샷에서 겹 끝이 갈라져 보이던 것). 사용자 승인으로 기본 켬, 끄려면 HAIRKNOT=0
[ "${HAIRKNOT:-1}" = 1 ] && python3 $MH/group/hair_unfold.py $S/m/kei/nude.json $S/m/kei/nude.json >/dev/null
# 케이 단발 머리끝·가장자리 다듬기(2026-12-13 어려운 일 19: 가까운 컷에서 머리 가장자리 밝은 조각·톱니, 가르마 앞 끝 어두운 조각). 기본 켬, 끄려면 HAIRRIM=0
[ "${HAIRRIM:-1}" = 1 ] && python3 $MH/group/hair_rim.py $S/m/kei/nude.json $S/m/kei/nude.json >/dev/null
# 머리카락은 머리 뼈만 따라가게(2026-12-13 신체오류수정1: 고개를 들거나 숙이면 뒷머리가 찢어져 살이 보였음)
[ "${HAIRRIGID:-0}" = 1 ] && for w in kei bess ser; do python3 $MH/group/hair_rigid.py $S/m/$w/nude.json $S/m/$w/nude.json >/dev/null; done
# 무릎 붉은 얼룩 지우기(2026-12-13 신체오류수정2: 피부 그림 무릎 자리 붉은 칠이 앉으면 멍처럼 보임. 세 사람 같은 UV)
for f in kei/body.jpg bess/p_body.jpg ser/skin.jpg; do python3 $MH/group/knee_tone.py $S/m/$f $S/m/$f >/dev/null; done
# 베스·세리나 웃을 때 팔자주름 줄이기(2026-12-14 케이표정개선1, 사용자 선택 D). 케이는 base.json에 이미 들어가 여기서 다시 하지 않음. 끄려면 SMILEFOLD=0
[ "${SMILEFOLD:-1}" = 1 ] && for w in bess ser; do python3 $MH/smile_fold.py $S/m/$w/nude.json $S/m/$w/nude.json 100 .9 "" .8 >/dev/null; done
echo "DONE: $S/m/{kei,bess,ser}/nude.json"
