# 미도리 볼살 채우기 2(2026-12-18, 미도리13 → 페이블 세션. 사용자 "볼살이 너무 패인 느낌인데 조금 채워서").
# python3 -I tools/midori_cheek2.py <들어갈.json> <나올.json> <메움 0~1> <볼록 (모델 단위 .1m, 예 .04 = 4mm)>
# 원인(잰 것): ① 광대 밑 앞옆볼(|x|>.3, y 6.2~6.4, z .6~1.0)이 머리 볼록 껍질보다 5~7mm 꺼져 있음
#   ② midori_cheek.py는 점만 옮기고 법선(n)을 그대로 둬서 빛이 똑같이 떨어졌음(사용자 "차이없음") → 여기서는 옮긴 뒤 법선을 다시 계산
# 방법: 머리 점의 볼록 껍질까지 깊이(꺼진 만큼)를 재서 그 비율(메움)만큼 법선 쪽으로 올리고, 볼 가운데는 가우스로 조금 더 볼록하게.
#   귀밑·턱(z<.35, y<6.02)과 입술·코(|x|<.28)는 건드리지 않음(첫 시안 "귀밑만 커짐"). 몸(body) pos·n만 바꿈(표정 morph는 차이값이라 그대로)
import sys, json, numpy as np
from scipy.spatial import ConvexHull
src, dst, fill, plump = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4])
LOCK = len(sys.argv) > 5 and sys.argv[5] == '1'   # 1 = 꺼진 곳만: 2mm보다 깊이 꺼진 자리만 올리고, 정면 얼굴 윤곽(높이별 너비) 밖으로는 못 나가게 막음(사용자 "얼굴을 크게 만드는 게 아니고 꺼진 곳에 살만")
IT = int(sys.argv[6]) if len(sys.argv) > 6 else 6   # 고르게 펴는 횟수(적을수록 꺼진 깊이를 그대로 메움)
ss = lambda e0, e1, v: (lambda t: t * t * (3 - 2 * t))(np.clip((v - e0) / (e1 - e0), 0, 1))
d = json.load(open(src))
m = next(x for x in d['meshes'] if x['name'] == 'body')
P = np.array(m['pos']); I = np.array(m['idx']).reshape(-1, 3); N = np.array(m['n']).reshape(-1, 3)
_, inv = np.unique(np.round(P, 4), axis=0, return_inverse=True); inv = inv.ravel(); nw = inv.max() + 1
def wnorm(P):
    fn = np.cross(P[I[:, 1]] - P[I[:, 0]], P[I[:, 2]] - P[I[:, 0]]); W = np.zeros((nw, 3))
    for k in range(3): np.add.at(W, inv[I[:, k]], fn)
    return (W / (np.linalg.norm(W, axis=1, keepdims=True) + 1e-12))[inv]
ax = np.abs(P[:, 0]); y = P[:, 1]; z = P[:, 2]
hd = (y > 5.85) & (y < 7.3)
H = ConvexHull(P[hd & ~((ax < .25) & (z > 1.0) & (y < 6.6))]); eq = H.equations
dep = np.clip(-(P @ eq[:, :3].T + eq[:, 3]).max(1), 0, None)
w = (ss(.015, .04, dep) if LOCK else 1) * ss(.28, .42, ax) * ss(.35, .62, z) * ss(6.02, 6.16, y) * (1 - ss(6.46, 6.58, y)) * hd * (dep < .12)
disp = w * (fill * dep + plump * np.exp(-(((ax - .50) / .17) ** 2 + ((y - 6.30) / .17) ** 2 + ((z - .85) / .30) ** 2)))
# 올리는 양을 이웃끼리 고르게(울퉁불퉁 방지)
E2 = np.r_[inv[I[:, [0, 1]]], inv[I[:, [1, 2]]], inv[I[:, [2, 0]]]]
dw = np.zeros(nw); np.maximum.at(dw, inv, disp); cnt = np.zeros(nw); np.add.at(cnt, E2[:, 0], 1); np.add.at(cnt, E2[:, 1], 1)
for _ in range(IT):
    s = np.zeros(nw); np.add.at(s, E2[:, 0], dw[E2[:, 1]]); np.add.at(s, E2[:, 1], dw[E2[:, 0]])
    dw = .5 * dw + .5 * s / np.maximum(cnt, 1)
ww = np.zeros(nw); np.maximum.at(ww, inv, w); dw *= (ww > 0)
disp = dw[inv]
P2 = P + wnorm(P) * disp[:, None]
if LOCK:   # 높이별 원래 윤곽 너비를 넘지 않게
    yb = np.arange(5.9, 6.7, .02); ow = np.array([ax[hd & (np.abs(y - t) < .03)].max() for t in yb])
    lim = np.interp(y, yb, ow); over = hd & (np.abs(P2[:, 0]) > lim) & (disp > 0)
    P2[over, 0] = np.sign(P2[over, 0]) * np.maximum(lim[over], ax[over])
mv = np.zeros(nw, bool); mv[inv[disp > 1e-5]] = True
near = mv.copy(); near[E2[mv[E2[:, 1]], 0]] = True; near[E2[mv[E2[:, 0]], 1]] = True
N2 = N.copy(); nn = wnorm(P2); N2[near[inv]] = nn[near[inv]]
m['pos'] = np.round(P2, 5).tolist(); m['n'] = np.round(N2, 4).ravel().tolist()
hb = (y > 6.0) & (y < 6.6)
print('정면 얼굴 너비(반쪽) 전 %.4f 후 %.4f' % (ax[hb].max(), np.abs(P2[hb, 0]).max()), '· 높이별 너비 늘어남 최대 %.1fmm' % (100 * max(np.abs(P2[hb & (np.abs(y - yy) < .03), 0]).max() - ax[hb & (np.abs(y - yy) < .03)].max() for yy in np.arange(6.03, 6.6, .03))))
print('옮긴 점', int((disp > 1e-5).sum()), '가장 크게 %.1fmm' % (disp.max() * 100), '평균 %.1fmm' % (disp[disp > 1e-5].mean() * 100))
json.dump(d, open(dst, 'w'), separators=(',', ':'))
