# 댄스경연대회용 '옷 속 살' 만들기(2026-12-13 어려운 일 20).
#  게임 옷(chars/kay/outfits/<옷>.json)의 skin 조각은 서 있을 때 보이는 살만 들어 있어, 팔을 머리 뒤로 들면 옷에 가려 있던 겨드랑이·위팔 살이 없어 구멍·톱니로 보인다.
#  Room1009 몸(room1009/outfits/base.json)에서 어깨·겨드랑이·위팔 둘레 삼각형 중 skin 조각에 없는 것을 잘라 <옷>_under.json으로 저장한다(댄스만 읽음, dance.js UNDER).
#  python3 tools/dance_under_skin.py offknit
#  python3 tools/dance_under_skin.py bikiniwide 2.4,3.2,6.6   ← 구역을 직접 줌(|x|<2.4, 3.2<y<6.6 안의 빠진 살 전부. 비키니 탑처럼 옷 가장자리 옆에 검은 틈이 날 때)
import json, sys, numpy as np
from scipy.spatial import cKDTree
shape = sys.argv[1]
B = json.load(open('room1009/outfits/base.json')); H = json.load(open('chars/kay/hero_game.json')); O = json.load(open('chars/kay/outfits/%s.json' % shape))
bm = next(m for m in B['meshes'] if m['name'] == 'body'); VB = np.array(bm['pos'], float); FB = np.array(bm['idx']).reshape(-1, 3)
hb = [b['name'] for b in H['bones']]; bb = [b['name'] for b in B['bones']]
remap = {i: hb.index(n.replace('lowertwist1_', 'lowerarm_').replace('lowertwist2_', 'lowerarm_').replace('lowertwist3_', 'lowerarm_')) for i, n in enumerate(bb)}
sk = next(m for m in O['meshes'] if m['name'] == 'skin'); SP = np.array(sk['pos'], float); SF = np.array(sk['idx']).reshape(-1, 3)
d, nn = cKDTree(VB).query(SP); ok = d < 2e-3
have = set()                                    # skin 조각에 이미 있는 Room1009 삼각형
for f in SF:
    if ok[f].all(): have.add(tuple(sorted(nn[f])))
# 게임 몸에서 보이는 삼각형(목 등)과 겹치는 것은 빼기
gb = next(m for m in H['meshes'] if m['name'] == 'body'); VG = np.array(gb['pos'], float); FG = np.array(gb['idx']).reshape(-1, 3)
hid = np.zeros(len(FG), bool); h = O.get('hide', [])
for i in range(0, len(h), 2): hid[h[i]:h[i] + h[i + 1]] = True
visG = np.zeros(len(VG), bool); visG[FG[~hid].reshape(-1)] = True
dg, _ = cKDTree(VG[visG]).query(VB); onG = dg < 2e-3
# 구역: 어깨·겨드랑이(몸판 윗단 아래 DEPTH까지)와 위팔(팔꿈치 쪽 TMAX까지)
cl = [m for m in O['meshes'] if m['name'] not in ('skin', 'heels')]; CP = np.concatenate([np.array(m['pos'], float) for m in cl])
body_c = [m for m in cl]; top = CP[np.abs(CP[:, 0]) < 1.6]; ytop = top[:, 1].max(); zc = top[top[:, 1] > ytop - .6][:, 2].mean()
NA = 48; ang = lambda P: ((np.arctan2(P[:, 2] - zc, P[:, 0]) / (2 * np.pi) + 1.5) % 1 * NA).astype(int) % NA
ye = np.full(NA, -1e9); ka = ang(top)
for k, y in zip(ka, top[:, 1]): ye[k] = max(ye[k], y)
for _ in range(NA):
    for k in range(NA):
        if ye[k] < -1e8: ye[k] = max(ye[(k + 1) % NA], ye[(k - 1) % NA])
DEPTH = 0.5                                     # 몸판 윗단 아래 이만큼까지만(더 아래는 몸판이 늘 가림)
cen = VB[FB].mean(1); zone = (cen[:, 1] > ye[ang(cen)] - DEPTH) & (cen[:, 1] < ytop + 1.2) & (np.abs(cen[:, 0]) < 1.9)
WI = np.array(bm['skinIndex']).reshape(-1, 4); WW = np.array(bm['skinWeight'], float).reshape(-1, 4)
for s in 'lr':
    A = np.array(H['bones'][hb.index('upperarm_' + s)]['head']); E = np.array(H['bones'][hb.index('lowerarm_' + s)]['head']); ax = E - A
    t = ((cen - A) @ ax) / (ax @ ax); r = np.linalg.norm(cen - A - t[:, None] * ax, axis=1)
    arm = [i for i, n in enumerate(bb) if n in ('upperarm_' + s, 'lowerarm_' + s) or n.startswith('lowertwist') and n.endswith('_' + s) or n.startswith('uppertwist') and n.endswith('_' + s)]
    share = (WW * np.isin(WI, arm)).sum(1)[FB].mean(1)
    zone |= (t > -.2) & (t < .85) & (r < .9) & (share > .35)
if len(sys.argv) > 2:
    bx = [float(v) for v in sys.argv[2].split(',')]; zone = (np.abs(cen[:, 0]) < bx[0]) & (cen[:, 1] > bx[1]) & (cen[:, 1] < bx[2])
keep = zone & ~onG[FB].all(1) & np.array([tuple(sorted(f)) not in have for f in FB])
used = np.unique(FB[keep]); re = -np.ones(len(VB), int); re[used] = np.arange(len(used))
SI = np.vectorize(lambda x: remap[int(x)])(np.array(bm['skinIndex']).reshape(-1, 4)[used]); SW = np.array(bm['skinWeight'], float).reshape(-1, 4)[used]
out = {'meshes': [{'name': 'skin', 'under': True, 'pos': np.round(VB[used], 4).tolist(), 'uv': np.round(np.array(bm['uv'], float)[used], 4).tolist(), 'idx': re[FB[keep]].reshape(-1).tolist(),
                   'tex': sk['tex'], 'alpha': False, 'order': 0, 'skinIndex': SI.reshape(-1).tolist(), 'skinWeight': np.round(SW.reshape(-1), 4).tolist()}]}
p = 'chars/kay/outfits/%s_under.json' % shape; json.dump(out, open(p, 'w'), separators=(',', ':'))
print(p, '점', len(used), '삼각형', int(keep.sum()), 'skin 조각과 맞는 점', int(ok.sum()), '/', len(SP), 'ytop', round(float(ytop), 2))
