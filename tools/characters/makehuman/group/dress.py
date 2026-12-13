# 맨몸 모델에 room1009 옷을 입히기(2026-12-13 단셀6): 옷의 hide([시작 삼각형, 개수] 쌍)만큼 몸 삼각형을 빼고 옷 메시를 더함
# python3 dress.py <nude.json> <옷.json> <저장.json>   (옷 그림 jpg는 같은 폴더에 있어야 함. rebuild_models.sh가 케이 폴더에 복사해 둠)
import json, sys
src, cl, out = sys.argv[1:4]
d = json.load(open(src)); o = json.load(open(cl))
h = o.get('hide', [])
for m in d['meshes']:
    if m['name'] != 'body': continue
    idx = m['idx']; nt = len(idx) // 3; keep = [True] * nt
    for i in range(0, len(h), 2):
        for t in range(h[i], min(nt, h[i] + h[i + 1])): keep[t] = False
    m['idx'] = [v for t in range(nt) if keep[t] for v in idx[3 * t:3 * t + 3]]
d['meshes'] += o['meshes']
json.dump(d, open(out, 'w'))
print('hidden', sum(h[1::2]), 'added', [m['name'] for m in o['meshes']])
