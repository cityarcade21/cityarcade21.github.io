# 옆머리 끝 다듬기 (2026-12-04, 릴스 화면에서 옆머리 앞 가장자리가 곧은 선으로 떨어지고 끝이 뾰족한 쐐기처럼 보이던 것)
# python3 hairend.py 폴더/hero_game.json   → 같은 파일의 머리카락 점만 고친다(한 번만 돌릴 것). make_reel_hi.sh에서 clothfit 앞
# ① 앞·아래 모서리(턱 옆 뾰족한 끝)를 위로 올리고 뒤로 당겨 둥글게 ② 앞 가장자리는 볼 높이에서 살짝 앞으로, 턱 쪽에서 뒤로 휘게(단발 끝이 턱 쪽으로 말리는 모양)
# 옮긴 점은 머리 가운데에서 본 방향마다 살보다 0.035 바깥에 남긴다(hairframe.py와 같은 방식)
import json, os, sys
import numpy as np

DST = sys.argv[1]; E = lambda k, d: float(os.environ.get(k, d))
UP = E('UP', 0.16); BACK = E('BACK', 0.14); WAVE = E('WAVE', 0.05)
M = json.load(open(DST)); g = lambda n: next(p for p in M['meshes'] if p['name'] == n)
H = g('hair'); hp = np.array(H['pos'], float); B = np.array(g('body')['pos'], float)
HB = B[(B[:, 1] > 6.4) & (np.abs(B[:, 0]) < 1.2)]; c = np.array([0, 7.55, 0.30])
ss = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))
x, y, z = hp[:, 0].copy(), hp[:, 1].copy(), hp[:, 2].copy()
side = ss(0.35, 0.55, np.abs(x))
wc = side * (1 - ss(6.75, 7.3, y)) * ss(0.45, 1.0, z)            # 앞·아래 모서리
hp[:, 1] += UP * wc; hp[:, 2] -= BACK * wc
we = side * ss(0.6, 0.95, z) * ss(6.9, 7.2, y) * (1 - ss(7.9, 8.1, y))   # 앞 가장자리 띠
hp[:, 2] += WAVE * we * np.sin((y - 6.9) / 1.2 * np.pi)
moved = (wc > 0) | (we > 0)
VB = HB - c; DB = np.linalg.norm(VB, axis=1); UB = VB / DB[:, None]
for n in np.where(moved)[0]:
    v = hp[n] - c; r = np.linalg.norm(v); u = v / r; sb = (UB @ u) > np.cos(np.radians(8))
    if sb.any():
        lim = DB[sb].max() + 0.035
        if r < lim: hp[n] = c + u * lim
H['pos'] = np.round(hp, 5).tolist(); H.pop('n', None)
json.dump(M, open(DST, 'w'), separators=(',', ':'))
print('hairend: moved', int(moved.sum()), 'corner up', UP, 'back', BACK)
