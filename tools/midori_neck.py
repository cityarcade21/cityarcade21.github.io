#!/usr/bin/env python3
"""미도리 목·어깨선 손질 (2026-12-19 페이블36, 댄스게임작업2가 넘김: 사용자 "목부분 이상함" — 목이 짧고 두껍고 어깨선(승모근)이 귀 밑까지 높음).
유진 목 도구(tools/characters/makehuman/yujin/neck.py)와 같은 방법을 미도리 값으로:
  ① 목 띠(목밑 YB ~ 턱밑 YC = 몸 점 853 높이)를 dy만큼 늘림. 그 위(머리·눈·눈썹·머리카락·머리핀)는 통째로 올라감
  ② 목 굵기를 nk배(턱 앞쪽은 뺌)
  ③ 케이(room1009/outfits/base.json, 몸 점 번호 같음)의 목·승모근·어깨 위 모양을 mix만큼 섞음(가장자리는 0으로 스르륵).
     옷·머리카락은 가장 가까운 몸 점이 움직인 만큼 따라감
  ④ 뼈 머리·꼬리도 ①② 변형, 마지막에 키를 원래대로(발바닥 기준 통째 축소 — 표정 morph도 같이)
쓰는 법: python3 tools/midori_neck.py <입력.json> <출력.json> <목 늘림 cm> <목 굵기 배수> <케이 섞기 0~1>
몸이 없는 파일(chars/midori/outfits/*.json, *_under.json)은 REF=<손질 전 midori_game.json> 을 줌. 전체 적용: 머리말 아래 '전체 적용' 줄
다시 돌리면 건너뜀(NECK2 표시). 뒤에 python3 tools/bone_check.py <출력>, python3 tools/body_size.py midori 로 확인
"""
import sys, json, os, numpy as np
from scipy.spatial import cKDTree
src, out, dy, NK, MIX = sys.argv[1], sys.argv[2], float(sys.argv[3]) / 10., float(sys.argv[4]), float(sys.argv[5])
KAY = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../room1009/outfits/base.json'); N = 14517
RF, RB, AX = float(os.environ.get('RF', .775)), float(os.environ.get('RB', .72)), float(os.environ.get('AX', .10))   # 케이 섞는 자리(케이 키 비율): 앞 아래 끝, 등 아래 끝, 옆 끝
HEADUP = ('hair', 'eyes', 'brows', 'lashes', 'teeth', 'tongue', 'pin')      # 머리에 붙은 것
sm = lambda t: np.clip(t, 0, 1) ** 2 * (3 - 2 * np.clip(t, 0, 1))
M = json.load(open(src))
if not isinstance(M, dict) or 'meshes' not in M or M.get('NECK2'): print('건너뜀', src); sys.exit(0)
arr = lambda m: np.array(m['pos'], float).reshape(-1, 3)
def put(m, Q): m['pos'] = np.round(Q, 5).tolist() if isinstance(m['pos'][0], list) else np.round(Q, 5).ravel().tolist()
B = ([m for m in M['meshes'] if m['name'] == 'body'] or [None])[0]
if B is None:      # 몸이 없는 파일(옷만·옷 밑 살 조각): REF=<손질 전 chars/midori/midori_game.json>의 몸으로 같은 변형을 계산
    B = [m for m in json.load(open(os.environ['REF']))['meshes'] if m['name'] == 'body'][0]; put(B, warp0 := arr(B))
P0 = arr(B)
KM = json.load(open(KAY))['meshes'][0]; K = np.array(KM['pos'], float).reshape(-1, 3)[:N]
if len(P0) != N:      # 옷 밑 살 점을 뺀 몸: uv로 케이 점을 짝지음
    K = K[cKDTree(np.array(KM['uv'], float).reshape(-1, 2)[:N]).query(np.array(B['uv'], float).reshape(-1, 2))[1]]
fk, hk = K[:, 1].min(), K[:, 1].max() - K[:, 1].min(); r = (K[:, 1] - fk) / hk; ax = np.abs(K[:, 0]) / hk
F = float(os.environ.get('SOLE', P0[:, 1].min())); H = float(os.environ.get('TOP', P0[:, 1].max())) - F      # 옷 입은 몸은 SOLE·TOP을 맨몸 값으로 줌
ch = np.argmin(np.abs(r - .8888) + np.abs(ax) * 3 + np.abs(K[:, 2] / hk - .0486)); YC = P0[ch, 1]           # 턱밑(케이 점 853 자리)
YB, ZC, ZF = YC - .025 * H, .013 * H, .066 * H


def warp(P, hair=False):
    P = np.array(P, float).reshape(-1, 3).copy(); x, y, z = P[:, 0], P[:, 1], P[:, 2]
    yb = YB - .16 * H if hair else YB
    t = sm((y - yb) / (YC - yb))
    nw = 0 if hair else sm((y - (YB - .015 * H)) / (.03 * H)) * sm((YC + .035 * H - y) / (.035 * H)) * sm((ZF - z) / (.02 * H))
    k = 1 + (NK - 1) * nw
    return np.stack([x * k, y + dy * t, ZC + (z - ZC) * (1 + (NK - 1) * nw * .7)], 1)


for m in M['meshes'] + ([] if B in M['meshes'] else [B]): put(m, warp(m['pos'], m['name'].startswith('hair')))
for b in M.get('bones', []):
    for k in ('head', 'tail'): b[k] = np.round(warp([b[k]])[0], 5).tolist()

if MIX > 0:   # ③ 케이 모양
    P = arr(B)
    zk = K[:, 2] / hk; R0 = np.where(zk < .01, RB, RF)                                  # 아래 끝: 등 쪽은 더 아래까지(날개뼈 위)
    w = sm((r - R0) / .04) * (1 - sm((r - .878) / .02)) * (1 - sm((ax - AX) / .03))
    w *= 1 - sm((zk - .060) / .015) * sm((r - .85) / .02)     # 턱 앞은 뺌
    Ks = K * (H / hk)
    ed = (w > .01) & (w < .25); tk = cKDTree(Ks[ed]); d, i = tk.query(Ks, k=24); ww = 1 / (d + .05) ** 2; ww /= ww.sum(1, keepdims=True)
    T = Ks + ((P - Ks)[ed][i] * ww[..., None]).sum(1)         # 가장자리 띠에서 잰 '미도리-케이' 어긋남을 안쪽으로 매끈하게 이어 놓은 케이
    D = (MIX * w)[:, None] * (T - P); put(B, P + D)
    print('케이 섞음: 점', int((w > .02).sum()), '최대 이동 cm', round(float(np.linalg.norm(D, axis=1).max() * 10), 2))
    tr = cKDTree(P)
    for m in M['meshes']:
        if m is B or not m.get('pos') or m['name'] in ('eyes', 'brows', 'lashes', 'teeth', 'tongue'): continue
        Q = arr(m); d, i = tr.query(Q, k=4); ww = 1 / (d + 1e-4); ww /= ww.sum(1, keepdims=True)
        put(m, Q + (D[i] * ww[..., None]).sum(1))

# ④ 키 원래대로
k = H / (H + dy)
def sc(v): v = np.array(v, float).reshape(-1, 3) * k; v[:, 1] += F - F * k; return np.round(v, 5)
if dy:
    for m in M['meshes']:
        if not m.get('pos'): continue
        put(m, sc(m['pos']))
        for v in (m.get('morph') or {}).values(): v['d'] = np.round(np.array(v['d'], float) * k, 5).tolist()
    for b in M.get('bones', []):
        for kk in ('head', 'tail'): b[kk] = sc([b[kk]])[0].tolist()
M['NECK2'] = dict(dy_cm=dy * 10, neck=NK, kay=MIX, k=round(float(k), 5))
json.dump(M, open(out, 'w'), separators=(',', ':')); print('저장', out, '목 +%.1fcm 굵기 %.2f 케이 %.1f 축소 %.4f' % (dy * 10, NK, MIX, k))
