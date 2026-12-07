# 게임 케이 엉덩이 뒤로 나온 정도 줄이기 (2026-12-07 사용자: 운전게임 케이 엉덩이를 지금의 80%로, 비교 스샷 먼저)
# python3 glute_game.py 파일.json [파일.json ...]   (환경 변수 GLUTE, 기본 0.8. 파일을 그 자리에서 고친다)
# bust_game.py와 같은 방식: 허리 뒤 기준면 BACK_Z(-0.2)보다 뒤로 나온 만큼에 비율을 곱한다. 높이 y 0.4~2.6에서 부드럽게 켜고 끔.
# 팔·손 점(엉덩이 옆에 늘어진 손)은 건드리지 않는다. 되돌리기: git 이전 파일 또는 GLUTE=1/0.8(1.25)로 한 번 더.
import json, os, sys
import numpy as np
GLUTE = float(os.environ.get('GLUTE', '0.8'))
BACK_Z = float(os.environ.get('BACK_Z', '-0.2'))
SKIP = ('hair', 'eyes', 'brows', 'lashes', 'earrings', 'shoes')
ARM = ('upperarm', 'lowerarm', 'hand', 'index', 'middle', 'pinky', 'ring', 'thumb')
def ss(a, b, x): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
def welded_normals(P, idx):
    key = np.round(P, 5); _, inv = np.unique(key, axis=0, return_inverse=True); inv = inv.ravel()
    F = np.array(idx).reshape(-1, 3); fn = np.cross(P[F[:, 1]] - P[F[:, 0]], P[F[:, 2]] - P[F[:, 0]])
    acc = np.zeros((inv.max() + 1, 3))
    for k in range(3): np.add.at(acc, inv[F[:, k]], fn)
    N = acc[inv]; return N / np.maximum(np.linalg.norm(N, axis=1, keepdims=True), 1e-12)
for f in sys.argv[1:]:
    M = json.load(open(f)); bones = M.get('bones')
    if not bones:
        bones = json.load(open(os.path.join(os.path.dirname(os.path.abspath(f)), '..', 'hero_game.json')))['bones']
    arm = [i for i, b in enumerate(bones) if b['name'].startswith(ARM)]
    for m in M['meshes']:
        if m['name'] in SKIP: continue
        P = np.array(m['pos'], float); shp = P.shape; P = P.reshape(-1, 3)
        SI = np.array(m['skinIndex']).reshape(len(P), -1); SW = np.array(m['skinWeight']).reshape(len(P), -1)
        keep = 1 - np.clip(sum(SW[:, j] * np.isin(SI[:, j], arm) for j in range(SI.shape[1])), 0, 1)
        y, z = P[:, 1], P[:, 2]
        w = ss(0.4, 1.0, y) * (1 - ss(2.1, 2.6, y)) * keep * (z < BACK_Z)
        ch = w > 0
        if not ch.any(): continue
        P[:, 2] = np.where(ch, BACK_Z + (z - BACK_Z) * (1 - (1 - GLUTE) * w), z)
        m['pos'] = np.round(P.reshape(shp), 5).tolist()
        if 'n' in m:
            N = np.array(m['n'], float).reshape(-1, 3); N[ch] = welded_normals(P, m['idx'])[ch]
            m['n'] = np.round(N, 4).ravel().tolist()
        print(os.path.basename(f), m['name'], 'changed', int(ch.sum()))
    json.dump(M, open(f, 'w'), separators=(',', ':'))
