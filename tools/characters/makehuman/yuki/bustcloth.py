# 가슴을 "몸 위에 당겨 입힌 천"으로 다시 올리기 (2026-12-05, 어려운 일 2 세션. 48차 시안용: final.sh에는 아직 넣지 않았다)
# python3 bustcloth.py 입력.json 출력.json   (입력: teefine.py로 티셔츠 면을 나눈 모델. bustdome.py 대신 쓴다. 뒤에 teehem.py → teenorm.py)
# 왜: bustdome.py는 가슴 구역을 평평한 판으로 편 뒤 봉우리 꼴 (1-r²)^POW 을 더한다. 이 꼴은 테두리(r=1)에서 높이가 갑자기 0이 되고 굽은 정도가 끝없이 커서
#     테두리를 따라 그늘 줄이 생기고("붙여 놓은 듯"), 판과 원래 몸통이 만나는 곳·원래 옷 주름이 남은 곳에 잔물결이 생겼다.
# 방법(이 모델은 옷 밑에 몸 면이 없어 티셔츠 면이 곧 몸 모양이다):
#   ① 티셔츠 앞면을 몸통 둘레 좌표(둘레 거리 s, 높이 y, 중심에서의 거리 ρ)로 옮긴다
#   ② 가슴 없는 몸통 면 ρb(s,y): 원래 가슴 자리(BX·BY0~BY1)를 비우고 둘레의 값에서 막처럼 이어 채운 뒤 고르게 한다(평평한 판 대신 → 판 가장자리·옛 주름이 없다)
#   ③ 몸의 가슴 꼴 g(s,y): bustdome과 같은 봉우리(정해진 크기·자리·사이 다리 그대로. DRAPE는 안 씀)
#   ④ 천 o(s,y): g 위에 당겨 씌운 막. "g보다 낮을 수 없고, 몸에서 뜬 만큼 몸 쪽으로 당겨지는 막"을 푼다(o ← max(g, 이웃 평균/(1+κ)) 되풀이).
#      천은 봉우리 테두리에 닿기 전에 떠서 몸통에 비스듬히 내려앉으므로 테두리 줄이 없고, 가슴 밑은 허리 쪽으로, 사이는 다리로 저절로 걸친다
#      TENT 위·옆으로 뜨는 길이, TENTD 가슴 밑에서 뜨는 길이(클수록 헐렁하게 걸침). 단위 0.1m
#   ⑤ 점을 (s,y)에서 고르게 퍼뜨린 뒤(원래 가슴 옆벽·밑면 점이 한 줄로 겹쳐 접힌 면이 되는 것을 막음) 새 면 위에 얹는다
import json, os, sys
import numpy as np
E = lambda k, v: float(os.environ.get(k, v))
H, RX, UPK, DNK, XC, YC, POW, BR = E('H', 0.6), E('RX', 0.72), E('UPK', 1.5), E('DNK', 0.95), E('XC', 0.68), E('YC', 3.62), E('POW', 1.5), E('BRIDGE', 0.8)
RXO = E('RXO', 0.58); TENT, TENTD = E('TENT', 0.14), E('TENTD', 0.3)
EA, ZC, RIB_Z = E('EA', 1.15), E('ZC', 0.35), 1.18; EB = RIB_Z - ZC
ARM = ('upperarm', 'lowerarm', 'hand', 'index', 'middle', 'pinky', 'ring', 'thumb')
def ss(a, b, x):
    t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
M = json.load(open(sys.argv[1])); arm = [i for i, b in enumerate(M['bones']) if b['name'].startswith(ARM)]
m = [x for x in M['meshes'] if x['name'] == 'tee'][0]
P = np.array(m['pos'], float); SI = np.array(m['skinIndex']).reshape(len(P), -1); SW = np.array(m['skinWeight']).reshape(len(P), -1)
keep = 1 - np.clip(sum(SW[:, j] * np.isin(SI[:, j], arm) for j in range(SI.shape[1])), 0, 1)
key = {}; rep = np.array([key.setdefault(tuple(np.round(q, 4)), j) for j, q in enumerate(P)]); F = rep[np.array(m['idx']).reshape(-1, 3)]
def nbavg(a):
    acc = np.zeros(len(P)); cnt = np.zeros(len(P))
    for a_, b_ in ((0, 1), (1, 2), (2, 0)):
        np.add.at(acc, F[:, a_], a[F[:, b_]]); np.add.at(cnt, F[:, a_], 1); np.add.at(acc, F[:, b_], a[F[:, a_]]); np.add.at(cnt, F[:, b_], 1)
    return (acc / np.maximum(cnt, 1))[rep]
keep0 = keep.copy()
for i in range(int(E('KSM', 12))):   # 팔 쪽 경계를 이웃과 고르게(bustdome과 같음)
    av = nbavg(keep); keep = np.minimum(keep, av) if i < 4 else av
x, y, z = P[:, 0].copy(), P[:, 1].copy(), P[:, 2].copy()
th = np.arctan2(x / EA, (z - ZC) / EB); rho = np.hypot(x / EA, (z - ZC) / EB); s = EA * th
YLO, YHI = E('YLO', 2.3), E('YHI', 4.75)
reg = ss(YLO, YLO + 0.3, y) * (1 - ss(YHI, YHI + 0.4, y)) * keep; w = reg * (1 - ss(1.9, 2.4, np.abs(th)))

# 격자(s, y)
h = 0.02; gs = np.arange(-3.0, 3.0001, h); gy = np.arange(1.9, 5.6001, h); NS, NY = len(gs), len(gy)
def lap_avg(a):
    p = np.pad(a, 1, mode='edge'); return (p[:-2, 1:-1] + p[2:, 1:-1] + p[1:-1, :-2] + p[1:-1, 2:]) / 4
def blur(a, n):
    for _ in range(n): a = (a + lap_avg(a)) / 2
    return a
# ② 가슴 없는 몸통 면
# 비우는 자리: 봉우리 자리를 조금 넓힌 타원 둘(안쪽은 가운데까지 이어서). 네모로 넓게 비우면 소매 둘레(겨드랑이 위)까지 지워져 그 자리에 턱이 생긴다
MXO, MYU, MYD = E('MXO', 0.72), E('MYU', 1.0), E('MYD', 0.92)
def inmask(ss_, yy):
    a_ = np.clip((np.abs(ss_) - XC) / MXO, 0, None); b_ = (yy - YC) / np.where(yy > YC, MYU, MYD); return a_ * a_ + b_ * b_ < 1
ok = (keep0 > 0.25) & (np.abs(th) < 2.5) & ~inmask(s, y)   # 소매 둘레 가까운 몸통 점도 넣는다(빼면 그 자리 몸통 면이 둘레에서 이어 채운 값이 되어 소매와 만나는 선에 턱이 생긴다)
acc = np.zeros((NY, NS)); cnt = np.zeros((NY, NS)); ix = np.clip(np.round((s[ok] - gs[0]) / h).astype(int), 0, NS - 1); iy = np.clip(np.round((y[ok] - gy[0]) / h).astype(int), 0, NY - 1)
np.add.at(acc, (iy, ix), rho[ok] * keep0[ok]); np.add.at(cnt, (iy, ix), keep0[ok])
a2, c2 = blur(acc, 12), blur(cnt, 12); known = c2 > 0.02; B = np.where(known, a2 / np.maximum(c2, 1e-9), 1.0)
GS, GY = np.meshgrid(gs, gy); known &= ~inmask(GS, GY)
B0 = B.copy(); B = np.where(known, B, np.nan)
# 빈 곳 채우기: 굵은 격자에서 먼저 풀고 고운 격자로(막처럼 이어 채움)
def fill(Bk, kn, it):
    Bf = np.where(kn, Bk, np.nanmean(Bk[kn]))
    for _ in range(it): Bf = np.where(kn, Bk, lap_avg(Bf))
    return Bf
c = 4; Bc = B[::c, ::c]; kc = known[::c, ::c]; Bc = fill(Bc, kc, 4000)
Bi = np.repeat(np.repeat(Bc, c, 0), c, 1)[:NY, :NS]; Bf = np.where(known, B, Bi)
for _ in range(600): Bf = np.where(known, B, lap_avg(Bf))
BS = int(E('BSM', 30)); Bs = blur(Bf, BS)   # 몸통 면 고르게(옛 옷 주름·잔물결 없앰)
# ③ 몸의 가슴 꼴(봉우리 높이, 실제 길이)
ax = np.abs(GS); v = (GY - YC) / (RX * np.where(GY > YC, UPK, DNK))
d = np.clip(1 - ((ax - XC) / np.where(ax > XC, RXO, RX)) ** 2 - v * v, 0, 1) ** POW
b = BR * np.clip(1 - v * v, 0, 1) ** POW * (1 - ss(XC - 0.15, XC + 0.05, ax)); g1 = (d ** 4 + b ** 4) ** 0.25
# ④ 천: g 위에 당겨 씌운 막
L = TENT + (TENTD - TENT) * (1 - ss(YC - RX * DNK * 1.1, YC - 0.1, GY)); kap = (h / L) ** 2
def cloth(g):
    o = g.copy()
    for _ in range(int(E('ITER', 6000))): o = np.maximum(g, lap_avg(o) / (1 + kap))
    return o
# ⑤ 점 퍼뜨리기 + 새 면에 얹기
def samp0(G, ss_, yy):
    i = np.clip(np.round((ss_ - gs[0]) / h).astype(int), 0, NS - 1); j = np.clip(np.round((yy - gy[0]) / h).astype(int), 0, NY - 1); return G[j, i]
wq = w * samp0(np.clip(blur(inmask(GS, GY).astype(float), 60) * 3, 0, 1), s, y)   # 퍼뜨리기는 원래 가슴 자리 둘레에서만(다른 곳은 점이 겹치지 않으므로 제자리)
for _ in range(int(E('RELAX', 80))):
    s = (s + (nbavg(s) - s) * 0.5 * wq)[rep]; y = (y + (nbavg(y) - y) * 0.5 * wq)[rep]
def samp(G, ss_, yy):
    u = np.clip((ss_ - gs[0]) / h, 0, NS - 1.001); t = np.clip((yy - gy[0]) / h, 0, NY - 1.001); i, j = u.astype(int), t.astype(int); a, b_ = u - i, t - j
    return G[j, i] * (1 - a) * (1 - b_) + G[j, i + 1] * a * (1 - b_) + G[j + 1, i] * (1 - a) * b_ + G[j + 1, i + 1] * a * b_
th2 = s / EA; R = np.hypot(EA * np.sin(th2), EB * np.cos(th2))
# 봉우리를 올리는 방향(2026-12-05 50차): FWD 0이면 몸통 둘레의 바깥 방향 그대로(48차), 1이면 똑바로 앞(+z). 사이 값은 바깥 방향의 각을 (1-FWD)배로 앞쪽으로 기울인다.
# 바깥 방향 그대로면 가슴 바깥쪽 절반이 옆(+x)으로 밀려 정면에서 몸통 옆선 밖으로 나온다. 앞으로 기울이면 둥근 꼴·앞으로 나온 정도는 그대로이고 옆으로 나온 양만 준다
FWD = E('FWD', 0); psi = np.arctan2(EA * np.sin(th2), EB * np.cos(th2)) * (1 - FWD); dx, dz = np.sin(psi), np.cos(psi)
def place(o):
    rb = rho * (1 - w) + samp(Bs, s, y) * w; oo = samp(o, s, y) * w
    return EA * rb * np.sin(th2) + oo * dx, ZC + EB * rb * np.cos(th2) + oo * dz
ZA = E('ZAPEX', 1.77)   # 꼭대기 앞뒤 자리(지금 확정 모델과 같게). 몸통 면이 평평한 판보다 깊어서 H를 그대로 쓰면 작아진다 → 꼭대기가 ZA에 오도록 높이를 맞춘다(0이면 H 그대로)
for _ in range(3 if ZA else 1):
    o = cloth(H * g1); xx, zz = place(o)
    if ZA: k_ = w > 0.5; j_ = np.argmax(np.where(k_, zz, -9)); zb = place(o * 0)[1][j_]; H = H * (ZA - zb) / max(1e-6, zz[j_] - zb)
o = cloth(H * g1); xx, zz = place(o)
if os.environ.get('DBG'): np.savez(os.environ['DBG'], gs=gs, gy=gy, Bs=Bs, Bf=Bf, g=H * g1, o=o, known=known)
P[:, 0] = xx; P[:, 2] = zz; P[:, 1] = y
P = P[rep]; m['pos'] = P.tolist(); m.pop('n', None)
print('bustcloth: H %.3f' % H, 'TENT', TENT, 'TENTD', TENTD, 'apex z %.2f' % P[w > 0.5][:, 2].max(), 'moved pts', int((w > 0.01).sum()))
json.dump(M, open(sys.argv[2], 'w'), separators=(',', ':'))
