#!/usr/bin/env python3
"""미도리 키 늘린 뒤 머리·목 손질 (2026-12-18 몸표준화3, 사용자 "키 169, 머리는 원래 크기로, 목 다시 잘 개선").
body_fit.py --height 는 몸을 통째로 늘려 머리도 같이 커진다. 이 도구는 그 뒤에 돌려서
  ① 머리(턱 밑 위)를 키 배율 h의 역수로 되돌리고(머리카락·눈·눈썹·속눈썹·옷도 같은 변형, 표정 morph는 원래 크기라 그대로 맞음)
  ② 목(목 밑~턱 밑)을 dy만큼 늘리고 굵기를 nk배로(목 밑·턱 쪽은 부드럽게 섞음)
한다. 뼈 머리·꼬리도 같은 변형. TALL 표시가 있으면 건너뜀(다시 돌려도 됨).
쓰는 법: python3 tools/midori_tall.py <dy 단위> <목 굵기 배수> <입력.json> <출력.json> [h | --more]
  - h를 안 주면 파일의 마지막 BODYFIT 기록의 k.h. 1단위 ≈ 10.54cm(표준 배율 1.0635 포함)
  - 순서: body_fit.py midori --height … --write → 이 도구를 chars/midori/*_game.json + outfits/*.json 전부에 → body_size.py로 키 확인
"""
import json, sys, os, numpy as np
LO, LW, ZK = float(os.environ.get('LO', .15)), float(os.environ.get('LW', .3)), float(os.environ.get('ZK', .6))   # 목 굵기: 목 밑 아래로 섞는 자리·폭, 앞뒤로 나누는 몫
dy, NK, src, out = float(sys.argv[1]), float(sys.argv[2]), sys.argv[3], sys.argv[4]
SOLE, YB0, YC0, ZC0 = -7.628, 5.45, 5.711, .2          # 늘리기 전 좌표: 발바닥, 목 밑, 턱 밑(NECKFIX 뒤), 목 앞뒤 가운데
sm = lambda t: np.clip(t, 0, 1) ** 2 * (3 - 2 * np.clip(t, 0, 1))
M = json.load(open(src))
MORE = '--more' in sys.argv          # 이미 손질한 파일에 목 길이·굵기만 더 조정(dy·배수는 지금 값에서 더하는 양)
if not isinstance(M, dict) or 'meshes' not in M or (bool(M.get('TALL')) != MORE):
    print('건너뜀', src); sys.exit(0)
if MORE:
    T0 = M['TALL']; h0 = T0['h']; YB, YC, ZC = SOLE + (YB0 - SOLE) * h0, SOLE + (YC0 - SOLE) * h0 + T0['dy'], ZC0 * h0; h = 1.
else:
    h = float(sys.argv[5]) if len(sys.argv) > 5 else M['BODYFIT'][-1]['k']['h']
    YB, YC, ZC = SOLE + (YB0 - SOLE) * h, SOLE + (YC0 - SOLE) * h, ZC0 * h


def warp(P, hair=False):
    P = np.array(P, float).reshape(-1, 3).copy(); x, y, z = P[:, 0], P[:, 1], P[:, 2]
    yb = YB - 2.5 if hair else YB          # 머리카락은 늘어남을 길게 나눠 줌(목 띠에서만 늘리면 옆머리가 계단처럼 꺾임)
    t = sm((y - yb) / (YC - yb)); s = 1 + (1 / h - 1) * t
    nw = 0 if hair else sm((y - (YB - LO)) / LW) * sm((YC + .35 - y) / .35) * sm((1.0 * h - z) / .3)   # 목 굵기: 턱 앞쪽(z 큼)은 빼고
    sx = s * (1 + (NK - 1) * nw); sz = s * (1 + (NK - 1) * nw * ZK)
    y2 = np.where(y > YC, YC + dy + (y - YC) / h, y + dy * t)
    return np.stack([x * sx, y2, ZC + (z - ZC) * sz], 1), sx, sz


for m in M['meshes']:
    if not m.get('pos'): continue
    fl = isinstance(m['pos'][0], list); Q, sx, sz = warp(m['pos'], m['name'].startswith('hair')); Q = np.round(Q, 5)
    m['pos'] = Q.tolist() if fl else Q.ravel().tolist()
    if m.get('n') and len(m['n']) == Q.size:
        N = np.array(m['n'], float).reshape(-1, 3); N[:, 0] /= sx; N[:, 2] /= sz
        N /= np.linalg.norm(N, axis=1, keepdims=True) + 1e-9; m['n'] = np.round(N, 4).ravel().tolist()
for b in M.get('bones', []):
    for k in ('head', 'tail'):
        b[k] = np.round(warp([b[k]])[0][0], 5).tolist()
M['TALL'] = dict(h=T0['h'], dy=round(T0['dy'] + dy, 5), neck=round(T0['neck'] * NK, 4)) if MORE else dict(h=h, dy=dy, neck=NK); json.dump(M, open(out, 'w'), separators=(',', ':'))
