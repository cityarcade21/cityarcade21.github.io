# 머리카락을 머리 뼈에만 붙이기(2026-12-13 신체오류수정1): 케이 단발이 목·윗등 뼈 무게를 일부 가져 고개를 들거나 숙이면 뒷머리가 늘어나 찢어지고 살이 보였다.
# python3 hair_rigid.py <in.json> <out.json> [조각들=hair]
import json,sys
d=json.load(open(sys.argv[1]));names=[b['name'] for b in d['bones']];H=names.index('head')
parts=(sys.argv[3] if len(sys.argv)>3 else 'hair').split(',')
for m in d['meshes']:
  if m['name'] in parts:
    n=len(m['skinWeight'])//4; m['skinIndex']=[H,0,0,0]*n; m['skinWeight']=[1.0,0,0,0]*n; print(m['name'],n)
json.dump(d,open(sys.argv[2],'w'))
