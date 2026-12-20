# 유진 목·어깨선 손질 (2026-12-18 페이블, 사용자 "목이랑 어깨선 연결부분 이상한게 케이몸 참고해서 수정")
# 원인: 키 155에 머리는 어른 크기라 앞목 길이(턱밑~목밑)가 키의 2.0%뿐(케이 3.4~4.2%). 몸 조절값(neck-*)으로는 거의 안 변함.
# 하는 일(make_eugene.py → hair_from.py → brow_shape.py 뒤에 돌림):
#   ① 목 띠(목밑 YB ~ 턱밑 YC)를 dy만큼 늘림: 그 위(머리·눈·눈썹·이·혀·머리카락)는 통째로 올라감. 머리카락은 늘어남을 길게 나눔
#   ② 목 굵기를 nk배(턱 앞쪽은 뺌)
#   ③ 케이(room1009/outfits/base.json, 점 번호 같음)의 목·승모근·어깨 위 모양을 mix만큼 섞음(가장자리는 0으로 스르륵)
#   ④ 뼈 머리·꼬리도 같은 변형, 마지막에 키를 다시 155cm로(통째 축소)
# 쓰는 법: python3 -I eugene/neck.py <입력.json> <출력.json> <dy cm> <목 굵기 배수> <케이 섞기 0~1>
# 다시 돌리면 건너뜀(NECK 표시). 확인: python3 tools/bone_check.py <출력>, 케이와 나란히 목 근접 사진(at neck_01, d 1.1, yaw 0·35·90)
import sys, json, os, numpy as np
src, out, dy, NK, MIX = sys.argv[1], sys.argv[2], float(sys.argv[3]) / 10., float(sys.argv[4]), float(sys.argv[5])
KAY = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../../room1009/outfits/base.json'); N = 14517
sm = lambda t: np.clip(t, 0, 1) ** 2 * (3 - 2 * np.clip(t, 0, 1))
M = json.load(open(src))
if M.get('NECK'): print('건너뜀(이미 함)', src); sys.exit(0)
B = [m for m in M['meshes'] if m['name'] == 'body'][0]
P0 = np.array(B['pos'], float).reshape(-1, 3)
if len(P0) != N:   # 옷 입은 몸(옷 밑 살 점을 뺌, 2026-12-18 유진3): 발바닥은 모든 메시 가장 아래(신발)로
    P0 = np.vstack([P0] + [np.array(m['pos'], float).reshape(-1, 3) for m in M['meshes'] if m['name'] == 'shoes'])
F, H = P0[:, 1].min(), np.array(B['pos'], float).reshape(-1, 3)[:, 1].max() - P0[:, 1].min()
YB, YC, ZC = F + .8440 * H, F + .8690 * H, .013 * H      # 목밑, 턱밑(점 853 높이), 목 앞뒤 가운데
ZF = .066 * H                                             # 이보다 앞(턱)은 굵기 안 바꿈


def warp(P, hair=False):
    P = np.array(P, float).reshape(-1, 3).copy(); x, y, z = P[:, 0], P[:, 1], P[:, 2]
    yb = YB - .16 * H if hair else YB
    t = sm((y - yb) / (YC - yb))
    nw = 0 if hair else sm((y - (YB - .015 * H)) / (.03 * H)) * sm((YC + .035 * H - y) / (.035 * H)) * sm((ZF - z) / (.02 * H))
    k = 1 + (NK - 1) * nw
    return np.stack([x * k, y + dy * t, ZC + (z - ZC) * (1 + (NK - 1) * nw * .7)], 1)


for m in M['meshes']:
    Q = warp(m['pos'], m['name'].startswith('hair')); fl = isinstance(m['pos'][0], list)
    m['pos'] = np.round(Q, 5).tolist() if fl else np.round(Q, 5).ravel().tolist()
for b in M.get('bones', []):
    for k in ('head', 'tail'): b[k] = np.round(warp([b[k]])[0], 5).tolist()

if MIX > 0:   # ③ 케이 모양
    P = np.array(B['pos'], float).reshape(-1, 3)
    KM = json.load(open(KAY))['meshes'][0]; K = np.array(KM['pos'], float).reshape(-1, 3)[:N]
    if len(P) != N:   # 옷 입은 몸은 점 번호가 달라 uv로 케이 점을 짝지음(2026-12-18 유진3)
        from scipy.spatial import cKDTree
        K = K[cKDTree(np.array(KM['uv'], float).reshape(-1, 2)[:N]).query(np.array(B['uv'], float).reshape(-1, 2))[1]]
    fk, hk = K[:, 1].min(), K[:, 1].max() - K[:, 1].min(); r = (K[:, 1] - fk) / hk; ax = np.abs(K[:, 0]) / hk
    w = sm((r - .795) / .035) * (1 - sm((r - .878) / .02)) * (1 - sm((ax - .072) / .022))
    w *= 1 - sm((K[:, 2] / hk - .060) / .015)                 # 턱 앞은 뺌
    s = H / hk; Ks = K * s
    lo = (w > .02) & (w < .5) & (r < .83); hi = (w > .02) & (w < .5) & (r > .86)
    olo, ohi = (P[lo] - Ks[lo]).mean(0), (P[hi] - Ks[hi]).mean(0)
    rl, rh = r[lo].mean(), r[hi].mean(); tt = np.clip((r - rl) / (rh - rl), 0, 1)[:, None]
    T = Ks + olo * (1 - tt) + ohi * tt                      # 아래 가장자리·위 가장자리에 각각 맞춰 놓은 케이
    P2 = P + (MIX * w)[:, None] * (T - P)
    print('케이 섞음: 점', int((w > .02).sum()), '최대 이동 cm', round(float(np.linalg.norm(P2 - P, axis=1).max() * 10), 2))
    B['pos'] = np.round(P2, 5).tolist() if isinstance(B['pos'][0], list) else np.round(P2, 5).ravel().tolist()

# ④ 키 155로 다시(발바닥 기준 통째 축소)
P = np.array(B['pos'], float).reshape(-1, 3); f2 = min(P[:, 1].min(), F if len(P) == N else min(np.array(m['pos'], float).reshape(-1, 3)[:, 1].min() for m in M['meshes'] if m['name'] == 'shoes')); k = H / (P[:, 1].max() - f2)
def sc(v): v = np.array(v, float).reshape(-1, 3) * k; v[:, 1] += F - f2 * k; return np.round(v, 5)
for m in M['meshes']:
    fl = isinstance(m['pos'][0], list); Q = sc(m['pos']); m['pos'] = Q.tolist() if fl else Q.ravel().tolist()
    for v in (m.get('morph') or {}).values(): v['d'] = np.round(np.array(v['d'], float) * k, 5).tolist()
for b in M.get('bones', []):
    for kk in ('head', 'tail'): b[kk] = sc([b[kk]])[0].tolist()
M['NECK'] = dict(dy_cm=dy * 10, neck=NK, kay=MIX, k=round(float(k), 5))
json.dump(M, open(out, 'w'), separators=(',', ':')); print('저장', out, '목 +%.1fcm 굵기 %.2f 케이 %.1f 축소 %.4f' % (dy * 10, NK, MIX, k))
