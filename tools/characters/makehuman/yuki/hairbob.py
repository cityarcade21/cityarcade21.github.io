# 옆머리·뒷머리 윤곽을 매끈한 단발 선으로 다시 잡기 (2026-12-05, hairsmooth.py 대신)
# python3 hairbob.py 입력.json 출력.json   (입력은 hairslim을 하지 않은 원래 머리여야 한다: make_yuki.sh가 그렇게 만든다)
# 왜: hairslim.py는 머리를 "가까운 살 쪽으로" 당겨서, 귀 높이에서는 귀를 따라 불룩하고 턱 아래에서는 목을 따라 갑자기 좁아졌다(정면에서 꺾여 보임).
#     이웃 평균으로 펴는 평활(hairsmooth.py)은 머리 전체를 줄여 귀가 나오거나, 살 밖으로 미는 단계에서 다시 불룩해졌다
# 방법: 높이마다 지금 머리의 바깥 윤곽(옆 반폭 W, 뒤쪽 끝 Z)을 재고, 목표 윤곽(아래 표: 귀를 덮는 폭으로 곧게 내려와 턱 아래에서 안으로 말림)과의
#       비율만큼 그 높이의 머리 점을 옆(x)·뒤(z)로 늘리거나 줄인다. 안쪽 겹도 같은 비율로 따라가므로 겹 사이가 유지된다. 앞머리(얼굴 앞)는 그대로.
#       끝으로 살(귀 포함) 밖 MIN까지 밀어낸다. 그림 좌표·뼈대 무게는 그대로. 단위 0.1m
import json, os, sys
import numpy as np
SRC, DST = sys.argv[1], sys.argv[2]
E = lambda k, v: float(os.environ.get(k, v))
Y_TOP = E('Y_TOP', 7.15)      # 이 높이 아래부터 서서히 적용
MIN = E('MIN', 0.04)          # 살에서 최소 거리
WMAX = E('W', 0.82)           # 귀 높이의 옆 반폭(귀 0.80 + 조금. 살 밖 MIN 밀기가 귀를 마저 덮는다)
BACK = E('BACK', 0.47)        # 뒤통수 아래쪽이 뒤로 나오는 정도(원래 머리는 0.57로 불룩하다)
CURL = E('CURL', 1.0)         # 턱 아래에서 안으로 말리는 정도(1 = 표 그대로, 0 = 말리지 않음)
# 목표 윤곽: 높이, 옆 반폭, 뒤쪽 끝 z. 맨 위 줄은 좁히기 전 원래 머리(hairslim 안 한 것)의 값과 같아야 위쪽과 매끈하게 이어진다
T = np.array([[7.15, 0.755, -0.415], [7.0, 0.78, -0.43], [6.8, 0.805, -0.445], [6.6, WMAX, -0.455], [6.2, WMAX, -BACK], [6.1, WMAX - 0.01, -BACK],
              [6.0, WMAX - 0.03, -BACK + 0.01], [5.9, WMAX - 0.07, -BACK + 0.03], [5.8, WMAX - 0.13, -BACK + 0.07], [5.7, WMAX - 0.20, -BACK + 0.13], [5.55, WMAX - 0.30, -BACK + 0.25]])
if os.environ.get('SHAPE') == 'round':   # 전체적으로 동그란 단발(2026-12-05 사용자가 보낸 옆모습 사진): 뒤통수가 볼록하고 목덜미로 갈수록 안으로, 옆도 둥글게
    T = np.array([[7.15, 0.755, -0.415], [7.0, 0.79, -0.47], [6.8, 0.83, -0.52], [6.6, 0.85, -0.53], [6.4, 0.84, -0.50], [6.2, 0.80, -0.43],
                  [6.0, 0.72, -0.33], [5.85, 0.62, -0.23], [5.7, 0.50, -0.14], [5.55, 0.40, -0.08]])
NAPE = E('NAPE', 0)            # 뒤통수 아래 끝선을 목 쪽으로 더 둥글게 마는 양(2026-12-05 38차 시안, 0 = 예전과 같음): 높이 6.1 아래에서 끝으로 갈수록 뒤쪽 끝을 안으로
T[:, 2] += NAPE * np.clip((6.1 - T[:, 0]) / 0.35, 0, None) ** 2
lo = T[:, 0] < 6.2
T[lo, 1] = WMAX - (WMAX - T[lo, 1]) * CURL; T[lo, 2] = -BACK + (T[lo, 2] + BACK) * CURL
T = T[::-1]
Wt = lambda y: np.interp(y, T[:, 0], T[:, 1]); Zt = lambda y: np.interp(y, T[:, 0], T[:, 2])

M = json.load(open(SRC)); d = {m['name']: m for m in M['meshes']}
h = d['hair']; P = np.array(h['pos']); eyes = np.array(d['eyes']['pos']); eye_z = eyes[:, 2].max()
B = np.array(d['body']['pos']); BI = np.array(d['body']['idx']).reshape(-1, 3)
N = np.zeros_like(B); fn = np.cross(B[BI[:, 1]] - B[BI[:, 0]], B[BI[:, 2]] - B[BI[:, 0]])
for j in range(3): np.add.at(N, BI[:, j], fn)
N /= np.linalg.norm(N, axis=1, keepdims=True) + 1e-9
sel = B[:, 1] > 5.3; BP, BN = B[sel], N[sel]
ZC = 0.35                                              # 머리 가운데 축(앞뒤)
ys = np.arange(P[:, 1].min(), Y_TOP + 0.3, 0.05)
def env(fn_):                                          # 높이별 지금 윤곽(위아래 0.14 안의 점)
    out = []
    for y in ys:
        s = P[np.abs(P[:, 1] - y) < 0.14]; out.append(fn_(s) if len(s) > 2 else np.nan)   # 점 줄 사이가 0.1쯤 벌어진 곳이 있어 넉넉히 본다(좁게 보면 윤곽이 톱니가 된다)
    out = np.array(out); ok = ~np.isnan(out); return np.interp(ys, ys[ok], out[ok])
Wc = env(lambda s: np.abs(s[:, 0]).max()); Zc = env(lambda s: s[:, 2].min())
sm = lambda a: np.convolve(np.pad(a, 2, mode='edge'), np.ones(5) / 5, mode='valid')   # 윤곽을 위아래로 조금 고르게(한 줄만 튀는 값 때문에 접히지 않게)
Wc, Zc = sm(Wc), sm(Zc)
P2 = P.copy()
for i, (x, y, z) in enumerate(P):
    wy = np.clip((Y_TOP - y) / 0.2, 0, 1); wy = wy * wy * (3 - 2 * wy)
    if wy == 0: continue
    fx = np.clip(Wt(y) / np.interp(y, ys, Wc), 0.7, 1.2); fz = np.clip((ZC - Zt(y)) / max(0.05, ZC - np.interp(y, ys, Zc)), E('FZMIN', 0.7), 1.2)   # 맨 아래 말린 끝처럼 점이 드문 곳에서 비율이 튀지 않게
    front = np.clip((z - (eye_z - 0.25)) / 0.2, 0, 1) * np.clip((0.55 - abs(x)) / 0.12, 0, 1)   # 앞머리 쪽(얼굴 앞, 가운데)은 그대로
    w = wy * (1 - front)
    x2 = x * (1 + (fx - 1) * w)
    z2 = ZC + (z - ZC) * (1 + (fz - 1) * w) if z < ZC else z
    P2[i] = [x2, y, z2]
# 살(귀 포함) 밖으로
moved = 0
for i in range(len(P2)):
    if P2[i, 1] > Y_TOP + 0.2: continue
    dd = np.sum((BP - P2[i]) ** 2, 1)
    for j in np.argsort(dd)[:4]:
        s = np.dot(P2[i] - BP[j], BN[j])
        if s < MIN: P2[i] += (MIN - s) * BN[j]; moved += 1
h['pos'] = P2.tolist(); json.dump(M, open(DST, 'w'))
try: print('hairbob: side half-width', [round(float(v), 2) for v in Wc[::4]], '->', [round(float(Wt(y)), 2) for y in ys[::4]], '| pushed out of skin', moved)
except BrokenPipeError: pass
