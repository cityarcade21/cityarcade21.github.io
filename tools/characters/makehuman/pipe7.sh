# build -> hair AO -> hair normal map -> rig -> expressions
set -e; D=$1; H=$2; N=$3; M=/root/.config/blender/4.2/extensions/user_default/mpfb/data; HC=${4:-c1677}; HN=${5:-hm_c1677n.png}
python3 -I $D/scripts/build.py $M $D/sys $D/out $H | grep -E "hide|verts"
[ -n "$MK" ] && python3 -I $D/scripts/makeup.py $M $D/out $D/out/model.json skin_$N.jpg $MK
[ -n "$HS" ] && python3 -I $D/scripts/hairlen.py $D/out/model.json $D/out/model.json $HS
[ -n "$HT" ] && python3 -I $D/scripts/hairslim.py $D/out/model.json $D/out/model.json $HT
python3 -I $D/scripts/hairao.py $D/out/model.json $D/out/$N.a.json $HC >/dev/null
python3 -c "
import json,sys;m=json.load(open(sys.argv[1]))
for x in m:
  if x['name']=='hair' and sys.argv[3]!='-': x['nrm']=sys.argv[3]
json.dump(m,open(sys.argv[2],'w'))" $D/out/$N.a.json $D/out/$N.s.json $HN
python3 -I $D/scripts/rig.py $M $D/out $D/out/$N.s.json $D/out/$N.r.json >/dev/null
python3 -I $D/scripts/expr.py $M $D/out $D/out/$N.s.json $D/out/$N.r.json $D/out/$N.json >/dev/null
echo built $N
if [ -n "$SC" ]; then python3 -I $D/scripts/scale.py $D/out/$N.json $D/out/$N.json $SC; fi
