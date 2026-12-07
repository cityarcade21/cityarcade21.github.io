# 게임 케이 가슴 모양 다듬기 (2026-12-07 사용자: "안쪽으로 모으고 봉긋하게 동그랗게". bust_game.py 70% 다음에 한 번만)
# python3 bust_shape.py 파일.json [...]   환경 변수 IN(가운데로 모으기), LIFT(위로), ROUND(둥글게 채우기)
# 가슴 가운데(좌우 x ±0.7, 높이 y 4.07)에서 반지름 R 안의 앞쪽(z > 1.18) 점만 움직인다. 빛 방향(n)은 바뀐 점만 다시 계산.
import json, os, sys
import numpy as np
IN = float(os.environ.get('IN', '0.15')); LIFT = float(os.environ.get('LIFT', '0.1')); ROUND = float(os.environ.get('ROUND', '0.3'))
CX, CY, R, RIB_Z, HMAX = 0.7, 4.07, 0.95, 1.18, 0.43
SKIP = ('hair', 'eyes', 'brows', 'lashes', 'earrings', 'shoes')
ARM = ('upperarm', 'lowerarm', 'hand', 'index', 'middle', 'pinky', 'ring', 'thumb')
def ss(a, b, x): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
def welded_normals(P, idx):
    _, inv = np.unique(np.round(P, 5), axis=0, return_inverse=True); inv = inv.ravel()
    F = np.array(idx).reshape(-1, 3); fn = np.cross(P[F[:, 1]] - P[F[:, 0]], P[F[:, 2]] - P[F[:, 0]])
    acc = np.zeros((inv.max() + 1, 3))
    for k in range(3): np.add.at(acc, inv[F[:, k]], fn)
    N = acc[inv]; return N / np.maximum(np.linalg.norm(N, axis=1, keepdims=True), 1e-12)
for f in sys.argv[1:]:
    M = json.load(open(f)); bones = M.get('bones') or json.load(open(os.path.join(os.path.dirname(os.path.abspath(f)), '..', 'hero_game.json')))['bones']
    arm = [i for i, b in enumerate(bones) if b['name'].startswith(ARM)]
    for m in M['meshes']:
        if m['name'] in SKIP: continue
        P = np.array(m['pos'], float)
        SI = np.array(m['skinIndex']).reshape(len(P), -1); SW = np.array(m['skinWeight']).reshape(len(P), -1)
        keep = 1 - np.clip(sum(SW[:, j] * np.isin(SI[:, j], arm) for j in range(SI.shape[1])), 0, 1)
        x, y, z = P[:, 0], P[:, 1], P[:, 2]; s = np.sign(x)
        d = np.hypot(np.abs(x) - CX, y - CY); w = ss(R, 0.2 * R, d) * keep * ss(RIB_Z, RIB_Z + 0.08, z)
        ch = w > 1e-4
        if not ch.any(): continue
        h = z - RIB_Z; t = np.clip(h / HMAX, 0, 1)
        P[:, 0] = x - s * IN * w
        P[:, 1] = y + LIFT * w
        P[:, 2] = z + ROUND * HMAX * w * 4 * t * (1 - t) * 0.5     # 중간 높이를 채워 끝이 뾰족하지 않고 둥근 반구처럼
        m['pos'] = np.round(P, 5).tolist()
        if 'n' in m:
            N = np.array(m['n'], float).reshape(-1, 3); N[ch] = welded_normals(P, m['idx'])[ch]; m['n'] = np.round(N, 4).ravel().tolist()
        print(f, m['name'], 'changed', int(ch.sum()))
    json.dump(M, open(f, 'w'), separators=(',', ':'))
