# 앞머리를 이마 쪽으로 넣기 (2026-12-05, 사용자 요청 "앞머리가 튀어나오지 않게 안으로 조금 넣기" → 16차 뒤 다시 "앞머리 부분이 튀어나오지 않게")
# python3 bangsin.py 입력.json 출력.json   (입력은 headshort.py까지 한 모델)
# 방법: 이마 앞면을 고르게 편 높이 지도(x, y → z)로 만들고, 얼굴 앞쪽 머리 점이 그 면에서 떠 있는 거리를 F배로 줄인다(최소 MIN은 남긴다).
#       양옆(|x| 0.4~0.62), 눈 아래(y 6.55~6.65), 정수리 쪽(y YT0~YT1)으로 갈수록 서서히 약하게 해서 옆머리·윗머리와 이어지게 한다.
#       (처음에는 점마다 가장 가까운 살을 기준으로 했더니 기준이 튀어 겉면이 구겨졌고, 그다음에는 일정한 거리만 뒤로 밀었더니 이마 위쪽이 덜 들어갔다) 단위 0.1m
import json, os, sys
import numpy as np
SRC, DST = sys.argv[1], sys.argv[2]
E = lambda k, v: float(os.environ.get(k, v))
F, MIN, YT0, YT1 = E('F', 0.35), E('MIN', 0.035), E('YT0', 7.25), E('YT1', 7.55)
M = json.load(open(SRC)); d = {m['name']: m for m in M['meshes']}
h = d['hair']; P = np.array(h['pos']); eye_z = np.array(d['eyes']['pos'])[:, 2].max()
B = np.array(d['body']['pos']); B = B[(B[:, 1] > 6.2) & (B[:, 2] > 0.2)]
FR = np.vstack([B, np.array(d['brows']['pos'])])
gx = np.arange(-0.75, 0.751, 0.05); gy = np.arange(6.4, 7.81, 0.05); G = np.full((len(gy), len(gx)), np.nan)
for j, y in enumerate(gy):
    for i, x in enumerate(gx):
        s = FR[(np.abs(FR[:, 0] - x) < 0.06) & (np.abs(FR[:, 1] - y) < 0.06)]
        if len(s): G[j, i] = s[:, 2].max()
for i in range(len(gx)):                                   # 살이 없는 칸(정수리 위)은 그 줄의 마지막 값에서 계속 뒤로 기울게 채운다
    col = G[:, i]; ok = np.where(~np.isnan(col))[0]
    if len(ok) < 2: continue
    sl = min(0, (col[ok[-1]] - col[ok[-3]]) / 2) if len(ok) > 2 else 0
    for j in range(ok[-1] + 1, len(gy)): col[j] = col[j - 1] + sl
    col[:ok[0]] = col[ok[0]]
G = np.where(np.isnan(G), np.nanmin(G), G)
for _ in range(2):                                         # 고르게(3x3 평균 두 번)
    Gp = np.pad(G, 1, mode='edge'); G = sum(Gp[a:a + G.shape[0], b:b + G.shape[1]] for a in range(3) for b in range(3)) / 9
def fz(x, y):
    u = np.clip((x - gx[0]) / 0.05, 0, len(gx) - 1.001); v = np.clip((y - gy[0]) / 0.05, 0, len(gy) - 1.001); i, j = int(u), int(v); a, b = u - i, v - j
    return G[j, i] * (1 - a) * (1 - b) + G[j, i + 1] * a * (1 - b) + G[j + 1, i] * (1 - a) * b + G[j + 1, i + 1] * a * b
n = 0; mx = 0
for i, (x, y, z) in enumerate(P):
    w = np.clip((z - (eye_z - 0.45)) / 0.3, 0, 1) * np.clip((0.62 - abs(x)) / 0.22, 0, 1) * np.clip((YT1 - y) / (YT1 - YT0), 0, 1) * np.clip((y - 6.55) / 0.1, 0, 1)
    if w <= 0: continue
    w = w * w * (3 - 2 * w); g = z - fz(x, y)
    if g <= MIN: continue
    z2 = z - (g - max(MIN, g * F)) * w; P[i, 2] = z2; n += 1; mx = max(mx, z - z2)
h['pos'] = P.tolist(); json.dump(M, open(DST, 'w')); print('bangsin: moved', n, 'pts, max', round(float(mx), 3))
