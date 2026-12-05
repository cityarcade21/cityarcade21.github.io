# 티셔츠 밑단 정리 (2026-12-05, 사용자 선택 "티셔츠 밑단 정리": 오른쪽(-x) 앞 옆구리 밑단이 1.5cm쯤 삐죽 나와 있었다. 원본 티셔츠가 좌우 대칭이 아니다)
# python3 teehem.py 입력.json 출력.json   (가슴 손질 뒤에)
# 밑단 가까운 점(y < TOP, 위로 갈수록 서서히)마다, 반대쪽을 거울에 비춘 점들 가운데 같은 방향·높이의 반지름을 재어 그보다 바깥이면 그만큼 안으로 당긴다(양쪽 다 봄 = 좌우 중 안쪽 것에 맞춤)
import json, os, sys
import numpy as np
TOP = float(os.environ.get('HEM_TOP', 2.75)); ZC = float(os.environ.get('HEM_ZC', 0.35))   # ZC: 몸통 단면의 앞뒤 가운데
M = json.load(open(sys.argv[1])); m = [x for x in M['meshes'] if x['name'] == 'tee'][0]
P = np.array(m['pos'], float); k = np.where(P[:, 1] < TOP + 0.1)[0]
r = np.hypot(P[k, 0], P[k, 2] - ZC); a = np.arctan2(P[k, 0], P[k, 2] - ZC); y = P[k, 1]
rn = r.copy()
for i in range(len(k)):
    d = np.abs(np.angle(np.exp(1j * (a + a[i])))) * 1.1 + np.abs(y - y[i])      # 거울에 비춘 각도(-a)와의 거리 + 높이 차
    j = np.argsort(d)[:3]; rm = float(np.average(r[j], weights=1 / (d[j] + 0.02)))
    if r[i] > rm: rn[i] = rm
t = np.clip((TOP - y) / 0.3, 0, 1); t = t * t * (3 - 2 * t); s = (r + (rn - r) * t) / np.maximum(r, 1e-6)
P[k, 0] *= s; P[k, 2] = ZC + (P[k, 2] - ZC) * s
# 2) 밑단이 몸에서 뜬 틈 줄이기: 옆·뒤에서 2~3cm 떠서 밑단이 삐죽 벌어져 보였다. 같은 방향·높이의 몸 반지름 + GAP(1cm)보다 바깥이면 당긴다(밑단에서 GTOP까지 서서히 풀림)
GAP, GTOP = float(os.environ.get('HEM_GAP', 0.1)), float(os.environ.get('HEM_GTOP', 2.6))
B = np.array([x for x in M['meshes'] if x['name'] == 'body'][0]['pos'], float); B = B[(B[:, 1] > P[:, 1].min() - 0.15) & (B[:, 1] < GTOP + 0.1) & (np.abs(B[:, 0]) < 1.3)]
B = B[np.hypot(B[:, 0], B[:, 2] - ZC) < float(os.environ.get('HEM_RMAX', 1.05))]   # 팔·손 점은 뺀다(옆구리 밑단이 팔 반지름에 맞춰져 삐죽 남던 것)
rb = np.hypot(B[:, 0], B[:, 2] - ZC); ab = np.arctan2(B[:, 0], B[:, 2] - ZC); n2 = 0
r2 = np.hypot(P[k, 0], P[k, 2] - ZC); a2 = np.arctan2(P[k, 0], P[k, 2] - ZC)
for i in range(len(k)):
    if y[i] > GTOP: continue
    d = np.abs(np.angle(np.exp(1j * (ab - a2[i])))) * 1.1 + np.abs(B[:, 1] - y[i]); j = np.argsort(d)[:4]
    if d[j[0]] > 0.6: continue                                   # 가까운 몸 점이 없으면(옷 밑 몸 면이 지워진 곳) 그대로
    lim = float(np.median(rb[j])) + GAP; w = 1 - np.clip((y[i] - (GTOP - 0.3)) / 0.3, 0, 1)
    if r2[i] > lim: s2 = (r2[i] + (lim - r2[i]) * w) / r2[i]; P[k[i], 0] *= s2; P[k[i], 2] = ZC + (P[k[i], 2] - ZC) * s2; n2 += 1
print('teehem: gap-tightened', n2, 'pts')
print('teehem: moved', int((r - rn > 0.01).sum()), 'pts, max %.3f' % float((r - rn).max()))
m['pos'] = P.tolist(); m.pop('n', None); json.dump(M, open(sys.argv[2], 'w'), separators=(',', ':'))
