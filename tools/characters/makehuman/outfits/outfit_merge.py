# 옷 json 두 개를 한 벌로 합치기(2026-12-06 잠옷 + 속 브래지어): python3 outfit_merge.py 겉옷.json 속옷.json 출력.json
# 조각(meshes)을 이어 붙이고 가려진 몸 면(hide)을 합친다. 모양 이름·그 밖의 값은 겉옷 것을 쓴다
import json, sys
from garment import runs
A, Bj = json.load(open(sys.argv[1])), json.load(open(sys.argv[2]))
ex = lambda r: {i for k in range(0, len(r), 2) for i in range(r[k], r[k] + r[k + 1])}
A['meshes'] += Bj['meshes']; A['hide'] = runs(sorted(ex(A['hide']) | ex(Bj['hide'])))
json.dump(A, open(sys.argv[3], 'w'), separators=(',', ':')); print('meshes', [m['name'] for m in A['meshes']])
