# 댄스경연대회용 '옷 속 살' 만들기(2026-12-13 어려운 일 20).
#  게임 옷(chars/kay/outfits/<옷>.json)의 skin 조각은 서 있을 때 보이는 살만 들어 있어, 팔을 머리 뒤로 들면 옷에 가려 있던 겨드랑이·위팔 살이 없어 구멍·톱니로 보인다.
#  Room1009 몸(room1009/outfits/base.json)에서 어깨·겨드랑이·위팔 둘레 삼각형 중 skin 조각에 없는 것을 잘라 <옷>_under.json으로 저장한다(댄스만 읽음, dance.js UNDER).
#  python3 tools/dance_under_skin.py offknit
#  python3 tools/dance_under_skin.py hoodie 3,-0.3,1.18,0.6   ← 치마 속 허벅지(|x|<3, -0.3<y<1.18, 허벅지 몫 0.6 넘는 면만). 앞에 +를 붙이면 기본 구역에 더함(offknit '+3,-1,0.49,0.6')
#  python3 tools/dance_under_skin.py bikiniwide 2.4,3.2,6.6   ← 구역을 직접 줌(|x|<2.4, 3.2<y<6.6 안의 빠진 살 전부. 비키니 탑처럼 옷 가장자리 옆에 검은 틈이 날 때)
import json, sys, numpy as np
from scipy.spatial import cKDTree
shape = sys.argv[1]
B = json.load(open('room1009/outfits/base.json')); H = json.load(open('chars/kay/hero_game.json'))
if shape == 'tee':                              # 기본 옷(흰 티·분홍 반바지, hero_game.json 안): 게임 몸에는 반바지 속 허벅지 면이 없어 밑단이 들리면 톱니로 보임 → python3 tools/dance_under_skin.py tee '+3,0,1.5,0.6'
    O = {'meshes': [m for m in H['meshes'] if m['name'] in ('tee', 'shorts')] + [{'name': 'skin', 'pos': [[0, 99, 0]] * 3, 'idx': [0, 1, 2], 'tex': 'body.jpg'}], 'hide': []}
else: O = json.load(open('chars/kay/outfits/%s.json' % shape))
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
dg2, ng = cKDTree(VG).query(VB); visT = set(tuple(sorted(f)) for f in FG[~hid])   # 세 점이 모두 보이는 게임 몸 위에 있어도, 그 삼각형 자체가 게임 몸에 없거나 숨겨졌으면 빠진 살이다(가는 틈으로 보였음)
inG = np.array([(dg2[f] < 2e-3).all() and tuple(sorted(ng[f])) in visT for f in FB])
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
    add = sys.argv[2].startswith('+'); bx = [float(v) for v in sys.argv[2].lstrip('+').split(',')]; z2 = (np.abs(cen[:, 0]) < bx[0]) & (cen[:, 1] > bx[1]) & (cen[:, 1] < bx[2])
    if len(bx) > 3:                             # 4번째 값: 세 점 모두 허벅지·종아리 몫이 이 값보다 큰 면만(치마 속 허벅지. 사타구니·엉덩이는 빼기)
        leg = [i for i, n in enumerate(bb) if n in ('thigh_l', 'thigh_r', 'calf_l', 'calf_r')]; z2 &= (WW * np.isin(WI, leg)).sum(1)[FB].min(1) > bx[3]
    zone = (zone & ~onG[FB].all(1) if add else np.zeros(len(FB), bool)) | (z2 & ~(np.zeros(len(FB), bool) if len(bx) > 4 and bx[4] else inG if len(bx) > 3 else onG[FB].all(1)))   # 5번째 값 1: 보이는 게임 몸과 겹치는 면도 채움(몸 톱니 가장자리에 가는 틈이 보일 때. offknit '+3,-2.5,0.49,0.5,1')
else: zone = zone & ~onG[FB].all(1)
if len(sys.argv) > 3:                            # 3번째 인자 'x,y,z': |x|<x, y보다 낮고 z보다 앞인 면은 빼기(가슴 앞: 채운 살이 드레스 앞판을 뚫고 나옴). 예: cocktail '+3,-0.3,1.18,0.6' 1.7,5.4,0.3
    ex = [float(v) for v in sys.argv[3].split(',')]; zone &= ~((np.abs(cen[:, 0]) < ex[0]) & (cen[:, 1] < ex[1]) & (cen[:, 1] > 2) & (cen[:, 2] > ex[2]))
keep = zone & np.array([tuple(sorted(f)) not in have for f in FB])
used = np.unique(FB[keep]); re = -np.ones(len(VB), int); re[used] = np.arange(len(used))
SI = np.vectorize(lambda x: remap[int(x)])(np.array(bm['skinIndex']).reshape(-1, 4)[used]); SW = np.array(bm['skinWeight'], float).reshape(-1, 4)[used]
out = {'meshes': [{'name': 'skin', 'under': True, 'pos': np.round(VB[used], 4).tolist(), 'uv': np.round(np.array(bm['uv'], float)[used], 4).tolist(), 'idx': re[FB[keep]].reshape(-1).tolist(),
                   'tex': sk['tex'], 'alpha': False, 'order': 0, 'skinIndex': SI.reshape(-1).tolist(), 'skinWeight': np.round(SW.reshape(-1), 4).tolist()}]}
p = 'chars/kay/outfits/%s_under.json' % shape; json.dump(out, open(p, 'w'), separators=(',', ':'))
print(p, '점', len(used), '삼각형', int(keep.sum()), 'skin 조각과 맞는 점', int(ok.sum()), '/', len(SP), 'ytop', round(float(ytop), 2))
