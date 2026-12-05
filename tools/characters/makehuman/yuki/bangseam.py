# 앞머리 조각과 옆머리 사이 "턱진 선" 없애기 (2026-12-05, 어려운 일 2 세션. 시안용: final.sh에서 SEAM=1일 때만 돈다)
# python3 bangseam.py 입력.json 출력.json   (입력은 final.sh의 마지막 단계까지 끝난 모델)
# 왜 선이 보였나: 머리는 조각 여러 개고, 앞머리는 따로 떨어진 조각(정수리 앞~앞머리, 점 2,500개쯤)이 옆머리 조각 위에 얹혀 있다.
#   그 조각의 바깥 가장자리가 옆머리 겉면에서 떠 있고(눈 높이에서 0.05~0.12 = 5~12mm, 드리우기 SIDE_DROP으로 늘린 자리는 면이 구겨져 방향까지 뒤집힘)
#   조각끼리는 빛 방향(법선)이 이어지지 않아, 비스듬히 보면 가장자리가 그늘진 모서리로 보였다.
# 방법: ① 앞머리 조각의 바깥 가장자리 둘레(R 안)를 옆머리 겉면에 붙인다(겉면에서 EPS만 띄움). 가장자리에서 멀어질수록 서서히 원래 자리로.
#       ② 옮긴 양을 이웃끼리 고르게 한다(SM번).  ③ FADE > 0이면 가장자리 끝 FADE 폭을 서서히 투명하게(밑에 옆머리가 있는 곳만. 없는 곳은 살이 비치므로 그대로)
# 단위는 모델 그대로(0.1m). numpy와 PIL만 쓴다.
import json, os, sys
import numpy as np
SRC, DST = sys.argv[1], sys.argv[2]
E = lambda k, v: float(os.environ.get(k, v))
R = E('SEAM_R', 0.2)        # 가장자리에서 이 거리까지 서서히 붙인다
EPS = E('SEAM_EPS', 0.012)  # 옆머리 겉면에서 띄우는 거리
NEAR = E('SEAM_NEAR', 0.2)  # 가장자리 점이 옆머리에서 이보다 멀면(이마 위 가닥 끝) 건드리지 않는다
SM = int(E('SEAM_SM', 3))   # 고르게 펴는 횟수
FADE = E('SEAM_FADE', 0.05) # 가장자리 투명 띠 폭(0이면 투명하게 하지 않음)
M = json.load(open(SRC)); d = {m['name']: m for m in M['meshes']}
h = d['hair']; P = np.array(h['pos'], float); I = np.array(h['idx']).reshape(-1, 3)

# 조각 나누기(점을 함께 쓰는 면끼리 한 조각)
par = list(range(len(P)))
def find(a):
    while par[a] != a: par[a] = par[par[a]]; a = par[a]
    return a
for a, b, c in I: par[find(b)] = find(a); par[find(c)] = find(a)
comp = np.array([find(i) for i in range(len(P))]); ids, cnt = np.unique(comp, return_counts=True)
main = ids[np.argmax(cnt)]                                   # 가장 큰 조각 = 옆·뒷머리
eye = np.array(d['eyes']['pos']); eye_y, eye_z = eye[:, 1].mean(), eye[:, 2].max()
cand = [(c, n) for c, n in zip(ids, cnt) if c != main and np.abs(P[comp == c][:, 0]).max() > 0.3 and P[comp == c][:, 1].min() < eye_y + 0.2]
fr = max(cand, key=lambda t: t[1])[0]                        # 얼굴 앞까지 내려오는 넓은 조각 = 앞머리
Fv = np.where(comp == fr)[0]; FI = I[comp[I[:, 0]] == fr]; MI = I[comp[I[:, 0]] == main]

def closest_on_tris(p, A, B, C):
    """점 p에서 삼각형들(A,B,C)까지 가장 가까운 점(Ericson)"""
    ab, ac, ap = B - A, C - A, p - A
    d1 = (ab * ap).sum(1); d2 = (ac * ap).sum(1)
    bp = p - B; d3 = (ab * bp).sum(1); d4 = (ac * bp).sum(1)
    cp = p - C; d5 = (ab * cp).sum(1); d6 = (ac * cp).sum(1)
    vc = d1 * d4 - d3 * d2; vb = d5 * d2 - d1 * d6; va = d3 * d6 - d5 * d4
    den = np.where(np.abs(va + vb + vc) < 1e-12, 1e-12, va + vb + vc); v = vb / den; w = vc / den
    Q = A + ab * v[:, None] + ac * w[:, None]; inside = np.ones(len(A), bool)
    def put(m, q): Q[m] = q[m]; inside[m] = False
    s = (d4 - d3) / np.where(np.abs((d4 - d3) + (d5 - d6)) < 1e-12, 1e-12, (d4 - d3) + (d5 - d6))
    put((va <= 0) & (d4 - d3 >= 0) & (d5 - d6 >= 0), B + (C - B) * s[:, None])
    s = d2 / np.where(np.abs(d2 - d6) < 1e-12, 1e-12, d2 - d6); put((vb <= 0) & (d2 >= 0) & (d6 <= 0), A + ac * s[:, None])
    s = d1 / np.where(np.abs(d1 - d3) < 1e-12, 1e-12, d1 - d3); put((vc <= 0) & (d1 >= 0) & (d3 <= 0), A + ab * s[:, None])
    put((d6 >= 0) & (d5 <= d6), C); put((d3 >= 0) & (d4 <= d3), B); put((d1 <= 0) & (d2 <= 0), A)
    return Q, inside
MA, MB, MC = P[MI[:, 0]], P[MI[:, 1]], P[MI[:, 2]]
MN = np.cross(MB - MA, MC - MA); MN /= np.maximum(np.linalg.norm(MN, axis=1, keepdims=True), 1e-12); Mc = (MA + MB + MC) / 3
def on_main(p):
    """옆머리 겉면에서 p와 가장 가까운 점, 그 면의 바깥 방향, 거리, 면 안쪽에 떨어졌는지(밑에 머리가 있는지)"""
    k = np.where(((Mc - p) ** 2).sum(1) < 0.35 ** 2)[0]
    if not len(k): return None
    Q, ins = closest_on_tris(p, MA[k], MB[k], MC[k]); dd = ((Q - p) ** 2).sum(1); j = dd.argmin()
    return Q[j], MN[k[j]], dd[j] ** 0.5, bool(ins[j])

# 앞머리 조각의 가장자리(면 하나만 쓰는 변) 가운데 옆머리 위에 얹힌 것 = 턱이 지는 가장자리
ed = {}
for f in FI:
    for a, b in ((f[0], f[1]), (f[1], f[2]), (f[2], f[0])): ed[(min(a, b), max(a, b))] = ed.get((min(a, b), max(a, b)), 0) + 1
bnd = np.unique([v for e, n in ed.items() if n == 1 for v in e])
hit = {v: on_main(P[v]) for v in bnd}
YTOP = eye_y + E('SEAM_YTOP', 0.6)
below = lambda v: P[v, 1] > YTOP and (P[v] - hit[v][0]) @ hit[v][1] < -0.004   # 옆머리 겉면 밑에 들어가 있는 가장자리(정수리 쪽)는 안 보이므로 건드리지 않는다(끌어 올리면 겉으로 삐져나온다)
seam = np.array([v for v in bnd if hit[v] is not None and hit[v][2] < NEAR and not below(v) and (abs(P[v, 0]) > 0.25 or P[v, 1] > eye_y + 0.75)])
# 가장자리까지의 거리 → 붙이는 정도(가장자리 1, R에서 0)
dist = np.array([np.sqrt(((P[seam] - P[v]) ** 2).sum(1)).min() for v in Fv])
w = np.clip(1 - dist / R, 0, 1); w = w * w * (3 - 2 * w)
w = w * np.clip((eye_y + E('SEAM_YCAP', 9) - P[Fv, 1]) / 0.12, 0, 1)   # SEAM_YCAP(눈 위 높이)을 주면 그 위(정수리)는 건드리지 않는다
P2 = P.copy(); under = {}; n = 0; mx = 0; keep = set()
MB_ = np.unique([v for e, c_ in __import__('collections').Counter(tuple(sorted((f[i], f[(i + 1) % 3]))) for f in MI for i in range(3)).items() if c_ == 1 for v in e]); UM = E('SEAM_UM', 0.07)   # 옆머리 조각의 가장자리 점
for v, wv in zip(Fv, w):
    if wv <= 0: continue
    r = on_main(P[v])
    if r is None: continue
    q, nn, dd, ins = r; under[v] = ins and ((P[MB_] - q) ** 2).sum(1).min() > UM ** 2   # 밑에 옆머리가 넉넉히(가장자리에서 UM 넘게 안쪽) 있는가
    if P[v, 1] > YTOP and (P[v] - q) @ nn < -0.004: keep.add(v); continue   # 정수리 쪽에서 겉면 밑에 있던 점은 그대로
    t = q + nn * EPS                                         # 겉면 바로 위
    wv = wv * np.clip(1.6 - dd / NEAR * 1.6, 0, 1)           # 옆머리에서 먼 점(이마 쪽)은 덜 당긴다
    if not ins and P[v, 1] > YTOP: wv = wv * np.clip(1 - dd / 0.04, 0, 1)   # 정수리에서 밑에 옆머리가 없는 점(옆머리 조각의 구멍 위)은 당기지 않는다: 구멍 가장자리로 끌려가 삐져나온다
    P2[v] = P[v] + (t - P[v]) * wv; n += 1; mx = max(mx, np.linalg.norm(P2[v] - P[v]))
# 옮긴 양을 이웃끼리 고르게(자리 자체를 평균하면 가닥 끝이 짧아지고 뾰족한 끝이 뭉개진다 → 옮긴 양만 평균해서 모양은 그대로 둔다)
nb = {}
for a, b in ed: nb.setdefault(a, set()).add(b); nb.setdefault(b, set()).add(a)
wd = dict(zip(Fv.tolist(), w.tolist()))
for _ in range(SM):
    Dp = P2 - P; Q = P2.copy()
    for v in Fv:
        if wd[v] <= 0.02 or v in keep: continue
        Q[v] = P[v] + Dp[v] + (Dp[list(nb[v])].mean(0) - Dp[v]) * 0.5
    P2 = Q
bset = set(bnd.tolist())
bn = {}                                                      # 가장자리 점의 가장자리 이웃
for (a_, b_), c_ in ed.items():
    if c_ == 1: bn.setdefault(a_, []).append(b_); bn.setdefault(b_, []).append(a_)
sset0 = set(seam.tolist()); smb = set()                      # 옆머리 위에 얹힌 가장자리 가운데 곧게 이어지는 점만 가장자리를 따라 고르게 한다(꺾이는 점 = 가닥 끝은 그대로)
for v in seam:
    if len(bn.get(v, [])) != 2 or not all(u in sset0 for u in bn[v]): continue
    e1, e2 = P[bn[v][0]] - P[v], P[bn[v][1]] - P[v]
    if e1 @ e2 / (np.linalg.norm(e1) * np.linalg.norm(e2) + 1e-12) < -0.5: smb.add(v)   # 두 변 사이 각이 120도보다 클 때만
for _ in range(int(E('SEAM_SM2', 3))):   # 가장자리가 아닌 안쪽 점은 자리도 고르게(늘린 옆 가닥 면은 구겨져서 뒤집힌 면이 어두운 줄로 보인다). 가닥 끝(가장자리가 꺾이는 점)과 살 위의 가장자리는 그대로라 가닥 끝 모양·길이는 안 바뀐다
    Q = P2.copy()
    for v in Fv:
        if wd[v] <= 0.02 or v in keep or (v in bset and v not in smb): continue
        ns = bn[v] if v in bset else list(nb[v])
        Q[v] = P2[v] + (P2[ns].mean(0) - P2[v]) * 0.5 * min(1, wd[v] * 2)
    P2 = Q
for _ in range(1):
    for v in Fv:                                             # 고르다가 옆머리 속으로 들어간 점은 다시 겉면 위로
        if wd[v] <= 0.5 or v in keep: continue
        r = on_main(P2[v])
        if r is None: continue
        q, nn, dd, ins = r
        if ins and (P2[v] - q) @ nn < EPS * 0.8: P2[v] = P2[v] + nn * (EPS - (P2[v] - q) @ nn) * min(1, (wd[v] - 0.5) * 4)
print('bangseam: fringe verts', len(Fv), 'seam edge verts', len(seam), 'moved', n, 'max', round(float(mx), 3))
h['pos'] = P2.tolist()

COL = E('SEAM_COL', 1)      # 가장자리 둘레 그림을 옆머리 결·밝기로 다시 칠하는 정도(0이면 안 칠함)
RC = E('SEAM_RC', 0.3)      # 다시 칠하는 폭(가장자리에서 이 거리까지 서서히)
YC = eye_y + E('SEAM_YC', 0.4)   # 이 높이 아래(길게 늘린 옆 가닥)만 다시 칠한다
if FADE > 0 or COL > 0:
    # 드리운 옆 가닥(SIDE_DROP)은 머리 그림의 아주 좁은 칸(세로 70픽셀쯤)을 길게 늘려 써서 결이 없고 어두운 판처럼 보였다.
    # 그 자리의 실제 위치에서 옆머리가 쓰는 그림 자리를 구해(옆머리 위는 가장 가까운 겉면 점, 옆머리 밖은 둘레 점들로 맞춘 평면 식) 색을 옮겨 칠한다(색만. 윤기 그림(노멀맵)은 그 자리에도 결이 있어 그대로 둔다).
    # 투명도(가닥 모양)는 그대로 둔다. FADE: 가장자리 끝을 서서히 투명하게(밑에 옆머리가 있는 점에서만. 없는 곳은 살이 비치므로 그대로)
    from PIL import Image
    UV = np.array(h['uv']); sd = os.path.dirname(SRC) or '.'; dd_ = os.path.dirname(DST) or '.'; suf = os.environ.get('SEAM_SUF', '_s')
    tex = Image.open(os.path.join(sd, h['tex'])).convert('RGBA'); W, H = tex.size; arr = np.array(tex).astype(float); src = arr.copy()
    Mv = np.unique(MI); sset = set(seam.tolist())
    KU, KV = E('SEAM_KU', 0.49), E('SEAM_KV', 0.232)         # 옆머리 그림의 촘촘함(길이 1에 그림 폭·높이의 얼마를 쓰는지. 옆머리 앞 가장자리 둘레에서 잰 값)
    def main_uv(p):
        """위치 p에 해당하는 옆머리 그림 자리"""
        k = np.where(((Mc - p) ** 2).sum(1) < 0.35 ** 2)[0]
        if not len(k): return None
        Q, ins = closest_on_tris(p, MA[k], MB[k], MC[k]); dd = ((Q - p) ** 2).sum(1); j = dd.argmin(); f = MI[k[j]]
        T = np.array([P[f[1]] - P[f[0]], P[f[2]] - P[f[0]]]).T; l, *_ = np.linalg.lstsq(T, Q[j] - P[f[0]], rcond=None)
        uq = UV[f[0]] + (UV[f[1]] - UV[f[0]]) * l[0] + (UV[f[2]] - UV[f[0]]) * l[1]
        if ins[j]: return uq
        # 옆머리 밖(관자놀이 위): 옆머리 앞 가장자리가 그림의 왼쪽 끝이라 그 너머는 빈칸이다. 결이 세로라서 가장자리에서 거울처럼 접어 안쪽 그림을 쓴다
        e = p - Q[j]; return uq + [np.hypot(e[0], e[2]) * KU, e[1] * KV]
    dv = dict(zip(Fv.tolist(), dist.tolist())); av = {}; cv = {}; tv = {}
    for v in Fv:
        c = np.clip(1.5 - 1.5 * dv[v] / RC, 0, 1) * np.clip((YC - P2[v, 1]) / 0.15, 0, 1); cv[v] = COL * c * c * (3 - 2 * c) if COL > 0 else 0
        a = np.clip(dv[v] / FADE, 0, 1) if FADE > 0 else 1.0
        av[v] = a if under.get(v, False) else 1.0
    need = set(np.unique([f for f in FI if max(cv[f[0]], cv[f[1]], cv[f[2]]) > 0]).tolist())   # 칠하는 면의 점은 모두(칠하는 정도가 0인 점도) 옆머리 그림 자리를 구한다
    for v in need:
        tv[v] = main_uv(P2[v])
        if tv[v] is None: tv[v] = UV[v]; cv[v] = 0
    def samp(img, uv):                                       # 그림에서 색 읽기(가까운 칸 4개 섞기)
        x = np.clip(uv[..., 0] * W - .5, 0, W - 1.001); y = np.clip((1 - uv[..., 1]) * H - .5, 0, H - 1.001); i, j = x.astype(int), y.astype(int); a, b = (x - i)[..., None], (y - j)[..., None]
        return img[j, i] * (1 - a) * (1 - b) + img[j, i + 1] * a * (1 - b) + img[j + 1, i] * (1 - a) * b + img[j + 1, i + 1] * a * b
    mul = np.ones((H, W)); cw = np.zeros((H, W)); cn = np.zeros((H, W)); cacc = np.zeros((H, W, 3))
    for f in FI:
        fa = min(av[f[0]], av[f[1]], av[f[2]]) < 1; fc = max(cv[f[0]], cv[f[1]], cv[f[2]]) > 0
        if not (fa or fc): continue
        t = UV[f] * [W, H]; t[:, 1] = H - t[:, 1]
        x0, y0 = np.floor(t.min(0)).astype(int) - 1; x1, y1 = np.ceil(t.max(0)).astype(int) + 1
        xs, ys = np.meshgrid(np.arange(x0, x1 + 1) + .5, np.arange(y0, y1 + 1) + .5)
        a, b, c = t; den = (b[1] - c[1]) * (a[0] - c[0]) + (c[0] - b[0]) * (a[1] - c[1])
        if abs(den) < 1e-9: continue
        l1 = ((b[1] - c[1]) * (xs - c[0]) + (c[0] - b[0]) * (ys - c[1])) / den
        l2 = ((c[1] - a[1]) * (xs - c[0]) + (a[0] - c[0]) * (ys - c[1])) / den; l3 = 1 - l1 - l2
        ins = (l1 >= -0.02) & (l2 >= -0.02) & (l3 >= -0.02)
        yy = np.clip(np.arange(y0, y1 + 1), 0, H - 1); xx = np.clip(np.arange(x0, x1 + 1), 0, W - 1); ix = np.ix_(yy, xx)
        if fa:
            pa = np.clip(l1 * av[f[0]] + l2 * av[f[1]] + l3 * av[f[2]], 0, 1); m_ = mul[ix]; m_[ins] = np.minimum(m_[ins], pa[ins]); mul[ix] = m_
        if fc:
            g = [tv[v] for v in f]; muv = l1[..., None] * g[0] + l2[..., None] * g[1] + l3[..., None] * g[2]
            wc = np.clip(l1 * cv[f[0]] + l2 * cv[f[1]] + l3 * cv[f[2]], 0, 1) * ins
            a_ = cacc[ix]; a_ += samp(src[..., :3], muv) * wc[..., None]; cacc[ix] = a_
            c_ = cw[ix]; c_ += wc; cw[ix] = c_; c_ = cn[ix]; c_ += ins; cn[ix] = c_
    k = cw > 1e-6; wmix = np.zeros((H, W)); n_ = np.maximum(cw, 1e-6)
    wmix[k] = np.minimum(1, cw[k] / np.maximum(1, cn[k]))   # 여러 면이 같은 칸을 쓰면(좌우가 같은 칸을 쓴다) 평균
    arr[..., :3] = arr[..., :3] * (1 - wmix[..., None]) + cacc / n_[..., None] * wmix[..., None]
    arr[..., 3] *= mul
    name = h['tex'].replace('.png', suf + '.png'); Image.fromarray(arr.clip(0, 255).astype(np.uint8), 'RGBA').save(os.path.join(dd_, name)); h['tex'] = name
    print('bangseam: repainted texels', int(k.sum()), 'faded', int((mul < 0.99).sum()), '->', name)
json.dump(M, open(DST, 'w'), separators=(',', ':'))
