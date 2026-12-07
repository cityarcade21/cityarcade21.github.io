# 게임 옷 치마: 앉을 때 앞 허리(몸통↔무릎 위 치마 꺾이는 곳) 계단·톱니 없애기(2026-12-07 롱드레스, 어려운 일 8)
# 까닭: 치마 앞 가운데 점은 가까운 몸 점이 골반이라 허벅지를 덜 따라가고(0.3) 옆은 많이 따라가(0.9) 꺾이는 줄이 세로줄마다 달랐다.
# 고침: 앞쪽 점의 다리(허벅지·종아리) 무게 합을 높이로만 정한다. Y1 아래는 전부 다리, Y0 위는 그대로, 사이는 곧게 줄어듦(이 사이 줄은 앉으면 몸 안으로 접혀 안 보임).
#       왼·오른 허벅지 나눔은 x로(가운데 반반). 뒤쪽(엉덩이)은 그대로 두고 앞↔뒤는 z로 서서히.
# python3 game_lap_crease.py chars/kay/hero_game.json 옷.json 메시이름   (환경 Y0=2.1 Y1=0.3 ZF0=-0.2 ZF1=0.5 XS=0.9)
import json, sys, os, numpy as np
H = json.load(open(sys.argv[1])); p = sys.argv[2]; O = json.load(open(p)); name = sys.argv[3]
E = lambda k, d: float(os.environ.get(k, d)); Y0, Y1, ZF0, ZF1, XS = E('Y0', 2.1), E('Y1', 0.3), E('ZF0', -0.2), E('ZF1', 0.5), E('XS', 0.9)
names = [b['name'] for b in H['bones']]; bi = {n: i for i, n in enumerate(names)}
m = next(x for x in O['meshes'] if x['name'] == name); nested = isinstance(m['skinIndex'][0], list)
P = np.array(m['pos'], float).reshape(-1, 3); SI = np.array(m['skinIndex']).reshape(-1, 4).astype(int); SW = np.array(m['skinWeight'], float).reshape(-1, 4)
W = np.zeros((len(P), len(names)))
for k in range(4): np.add.at(W, (np.arange(len(P)), SI[:, k]), SW[:, k])
ss = lambda t: t * t * (3 - 2 * t)
LEG = [bi[n] for n in ('thigh_l', 'calf_l', 'thigh_r', 'calf_r')]; leg = W[:, LEG].sum(1)
a = np.clip((Y0 - P[:, 1]) / (Y0 - Y1), 0, 1)                      # 높이로 정한 다리 무게 합
f = ss(np.clip((P[:, 2] - ZF0) / (ZF1 - ZF0), 0, 1))               # 앞쪽 정도(뒤 0 → 앞 1)
sel = (P[:, 1] < Y0) & (P[:, 1] > Y1 - 1.2) & (f > 0)              # Y1보다 조금 아래까지: 가운데 줄이 덜 따라가던 것도 채움
new = np.where(sel, np.maximum(leg * (P[:, 1] < Y1), f * a + (1 - f) * leg), leg)
sL = ss(np.clip((P[:, 0] + XS) / (2 * XS), 0, 1))                  # 왼(+x) 허벅지 몫
ch = np.where(sel & (abs(new - leg) > 1e-4))[0]
for v in ch:
    w = W[v].copy(); L = w[LEG].copy(); rest = w.copy(); rest[LEG] = 0
    if rest.sum() < 1e-6: rest[:] = 0; rest[bi['pelvis']] = 1
    rest /= rest.sum()
    calf = (L[1] + L[3]) / L.sum() if L.sum() > 1e-6 else 0.0         # 종아리 몫은 그대로(여기서는 거의 0)
    nl = np.zeros(4); nl[0] = sL[v] * (1 - calf); nl[2] = (1 - sL[v]) * (1 - calf); nl[1] = sL[v] * calf; nl[3] = (1 - sL[v]) * calf
    w = rest * (1 - new[v]); w[LEG] += nl * new[v]; W[v] = w
# 그 아래 앞판(무릎·종아리 앞)도 왼·오른 다리 몫을 x로 서서히: 가까운 몸 점을 따라 몫이 좁은 폭에서 갑자기 바뀌어 앉으면 가운데에 검은 접힘 줄이 생겼다
lo = np.where((P[:, 1] <= Y1) & (f > 0))[0]
for v in lo:
    w = W[v]; th = w[LEG[0]] + w[LEG[2]]; ca = w[LEG[1]] + w[LEG[3]]; k = f[v]
    for tot, (iL, iR) in ((th, (LEG[0], LEG[2])), (ca, (LEG[1], LEG[3]))):
        if tot > 1e-6: cl = w[iL] / tot; nl = k * sL[v] + (1 - k) * cl; w[iL] = tot * nl; w[iR] = tot * (1 - nl)
o = np.argsort(-W, 1)[:, :4]; w4 = np.take_along_axis(W, o, 1); w4 /= w4.sum(1, keepdims=True)
m['skinIndex'] = o.tolist() if nested else o.ravel().tolist(); m['skinWeight'] = w4.round(4).tolist() if nested else w4.round(4).ravel().tolist()
json.dump(O, open(p, 'w'), separators=(',', ':')); print(name, '앞 허리 무게 바꿈', len(ch), '점, 앞판 왼·오른 몫 다시 나눔', len(lo), '점')
