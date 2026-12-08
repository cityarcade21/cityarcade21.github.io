# 양옆 머리가 얼굴과 이마를 살짝 더 가리게 (2026-12-04 사용자 요청)
# python3 hairframe.py 입력.json 출력.json   (환경 변수 SHIFT, DROP)
# 1) 옆머리(볼~관자놀이 높이, 머리 옆쪽)를 머리 둘레를 따라 얼굴 쪽(앞)으로 SHIFT도만큼 돌린다. 끝으로 갈수록(아래) 덜 돌리지 않고 같은 만큼
# 2) 가르마 양쪽 앞머리 끝(이마 위 모서리)을 DROP만큼 아래로 내려 이마 양쪽을 덮는다
# 옮긴 뒤 머리카락이 얼굴 살 안으로 들어가지 않게, 머리 가운데에서 본 방향마다 살보다 0.035 바깥에 남긴다
import json, os, sys
import numpy as np

SRC, DST = sys.argv[1], sys.argv[2]
SHIFT = np.radians(float(os.environ.get('SHIFT', '12')))
DROP = float(os.environ.get('DROP', '0.12'))
M = json.load(open(SRC)); g = lambda n: next(p for p in M['meshes'] if p['name'] == n)
H = g('hair'); hp = np.array(H['pos'], float); B = np.array(g('body')['pos'], float)
HB = B[(B[:, 1] > 6.4) & (np.abs(B[:, 0]) < 1.2)]
c = np.array([0, 7.55, 0.30]); CZ = 0.30


def ss(a, b, x):
    t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)


x, y, z = hp[:, 0], hp[:, 1], hp[:, 2]
th = np.arctan2(np.abs(x), z - CZ); rr = np.hypot(x, z - CZ)
w = ss(6.6, 6.9, y) * (1 - ss(8.1, 8.4, y)) * ss(np.radians(30), np.radians(55), th) * (1 - ss(np.radians(120), np.radians(150), th))
th2 = th - SHIFT * w
hp[:, 0] = np.sign(x) * rr * np.sin(th2); hp[:, 2] = CZ + rr * np.cos(th2)
wd = ss(7.95, 8.15, y) * (1 - ss(8.4, 8.55, y)) * ss(0.12, 0.3, np.abs(x)) * (1 - ss(0.65, 0.85, np.abs(x))) * ss(0.4, 0.7, z)
hp[:, 1] -= DROP * wd
moved = (w > 0) | (wd > 0)
VB = HB - c; DB = np.linalg.norm(VB, axis=1); UB = VB / DB[:, None]
for n in np.where(moved)[0]:
    v = hp[n] - c; r = np.linalg.norm(v); u = v / r
    sb = (UB @ u) > np.cos(np.radians(8))
    if sb.any():
        lim = DB[sb].max() + 0.035
        if r < lim: hp[n] = c + u * lim
H['pos'] = hp.tolist(); H.pop('n', None)
json.dump(M, open(DST, 'w'), separators=(',', ':'))
print('shift', np.degrees(SHIFT), 'drop', DROP, 'moved', int(moved.sum()))
