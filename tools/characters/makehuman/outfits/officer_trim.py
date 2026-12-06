# 2026-12-06 K 의상 11 장교 군복: 재킷에 가려 안 보이는 셔츠(V 아래·소매)·바지(허리 위) 삼각형 잘라 내기(뚫림 없앰, 2.5MB→1.2MB)
# python3 officer_trim.py in.json out.json
import json, sys, numpy as np
d = json.load(open(sys.argv[1]))
rule = {'offsh': lambda P: (P[:, 1].min() > 4.2) & (np.abs(P[:, 0]).max() < 1.0),
        'offpt': lambda P: P[:, 1].min() < 2.4,
        # 2026-12-06 K 의상 12 정장: 재킷 V(YV 3.5) 아래·소매 속 셔츠, 재킷 밑단(2.05) 위 치마 허리는 안 보임
        'sshirt': lambda P: (P[:, 1].min() > 3.3) & (np.abs(P[:, 0]).max() < 1.0),
        'skirt': lambda P: P[:, 1].min() < 2.3}
for m in d['meshes']:
    if m['name'] not in rule: continue
    P = np.array(m['pos']).reshape(-1, 3); F = np.array(m['idx']).reshape(-1, 3)
    keep = np.array([rule[m['name']](P[f]) for f in F]); F = F[keep]
    used = np.unique(F); mp = -np.ones(len(P), int); mp[used] = np.arange(len(used))
    nv = len(P)
    for k in ('pos', 'uv', 'n', 'skinIndex', 'skinWeight', 'col'):
        if k not in m: continue
        if len(m[k]) == nv: m[k] = [m[k][i] for i in used]
        else:
            w = len(m[k]) // nv; a = np.array(m[k]).reshape(nv, w)[used].reshape(-1)
            m[k] = [round(float(v), 4) for v in a] if a.dtype.kind == 'f' else a.tolist()
    m['idx'] = mp[F].reshape(-1).tolist()
    print(m['name'], len(P), '->', len(used))
json.dump(d, open(sys.argv[2], 'w'), separators=(',', ':'))
