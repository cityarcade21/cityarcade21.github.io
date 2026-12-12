# 가슴 부피만 줄이기(2026-12-11 사용자: "모양은 맞는데 크기를 줄여야 함. 크기는 전체 부피, 면적이 좁아지는 게 아님")
# 가슴 밑면(둘레) 안쪽을 둘레 값으로 매끈하게 채워 '가슴 없는 가슴벽'을 구하고, 벽에서 앞으로 솟은 양(z)만 s배로 줄인다.
# 밑면 둘레·가운데로 모은 자리(x)·높이(y)는 그대로라 면적은 좁아지지 않는다.
# python3 -I bust_volume.py <r.json> <출력.json> <s> [밑면 반지름 RB=0.85]
import sys, json, numpy as np
M = json.load(open(sys.argv[1])); s = float(sys.argv[3]); RB = float(sys.argv[4]) if len(sys.argv) > 4 else 0.85
bd = [m for m in M['meshes'] if m['name'] == 'body'][0]; P = np.array(bd['pos'], float).reshape(-1, 3); I = np.array(bd['idx']).reshape(-1, 3)
B = {b['name']: b['head'] for b in M['bones']}
key = {}; gid = np.zeros(len(P), int)
for i, p in enumerate(np.round(P, 5)): gid[i] = key.setdefault(tuple(p), len(key))
G = np.zeros((len(key), 3)); G[gid] = P; nb = [set() for _ in key]
for t in gid[I]:
    for a, b in ((0, 1), (1, 2), (2, 0)): nb[t[a]].add(t[b]); nb[t[b]].add(t[a])
nb = [list(n) for n in nb]
reg = np.zeros(len(G), bool); ap = []
for sg in (1, -1):
    ch = np.nonzero((G[:, 1] > B['spine_03'][1]) & (G[:, 1] < B['upperarm_l'][1]) & (sg * G[:, 0] > 0.3) & (sg * G[:, 0] < 1.3))[0]; a = G[ch[G[ch, 2].argmax()]]; ap.append(a)
    reg |= (np.hypot(G[:, 0] - a[0], G[:, 1] - a[1]) < RB) & (G[:, 2] > a[2] - 1.2)
W = G[:, 2].copy(); act = np.nonzero(reg)[0]
for it in range(600): W[act] = np.array([W[n].mean() for n in (nb[i] for i in act)])   # 둘레를 고정한 채 안쪽을 매끈하게(가슴 없는 벽)
h = G[:, 2] - W; G[reg, 2] = W[reg] + h[reg] * s
bd['pos'] = G[gid].reshape(np.array(bd['pos']).shape).tolist(); json.dump(M, open(sys.argv[2], 'w'))
print('bust volume', s, 'verts', len(act), 'max height', round(float(h[reg].max()), 3), 'apex', np.round(ap[0], 2))
