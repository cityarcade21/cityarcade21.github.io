# 옷에 morph 넣기(2026-12-07 K 의상 14 바니걸): 바꾼 몸(bust_shape.py 출력 등)과 원래 몸의 차이를 옷 json의 "morph"로 적는다.
# python3 morph_from_base.py 원래몸.json 바꾼몸.json 옷.json 출력.json   (morph: [점 번호, dx,dy,dz, nx,ny,nz]×n, 움직인 점만)
import json, sys
import numpy as np
from garment import Body
a, b, src, dst = sys.argv[1:5]
A = Body(json.load(open(a))); Bm = Body(json.load(open(b)))
d = Bm.P - A.P; mv = np.nonzero(np.linalg.norm(d, axis=1) > 1e-4)[0]
O = json.load(open(src)); out = []
for i in mv: out += [int(i)] + np.round(d[i], 4).tolist() + np.round(Bm.N[i], 3).tolist()
O['morph'] = out; json.dump(O, open(dst, 'w'), separators=(',', ':'))
print('morph points', len(mv))
