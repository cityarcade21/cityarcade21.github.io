# 얼굴 윤곽을 달걀형으로 좁힌다 (2026-12-11 사용자: "너무 넓적함" → "볼이 패이지 않게 다시"). 눈·코·입은 그대로
# face_narrow.py는 바깥을 같은 비율로 눌러서 많이 좁히면 볼이 패고 귀가 머리에 묻혔다. 여기서는
#   ① 높이마다 얼굴 앞면의 폭 w(y)를 재고 ② 목표 폭 wt(y) = min(w×(1-s), 달걀형 곡선)을 정해 ③ 이목구비 구역 x0(y) 바깥만 w→wt로 부드럽게 옮긴다.
#   윤곽보다 바깥(귀·옆머리)은 눌러 넣지 않고 윤곽이 들어간 만큼만 같이 옮긴다(귀 모양 유지).
# python3 face_oval.py <기본 몸 폴더> <출력폴더> <s 좁히는 정도 0~0.2> [턱 뾰족함 p=2.2: 작을수록 갸름] [광대 더 들이기 c=0: 광대 높이(7.3) 둘레만 폭을 c만큼 더 줄임] [광대 앞뒤 cz=0: 눈 아래 볼 위쪽(높이 7.22, 옆 0.55)을 뒤로 cz만큼 밀어 넣음] [범위=0.14]
import json, os, sys
import numpy as np
D, OUT = sys.argv[1:3]; S = float(sys.argv[3]); PW = float(sys.argv[4]) if len(sys.argv) > 4 else 2.2; CB = float(sys.argv[5]) if len(sys.argv) > 5 else 0.0
CZ = float(sys.argv[6]) if len(sys.argv) > 6 else 0.0; CZW = float(sys.argv[7]) if len(sys.argv) > 7 else 0.14   # 광대 앞으로 나온 것 줄이기: 깊이, 범위
EAR = float(os.environ.get('EAR', 1))   # 귀를 머리 쪽으로 붙이기: 윤곽 밖으로 나온 만큼에 곱함(1 = 그대로, 0.55 = 붙임)
os.makedirs(OUT, exist_ok=True); M = json.load(open(D + '/base.json'))
ss = lambda t: np.clip(t, 0, 1) ** 2 * (3 - 2 * np.clip(t, 0, 1))
B = np.array(next(m for m in M['meshes'] if m['name'] == 'body')['pos'], float)
ys = np.arange(6.2, 8.61, 0.05); w = np.array([np.abs(B[(np.abs(B[:, 1] - y) < 0.05) & (B[:, 2] > 0.6), 0]).max(initial=0.3) for y in ys])
w = np.convolve(np.pad(w, 2, mode='edge'), np.ones(5) / 5, 'valid')
YC, YB = 7.6, 6.52; wc = np.interp(YC, ys, w) * (1 - S)                                   # 광대 높이의 목표 폭, 턱끝 높이
oval = wc * np.sqrt(np.clip(1 - np.clip((YC - ys) / (YC - YB), 0, 1) ** PW, 0.02, 1))
wt = np.minimum(w * (1 - S), np.where(ys < YC, oval, 9)); wt = np.convolve(np.pad(wt, 2, mode='edge'), np.ones(5) / 5, 'valid')
wt = wt * (1 - CB * np.exp(-((ys - 7.3) / 0.28) ** 2))
fade = ss((ys - 6.45) / 0.2); wt = w + (wt - w) * fade                                     # 목 아래는 안 건드림
j = ss((7.45 - ys) / 0.5); x0 = 0.56 + (0.36 - 0.56) * j; x0 = np.minimum(x0, wt - 0.1); x0 = np.minimum(x0, np.where(ys < 6.75, 0.2, 9))
for m in M['meshes']:
    P = np.array(m['pos'], float); y = P[:, 1]; ax = np.abs(P[:, 0]); ok = (y > 6.2) & (y < 8.6)
    W_, T_, X_ = np.interp(y, ys, w), np.interp(y, ys, wt), np.interp(y, ys, x0)
    u = np.clip((ax - X_) / np.maximum(W_ - X_, 1e-3), 0, 1); r = np.clip((T_ - X_) / np.maximum(W_ - X_, 1e-3), 0.5, 1)
    nx = X_ + (W_ - X_) * (u - (1 - r) * u * u) + np.clip(ax - W_, 0, None) * (1 - (1 - EAR) * (ss((y - 6.95) / 0.1) * ss((7.95 - y) / 0.12) * ss((0.75 - P[:, 2]) / 0.15) * ss((ax - W_ - 0.04) / 0.08) if m['name'] == 'body' else 0))                 # 경계에서 기울기 1로 시작(꺾이지 않음), 윤곽 밖은 그대로 따라옴
    if CZ and m['name'] == 'body':   # 광대 앞면을 뒤로(눈·코·입 자리는 범위 밖). 좁히기 전 자리로 잰다
        P[:, 2] -= CZ * np.exp(-((y - 7.22) / CZW) ** 2 - ((ax - 0.55) / CZW) ** 2) * ss((P[:, 2] - 0.45) / 0.3)
    nx = np.where(ok & (ax > X_), nx, ax); P[:, 0] = np.sign(P[:, 0]) * nx; m['pos'] = np.round(P, 4).tolist()
    if m['name'] != 'body': m.pop('n', None)   # 몸의 저장된 면 방향은 둔다(지우면 목에 세로 줄이 생김)
json.dump(M, open(OUT + '/base.json', 'w'), separators=(',', ':'))
for f in os.listdir(D):
    if f.endswith(('.jpg', '.png')) and not os.path.lexists(OUT + '/' + f): os.symlink(os.path.realpath(D + '/' + f), OUT + '/' + f)
print('oval', S, PW, 'cheek', round(float(np.interp(YC, ys, w)), 3), '->', round(float(wc), 3))
