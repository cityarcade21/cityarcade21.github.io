# Room1009 최신 케이(room1009/outfits/base.json + 옷 하나)를 사진용 모델 하나로 합치기 (2026-12-07, 잭과 나란히 찍으려고)
# python3 kay_latest.py <저장소> <옷 id, 예: tee_01> <출력폴더>  → <출력>/kay.json, 그림은 링크로 둔다
import json, os, sys
R, OID, OUT = sys.argv[1:4]; D = os.path.abspath(os.path.join(R, 'room1009/outfits')); os.makedirs(OUT, exist_ok=True)
B = json.load(open(os.path.join(D, 'base.json')))
it = [x for x in json.load(open(os.path.join(D, 'list.json'))) if x['id'] == OID][0]
O = json.load(open(os.path.join(D, it['shape'] + '.json')))
body = [m for m in B['meshes'] if m['name'] == 'body'][0]
kill = set()
for i in range(0, len(O.get('hide', [])), 2): kill.update(range(O['hide'][i], O['hide'][i] + O['hide'][i + 1]))
idx = body['idx']; body['idx'] = [v for t in range(len(idx) // 3) if t not in kill for v in idx[3 * t:3 * t + 3]]
for m in O['meshes']:
    m['tex'] = it.get('tex', {}).get(m['name'], m['tex']); B['meshes'].append(m)
for m in B['meshes']:
    m.pop('morph', None)
    s = os.path.join(D, m['tex']); d = os.path.join(OUT, m['tex'])
    if os.path.exists(s) and not os.path.exists(d): os.symlink(s, d)
json.dump(B, open(os.path.join(OUT, 'kay.json'), 'w'))
ys = [p[1] for m in B['meshes'] if m['name'] == 'body' for p in m['pos']]
print(OID, it.get('name'), 'meshes', [m['name'] for m in B['meshes']], 'body y', round(min(ys), 2), round(max(ys), 2))
