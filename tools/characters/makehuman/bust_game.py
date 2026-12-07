# 게임 케이 가슴 깊이 줄이기 (2026-12-07 사용자: 운전게임 케이 가슴을 지금의 70%로. 시안 docs/mockups/kay_bust.html)
# python3 bust_game.py 파일.json [파일.json ...]   (환경 변수 BUST, 기본 0.7. 파일을 그 자리에서 고친다)
# size.py와 같은 방식(가슴 깊이 RIB_Z 1.18 앞으로 나온 만큼에 비율을 곱함)인데, 게임 모델(chars/kay/hero_game.json)과
# 옷 파일(chars/kay/outfits/*.json, 몸 피부 skin 포함)에 모두 쓸 수 있고, 저장된 빛 방향(n)은 바뀐 점만 다시 계산한다.
# 되돌리기: git에서 예전 파일을 꺼내거나, BUST=1/0.7(약 1.4286)로 한 번 더 돌리면 원래 모양으로 돌아온다(같은 공식의 역).
import json, os, sys
import numpy as np
BUST = float(os.environ.get('BUST', '0.7'))
RIB_Z = 1.18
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
    arm = [i for i, b in enumerate(bones) if b['name'].startswith(ARM)] if bones else None
    if arm is None:  # 옷 파일은 뼈 목록이 없어 본 모델에서 가져온다
        B = json.load(open(os.path.join(os.path.dirname(os.path.abspath(f)), '..', 'hero_game.json')))['bones']
        arm = [i for i, b in enumerate(B) if b['name'].startswith(ARM)]
    for m in M['meshes']:
        if m['name'] in SKIP: continue
        P = np.array(m['pos'], float)
        SI = np.array(m['skinIndex']).reshape(len(P), -1); SW = np.array(m['skinWeight']).reshape(len(P), -1)
        keep = 1 - np.clip(sum(SW[:, j] * np.isin(SI[:, j], arm) for j in range(SI.shape[1])), 0, 1)
        y, z = P[:, 1], P[:, 2]
        wb = ss(2.9, 3.3, y) * (1 - ss(4.7, 5.1, y)) * keep * (z > RIB_Z)
        ch = wb > 0
        if not ch.any(): continue
        P[:, 2] = np.where(ch, RIB_Z + (z - RIB_Z) * (1 - (1 - BUST) * wb), z)
        m['pos'] = np.round(P, 5).tolist()
        if 'n' in m:
            N = np.array(m['n'], float).reshape(-1, 3); N[ch] = welded_normals(P, m['idx'])[ch]
            m['n'] = np.round(N, 4).ravel().tolist()
        print(f, m['name'], 'changed', int(ch.sum()))
    json.dump(M, open(f, 'w'), separators=(',', ':'))
