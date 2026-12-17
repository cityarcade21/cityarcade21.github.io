# 세리나(EMBER) 머리를 허리까지 늘이기 (2026-12-11, 직접 만듦): python3 hairlen_em.py 모델.json 출력.json
# 귀 아래(HL_Y0)부터 머리 끝까지를 아래로 늘여 끝이 HL_TARGET(허리)에 오게 한다. 늘어난 부분은 바깥으로 퍼지지 않고 곧게 떨어지도록
# 옆 퍼짐을 줄이고, 코트·몸 겉면(높이·둘레 각도마다 잰 반지름)보다 안으로 들어간 점은 바깥으로 밀어낸다.
# HL_WAVE > 0 이면 아래로 갈수록 커지는 잔물결(약간 곱슬)을 더한다.
import json, sys, os
import numpy as np
SRC, DST = sys.argv[1:3]
E = lambda k, d: float(os.environ.get(k, d))
Y0, TGT, WAVE, WF, GAP = E('HL_Y0', 6.5), E('HL_TARGET', 2.5), E('HL_WAVE', 0), E('HL_WFREQ', 2.2), E('HL_GAP', 0.05)
M = json.load(open(SRC)); mesh = {m['name']: m for m in M['meshes']}
h = mesh['hair']; P = np.array(h['pos'], float).reshape(-1, 3)
ymin = P[:, 1].min()
if abs(ymin - TGT) > 0.05:   # 늘이기(이미 허리보다 길면 허리까지 줄임)
    f = (Y0 - TGT) / (Y0 - ymin); lo = P[:, 1] < Y0; t = (Y0 - P[lo, 1]) / (Y0 - ymin)
    P[lo, 1] = Y0 - (Y0 - P[lo, 1]) * f
    P[lo, 0] *= 1 - 0.18 * t   # 늘어난 만큼 옆으로 더 퍼지지 않게 조금 모음
# 몸·코트 겉면 반지름 표: 높이 칸 × 둘레 각도 칸마다 가장 바깥 반지름
S = np.concatenate([np.array(mesh[n]['pos'], float).reshape(-1, 3) for n in ('body', 'coat', 'belt', 'necklace', 'epaulet') if n in mesh])
S = S[(S[:, 1] > TGT - 1) & (S[:, 1] < 7.2) & (np.abs(S[:, 0]) < 1.45)]   # 팔·어깨 끝은 빼고 몸통만(어깨 높이에서 옆으로 밀려 날개처럼 뻗던 것 막음)
YB = np.arange(TGT - 1, 7.25, 0.1); NA = 48
cz = np.array([np.median(S[np.abs(S[:, 1] - y) < 0.1, 2]) if (np.abs(S[:, 1] - y) < 0.1).any() else 0.2 for y in YB])
def polar(Q):
    c = np.interp(Q[:, 1], YB, cz); a = np.arctan2(Q[:, 0], Q[:, 2] - c); return c, a, np.hypot(Q[:, 0], Q[:, 2] - c)
c_, a_, r_ = polar(S); yi = np.clip(((S[:, 1] - YB[0]) / 0.1).round().astype(int), 0, len(YB) - 1); ai = ((a_ + np.pi) / (2 * np.pi) * NA).astype(int) % NA
R = np.zeros((len(YB), NA)); np.maximum.at(R, (yi, ai), r_)
for _ in range(2): R = np.maximum(R, np.maximum(np.roll(R, 1, 1), np.roll(R, -1, 1)))   # 칸 사이 빈틈 메우기
if WAVE > 0:   # 잔물결: 귀 아래부터 아래로 갈수록 커짐, 가닥마다 위상 다르게
    lo = P[:, 1] < Y0; d = (Y0 - P[lo, 1]); amp = WAVE * np.clip(d / 1.5, 0, 1)
    ph = np.arctan2(P[lo, 0], P[lo, 2]) * 3
    P[lo, 0] += amp * np.sin(d * WF * np.pi + ph); P[lo, 2] += amp * 0.6 * np.cos(d * WF * np.pi + ph)
c, a, r = polar(P); yi = np.clip(((P[:, 1] - YB[0]) / 0.1).round().astype(int), 0, len(YB) - 1); ai = ((a + np.pi) / (2 * np.pi) * NA).astype(int) % NA
need = np.minimum(R[yi, ai] + GAP, r + E('HL_MAXPUSH', 0.35)); m = (P[:, 1] < 6.3) & (r < need) & (np.abs(P[:, 0]) < 1.4)
P[m, 0] = np.sin(a[m]) * need[m]; P[m, 2] = c[m] + np.cos(a[m]) * need[m]
h['pos'] = np.round(P, 4).tolist()   # 점마다 [x, y, z] 묶음(보는 쪽 형식)
if 'n' in h: h.pop('n')   # 모양이 바뀌어 예전 법선은 버림(보는 쪽에서 다시 계산)
json.dump(M, open(DST, 'w'), separators=(',', ':'))
print('hair', len(P), 'y', round(float(ymin), 2), '->', round(float(P[:, 1].min()), 2), 'pushed', int(m.sum()))
