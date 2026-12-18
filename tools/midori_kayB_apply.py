#!/usr/bin/env python3
"""미도리 가슴 '케이 모양 B'를 게임 파일 전체에 반영 (2026-12-18 페이블34, 가슴 스킬 4가 넘김).
먼저 기본 모델로 새 몸을 만든다(옷 입은 모델은 숨긴 면 때문에 midori_kay_bust.py가 깨지므로 기본 모델 하나에서만):
  MPFB_DATA=<mpfb/data> python3 tools/characters/makehuman/outfits/kmorph.py chars/midori/midori_game.json t.json tools/characters/makehuman/midori/settings/bust_kay_B.json
  MPFB_DATA=<mpfb/data> python3 tools/midori_kay_bust.py t.json new.json 0.9
그다음:  MPFB_DATA=<mpfb/data> python3 tools/midori_kayB_apply.py new.json [--dry]
  - 몸(body, 14,517점): 점 번호가 같으므로 새 몸 - 옛 몸 이동량을 9개 모델에 그대로 더함(얼굴 구운 모델도 같음). 법선은 온전한 면으로 다시
  - 옷(모델 속 옷 + chars/midori/outfits/*.json + turtleneck_under.json): 가까운 몸 점 8개의 이동량(옷은 가슴 사이 골을 메운 이동량) + 고르게,
    새 몸에서 원래보다 안쪽으로 들어가면 원래 거리만큼 밀어냄. 살 조각(skin·under)·눈·눈썹·속눈썹·머리카락은 몸 이동량 그대로
  - 뼈: MakeHuman 골격 규칙(rig.game_engine.json의 관절 상자 가운데)에 같은 조절값을 넣어 이 몸 값으로 다시 계산한 이동량을 더함(CLAUDE.md 뼈 규칙)
  - 파일에 KAYB 표시를 남기고, 표시가 있으면 건너뜀(다시 돌려도 됨)
확인: python3 tools/body_size.py midori, python3 tools/bone_check.py chars/midori/midori_game.json
"""
import json, sys, os, glob, gzip, numpy as np
from scipy.spatial import cKDTree
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); CH = os.path.join(R, 'chars/midori')
MP = os.environ['MPFB_DATA']; DRY = '--dry' in sys.argv
SET = json.load(open(os.path.join(R, 'tools/characters/makehuman/midori/settings/bust_kay_B.json')))
E = lambda k, d: float(os.environ.get(k, d))
bodyof = lambda M: next(m for m in M['meshes'] if m['name'] == 'body')
arr = lambda m: np.array(m['pos'], float).reshape(-1, 3)

OLD = os.environ.get('OLD')        # 시험: OLD=<반영 전 chars/midori 폴더> ONLY=옷파일,… SUF=꼬리표 → outfits/_<꼬리표><이름>으로만 씀. PUSH=0 밀어내기 끔, TIGHT=메시,… 몸 이동량 그대로
SRCD = OLD or CH
M0 = json.load(open(os.path.join(SRCD, 'midori_game.json')))
if M0.get('KAYB'): print('이미 반영됨'); sys.exit(0)
b0 = bodyof(M0); P0 = arr(b0); P1 = arr(bodyof(json.load(open(sys.argv[1])))); F = np.array(b0['idx']).reshape(-1, 3)
D = P1 - P0; assert len(P0) == 14517 and np.isfinite(D).all()
bn = [b['name'] for b in M0['bones']]
I = np.array(b0['skinIndex']).reshape(-1, 4); W = np.array(b0['skinWeight'], float).reshape(-1, 4)


def weld_normals(Fx, G):
    fn = np.cross(G[Fx[:, 1]] - G[Fx[:, 0]], G[Fx[:, 2]] - G[Fx[:, 0]]); N = np.zeros_like(G)
    for i in range(3): np.add.at(N, Fx[:, i], fn)
    g = np.unique(np.round(G, 4), axis=0, return_inverse=True)[1].ravel(); a = np.zeros((g.max() + 1, 3)); np.add.at(a, g, N); N = a[g]
    return N / (np.linalg.norm(N, axis=1)[:, None] + 1e-12)


# 가슴 사이 골 메우기(bust_game_move.py와 같음): 옷이 골로 파고들지 않게
def bw(pref):
    sel = np.array([any(n.startswith(p) for p in pref) for n in bn]); return (W * sel[I]).sum(1)
trunk = (bw(('clavicle', 'upperarm', 'lowerarm', 'hand', 'thumb', 'index', 'middle', 'ring', 'pinky')) < .5) & (bw(('neck', 'head')) < .5)
def fill(P):
    Q = P.copy(); tk = trunk & (P[:, 2] > 0) & (P[:, 1] > 3.2) & (P[:, 1] < 5.5) & (np.abs(P[:, 0]) < 1.9); yb = np.round(P[:, 1] / .04).astype(int)
    for b_ in np.unique(yb[tk]):
        sel = np.nonzero(tk & (np.abs(yb - b_) <= 1))[0]; tgt = np.nonzero(tk & (yb == b_))[0]
        if len(sel) < 4: continue
        x = P[sel, 0]; z = P[sel, 2]; o = np.argsort(x); H = []
        for xi, zi in zip(x[o], z[o]):
            while len(H) >= 2 and (H[-1][0] - H[-2][0]) * (zi - H[-2][1]) - (H[-1][1] - H[-2][1]) * (xi - H[-2][0]) >= 0: H.pop()
            H.append((xi, zi))
        H = np.array(H); Q[tgt, 2] = np.maximum(P[tgt, 2], np.interp(P[tgt, 0], H[:, 0], H[:, 1]))
    return Q
DF = fill(P1) - fill(P0); tr0 = cKDTree(P0); tr1 = cKDTree(P1); N0 = weld_normals(F, P0); N1 = weld_normals(F, P1)
PT = P1[trunk]; NT = N1[trunk]; trT = cKDTree(PT); LIFT = os.environ.get('LIFT', 'bktop').split(','); LIFT_OFF = E('LIFT_OFF', .02)
def field(G, DD, K=8):
    d, j = tr0.query(G, K); w = 1 / (d + 1e-3) ** 2; w /= w.sum(1, keepdims=True); return (DD[j] * w[..., None]).sum(1)
def smooth(m, G, dG, n):
    Fx = np.array(m['idx']).reshape(-1, 3); g = np.unique(np.round(G, 4), axis=0, return_inverse=True)[1].ravel(); NG = g.max() + 1
    e = g[Fx]; e = np.concatenate([e[:, [0, 1]], e[:, [1, 2]], e[:, [2, 0]]]); e = np.unique(np.sort(e, 1), axis=0); e = e[e[:, 0] != e[:, 1]]
    dg = np.zeros((NG, 3)); c0 = np.zeros(NG); np.add.at(dg, g, dG); np.add.at(c0, g, 1); dg /= c0[:, None]
    for _ in range(n):
        a = np.zeros((NG, 3)); c = np.zeros(NG); np.add.at(a, e[:, 0], dg[e[:, 1]]); np.add.at(a, e[:, 1], dg[e[:, 0]]); np.add.at(c, e[:, 0], 1); np.add.at(c, e[:, 1], 1)
        dg = dg + (a / np.maximum(c, 1)[:, None] - dg) * .5
    return dg[g]
def renorm(m, G, G2):
    if not m.get('n') or len(m['n']) != G.size: return
    Fx = np.array(m['idx']).reshape(-1, 3); Nf = np.array(m['n'], float).reshape(-1, 3)
    N2 = Nf + (weld_normals(Fx, G2) - weld_normals(Fx, G)); m['n'] = np.round(N2 / (np.linalg.norm(N2, axis=1)[:, None] + 1e-12), 4).ravel().tolist()
def put(m, G2):
    G2 = np.round(G2, 5); m['pos'] = G2.tolist() if isinstance(m['pos'][0], list) else G2.ravel().tolist()

FLESH = ('skin', 'crossSkin', 'under', 'eyes', 'brows', 'lashes', 'bktop')     # bktop: 몸에 붙는 옷이라 몸 이동량 그대로(골 메움·밀어내기는 옆 끈을 더 찢음)
def move_mesh(m):
    G = arr(m)
    if m['name'] == 'body':
        assert len(G) == len(P0); G2 = G + D
        if m.get('n'):       # 법선: 온전한 면(기본 모델)으로 잰 변화량을 더함(옷 입은 모델은 숨긴 면이 빠져 있음)
            Nf = np.array(m['n'], float).reshape(-1, 3) + (weld_normals(F, G2) - weld_normals(F, G))
            m['n'] = np.round(Nf / (np.linalg.norm(Nf, axis=1)[:, None] + 1e-12), 4).ravel().tolist()
        put(m, G2); return 0.
    if m['name'] in FLESH or m['name'].startswith('hair') or m['name'] in os.environ.get('TIGHT', '').split(','):
        dG = smooth(m, G, field(G, D), 3); G2 = G + dG
        if m['name'] in LIFT:          # 살에 묻힌 얇은 옷(비키니 톱 옆 끈): 몸통 겉에서 LIFT_OFF만큼 띄움(팔 점은 빼고 잼), 띄운 양은 고르게
            for _ in range(4):
                _, j = trT.query(G2); off = ((G2 - PT[j]) * NT[j]).sum(1); need = np.where((off < LIFT_OFF) & (np.linalg.norm(G2 - PT[j], axis=1) < .3), LIFT_OFF - off, 0)
                G2 = G2 + smooth(m, G2, need[:, None] * NT[j], 1) * 1.6
    else:
        dG = smooth(m, G, field(G, DF), int(E('SMN', 12))); G2 = G + dG
        d0, j = tr0.query(G); off0 = ((G - P0[j]) * N0[j]).sum(1); near = d0 < .5
        for _ in range(3 if E('PUSH', 1) else 0):
            _, j = tr1.query(G2); off = ((G2 - P1[j]) * N1[j]).sum(1); want = np.minimum(off0, .1)
            push = near & (off < want) & (np.linalg.norm(G2 - P1[j], axis=1) < .5); G2[push] += ((want - off)[push])[:, None] * N1[j][push]
    renorm(m, G, G2); put(m, G2); return float(np.linalg.norm(G2 - G, axis=1).max())


# 뼈: 관절 상자 가운데의 이동량(kmorph.py와 같은 조절값·배율)
V = []; grp = {}; g = None; SRC = []; key = {}
for l in open(MP + '/3dobjs/base.obj'):
    t = l.split()
    if not t: continue
    if t[0] == 'v': V.append([float(x) for x in t[1:4]])
    elif t[0] == 'g': g = t[1]
    elif t[0] == 'f':
        for c in t[1:]:
            vi = int(c.split('/')[0]) - 1; grp.setdefault(g, set()).add(vi)
            if g == 'body':
                ti = int(c.split('/')[1]) - 1 if len(c.split('/')) > 1 and c.split('/')[1] else -1
                if (vi, ti) not in key: key[(vi, ti)] = len(SRC); SRC.append(vi)
V = np.array(V); SRC = np.array(SRC); assert len(SRC) == len(P0)
s = (P0[:, 1].max() - P0[:, 1].min()) / (V[SRC][:, 1].max() - V[SRC][:, 1].min())
DV = np.zeros_like(V)
for name, w in SET['targets'].items():
    idx = []; d = []
    for line in gzip.open(MP + '/targets/' + name + '.target.gz', 'rt'):
        t = line.split()
        if len(t) == 4 and not line.startswith('#'): idx.append(int(t[0])); d.append([float(x) for x in t[1:]])
    if idx: DV[np.array(idx)] += w * np.array(d)
RIG = json.load(open(MP + '/rigs/standard/rig.game_engine.json'))
def jd(e):
    assert e['strategy'] == 'CUBE', e
    return DV[sorted(grp[e['cube_name']])].mean(0) * s
BD = {n: (jd(r['head']), jd(r['tail'])) for n, r in RIG.items() if n != 'Root'}
for n in list(BD):          # 좌우 같게(이동량도 거울)
    if n.endswith('_l') and n[:-2] + '_r' in BD:
        for k in (0, 1):
            a = (BD[n][k] + BD[n[:-2] + '_r'][k] * [-1, 1, 1]) / 2; BD[n][k][:] = a; BD[n[:-2] + '_r'][k][:] = a * [-1, 1, 1]
print('뼈 이동(단위) 가장 큰 것:', sorted(((round(float(np.linalg.norm(v[0])), 3), n) for n, v in BD.items()), reverse=True)[:6])

files = sorted(glob.glob(CH + '/*_game.json')) + sorted(glob.glob(CH + '/outfits/*.json')) + [CH + '/turtleneck_under.json']
if OLD: files = [OLD + '/outfits/' + n for n in os.environ['ONLY'].split(',')]
for f in files:
    M = M0 if f.endswith('/midori_game.json') else json.load(open(f))
    if not isinstance(M, dict) or 'meshes' not in M or M.get('KAYB'): continue
    mx = max([move_mesh(m) for m in M['meshes'] if m.get('pos')] + [0])
    for b in M.get('bones', []):
        if b['name'] in BD:
            b['head'] = np.round(np.array(b['head']) + BD[b['name']][0], 5).tolist(); b['tail'] = np.round(np.array(b['tail']) + BD[b['name']][1], 5).tolist()
    M['KAYB'] = dict(at='2026-12-18', set='bust_kay_B.json', S=SET['kay_bust_S'])
    print(os.path.relpath(f, R), '옷 최대 이동 %.3f' % mx)
    if OLD: f = CH + '/outfits/_' + os.environ.get('SUF', 'x') + os.path.basename(f)
    if not DRY: json.dump(M, open(f, 'w'), separators=(',', ':'))
