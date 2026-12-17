# 미도리 목 −2cm + 머리 +8%(2026-12-17 미도리9 사용자 선택 C). 정강이 줄인 뒤(몸 0.4249 내려감) 기준 값. 파일에 headK 표시
# bash tools/midori_headneck_apply.sh 파일…
Y0=5.4751; Y1=6.1251; DY=-0.189; K=1.08; PZ=0.39592
for f in "$@"; do
  python3 -c "import json,sys;M=json.load(open(sys.argv[1]));sys.exit(0 if isinstance(M,dict) and not M.get('headK') else 1)" "$f" || { echo "건너뜀 $f"; continue; }
  python3 tools/midori_neck.py $DY "$f" "$f" $Y0 $Y1
  PZ=$PZ python3 tools/midori_head.py $K "$f" "$f" $(python3 -c "print($Y1+$DY)")
  python3 -c "import json,sys;M=json.load(open(sys.argv[1]));M['headK']=1.08;json.dump(M,open(sys.argv[1],'w'),separators=(',',':'))" "$f"
done
