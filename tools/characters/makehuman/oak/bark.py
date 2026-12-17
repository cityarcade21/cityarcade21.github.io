# 나무껍질 무늬(칠·굴곡 둘 다 같은 함수를 씀). 3D 위치 → 결 값. 팔은 팔 방향으로, 그 밖은 위아래로 결이 흐른다.
import numpy as np
def _h(i, j, k):
    n = (i * 374761393 + j * 668265263 + k * 1274126177) & 0xffffffff
    n = ((n ^ (n >> 13)) * 1103515245) & 0xffffffff
    return ((n ^ (n >> 16)) & 0xffff) / 65535.0
def vnoise(p):
    p = np.asarray(p, float); i = np.floor(p).astype(np.int64); f = p - i; f = f * f * (3 - 2 * f)
    r = 0
    for dx in (0, 1):
        for dy in (0, 1):
            for dz in (0, 1):
                w = (f[:, 0] if dx else 1 - f[:, 0]) * (f[:, 1] if dy else 1 - f[:, 1]) * (f[:, 2] if dz else 1 - f[:, 2])
                r = r + w * _h(i[:, 0] + dx, i[:, 1] + dy, i[:, 2] + dz)
    return r
def limb_coords(p, arm, BH):
    # 팔(arm>0.5)은 어깨→손 방향을 '길이'로, 그 밖은 y를 길이로
    q = p.copy()
    for sg, n in ((1, 'l'), (-1, 'r')):
        a = BH['hand_' + n] - BH['upperarm_' + n]; a /= np.linalg.norm(a)
        u = np.cross(a, [0, 0, 1.]); u /= np.linalg.norm(u); v = np.cross(a, u)
        k = (arm > 0.5) & (p[:, 0] * sg > 0)
        r = p[k] - BH['upperarm_' + n]
        q[k] = np.stack([r @ u + 7 * sg, r @ a, r @ v], 1)
    return q
def bark(p, arm, BH):
    # 돌려줌: ridge(0~1 굵은 골), crack(0~1 갈라진 틈), fine(0~1 잔결)
    q = limb_coords(p, arm, BH)
    w = vnoise(q * [1.3, 0.35, 1.3] + 11) - 0.5                      # 결이 살짝 휘게
    qq = q + np.stack([w * 0.3, 0 * w, w * 0.3], 1)
    ridge = vnoise(qq * [4.6, 0.33, 4.6] + 3)
    c = vnoise(qq * [3.1, 0.2, 3.1] + 40)
    crack = np.clip(1 - np.abs(c - 0.5) / 0.045, 0, 1)
    fine = vnoise(qq * [15, 1.6, 15] + 70)
    return ridge, crack, fine
