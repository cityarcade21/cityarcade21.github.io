# 서서 가린 전신 컷 시험 촬영(어려운 일 20): bash stand_try.sh <S(rebuild_models.sh 폴더)> <이름> <시각들> <사람들> <방향들> [종류=5]
#  예: CRO='[{"dx":-0.6,"dy":0.5},null,null]' EXPO=1 bash stand_try.sh $S base 3 0,1,2 0,1,7  → $S/o/base_<번호>.png (앞 5장은 키, 5번부터 사람×방향×시각 순) → python3 expo.py $S/o/base_{5..13}.png
S=$1; G=$(cd "$(dirname "$0")" && pwd); R=$(cd "$G/../../../.." && pwd); mkdir -p $S/o
python3 $G/stand_try.py $S/o/$2.json "$3" "$4" "$5" $6 | tail -1
cd $G && GD=$G/../gallery GNOSELF=1 MODELS=nude.json,nude.json,nude.json MHDIRS=$S/m/kei,$S/m/bess,$S/m/ser VW=${VW:-1080} VH=${VH:-1920} node group.js $R $S/o/$2 $S/o/$2.json 2>&1 | grep -v "^LOG\|GL Driver" | tail -5
