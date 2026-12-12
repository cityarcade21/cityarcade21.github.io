#!/bin/bash
# run4.sh <이름> [목록]: gest.py → 네 묶음 동시 촬영 → 로그·그림 모음
S=${S:?스크래치 폴더}; G=$(cd "$(dirname "$0")/.." && pwd); cd $S/h; n=$1
KK=$S/ep2 python3 $G/gest.py $n.json ${2:-k1000} >/dev/null || exit 1
python3 -c "
import json;d=json.load(open('$n.json'));q=(len(d)+3)//4
for i in range(4):json.dump(d[i*q:(i+1)*q],open('${n}P%d.json'%i,'w'))"
for i in 0 1 2 3; do $G/gest_tools/shoot.sh ${n}P$i.json $S/h/${n}P$i > ${n}P$i.log & done; wait
mkdir -p $n; python3 - $n <<'P'
import json,sys,shutil
n=sys.argv[1];k=0;L=[]
for i in range(4):
  m=len(json.load(open(f'{n}P{i}.json')));L+=[l for l in open(f'{n}P{i}.log') if l.startswith('LOG')]
  for j in range(m): shutil.move(f'{n}P{i}_{j}.png',f'{n}/{n}_{k}.png');k+=1
open(n+'.log','w').writelines(L);print(k,len(L))
P
grep -hv '^LOG' ${n}P*.log | head -3
