"""게임 몸 발 채우기(2026-12-18 몸채우기1, 사용자 "잘린 부분 싹다 채우고 저런 숫자 다 삭제").

build.py가 운동화 옷의 delete_verts대로 신발 속 몸을 지워서, 게임 몸(chars/<id>/*_game.json의 body)이
발목 위에서 잘려 있었다. 이 도구는 발 있는 몸(기본: room1009/outfits/base.json, 케이 촘촘한 몸)의
발목 아래를 가져와 대상 몸의 잘린 테두리에 이어 붙인다.

  python3 tools/body_feet_fill.py <대상.json> [--donor 발있는몸.json] [--keep 0.35] [--dry]

- 대응: 메이크휴먼 몸은 UV가 같으므로 대상 테두리 점 ↔ 기증 몸 점을 UV로 찾음(대상은 기증 몸을 줄인 것이라 점이 부분집합)
- 기증 몸에서 대상 테두리를 잇는 최단 경로(고리)를 찾고, 고리 아래(발 쪽)를 떼어 냄
- 떼어 낸 발을 pyfqmr로 줄임(--keep 비율, 테두리는 그대로) → 대상의 foot 뼈(머리→꼬리)에 맞춰 회전·배율,
  테두리 어긋남은 테두리 가까이에서만 펴 줌(같은 인물이면 거의 0)
- 대상의 긴 테두리 변과 기증 고리의 촘촘한 점 사이 틈은 부채꼴 삼각형으로 메움
- 새 점은 body.pos 등 맨 뒤에 붙이고, 새 삼각형은 body.idx가 아니라 body.feetIdx에 따로 둠(사용자 선택 1, 2026-12-18):
  게임은 idx만 그리므로 신발 속 발이 운동화 앞코를 뚫고 나오지 않고, 옷 hide 번호도 그대로임.
  발을 보여야 할 때(신발 없이)는 그리는 쪽에서 idx에 feetIdx를 더하면 됨. 발바닥 높이는 body.pos의 가장 낮은 y
- 이미 채운 몸(body.feetIdx 있음)은 먼저 원래대로 되돌린 뒤 다시 채움(body.feet0에 원래 점 개수)
준비물: pip install scipy pyfqmr
"""
import json, sys, os, glob, argparse, heapq
import numpy as np
from collections import Counter, defaultdict
from scipy.spatial import cKDTree

ap = argparse.ArgumentParser()
ap.add_argument('target'); ap.add_argument('--donor', default='room1009/outfits/base.json')
ap.add_argument('--keep', type=float, default=0.35); ap.add_argument('--dry', action='store_true')
A = ap.parse_args()

def body(d): return [m for m in d['meshes'] if m['name'] == 'body'][0]
TJ = json.load(open(A.target)); DJ = json.load(open(A.donor))
T = body(TJ); D = body(DJ)
if 'feetIdx' in T:   # 다시 채우기: 원래대로 되돌림
    nv0 = T['feet0']
    for k, s in (('pos', 1), ('uv', 1), ('n', 3), ('skinIndex', 4), ('skinWeight', 4)): T[k] = T[k][:nv0 * s]
    del T['feetIdx']; del T['feet0']
PT = np.array(T['pos'], float); UT = np.array(T['uv'], float); IT = np.array(T['idx']).reshape(-1, 3)
PD = np.array(D['pos'], float); UD = np.array(D['uv'], float); ID = np.array(D['idx']).reshape(-1, 3)
nv0, nt0 = len(PT), len(IT)

def weld(P):
    """같은 자리 점 묶기(반올림은 -4.10005/-4.09995처럼 경계에서 갈라져 이음새로 발 영역이 샜음 → 거리로 묶음)"""
    par = np.arange(len(P))
    def fd(x):
        while par[x] != x: par[x] = par[par[x]]; x = par[x]
        return x
    for a, b in cKDTree(P).query_pairs(2e-4): par[fd(a)] = fd(b)
    r = np.array([fd(i) for i in range(len(P))]); _, inv = np.unique(r, return_inverse=True); return inv.ravel()
WT = weld(PT); WD = weld(PD)

# 1) 대상 테두리(위치로 붙인 뒤 한 번만 쓰인 변) 중 다리 아래쪽 → 고리
c = Counter()
for f in WT[IT]:
    for a, b in ((f[0], f[1]), (f[1], f[2]), (f[2], f[0])): c[(min(a, b), max(a, b))] += 1
rep = {}
for i in range(len(PT)): rep.setdefault(WT[i], i)
knee = min(b['head'][1] for b in TJ['bones'] if b['name'] in ('calf_l', 'calf_r'))
bnd = [e for e, n in c.items() if n == 1 and PT[rep[e[0]], 1] < knee and PT[rep[e[1]], 1] < knee]
# 테두리를 고리로 잇지 않고 변 묶음으로 씀(메이는 테두리가 8자로 꼬여 고리 하나로는 발을 막지 못했음, 나비스·올드킹은 고리가 끊겨 있음)
sides = defaultdict(list)
for e in bnd: sides[np.sign(PT[rep[e[0]], 0] + PT[rep[e[1]], 0])].append(e)
print('대상 테두리 변', {('+' if k > 0 else '-'): len(v) for k, v in sides.items()}, '바닥', round(PT[:, 1].min(), 3))
if len(sides) != 2: sys.exit('다리 두 쪽 테두리를 못 찾음 — 멈춤(보고 필요)')

# 2) 대상 점 → 기증 점(UV, 같은 쪽 x 부호)
tu = cKDTree(UD)
def t2d(i):
    ds, js = tu.query(UT[i], k=6, distance_upper_bound=2e-3)
    js = [j for d_, j in zip(ds, js) if np.isfinite(d_)]
    if not js: raise SystemExit('UV 대응 실패 %d' % i)
    js.sort(key=lambda j: (np.sign(PD[j, 0]) != np.sign(PT[i, 0]) if abs(PT[i, 0]) > .05 else 0, np.linalg.norm(UD[j] - UT[i])))
    return js[0]

# 기증 몸 그래프(위치로 붙임)
gD = defaultdict(dict)
for f in WD[ID]:
    for a, b in ((f[0], f[1]), (f[1], f[2]), (f[2], f[0])):
        if a == b: continue
        rd = {}
for i in range(len(PD)): rd.setdefault(WD[i], i)
PW = np.zeros((WD.max() + 1, 3))
for w, i in rd.items(): PW[w] = PD[i]
for f in WD[ID]:
    for a, b in ((f[0], f[1]), (f[1], f[2]), (f[2], f[0])):
        if a != b: gD[a][b] = gD[b][a] = np.linalg.norm(PW[a] - PW[b])
def path(a, b):
    dist = {a: 0}; pr = {}; h = [(0, a)]
    while h:
        d_, u = heapq.heappop(h)
        if u == b: break
        if d_ > dist[u] or d_ > 3: continue
        for v, w in gD[u].items():
            if d_ + w < dist.get(v, 1e9): dist[v] = d_ + w; pr[v] = u; heapq.heappush(h, (d_ + w, v))
    out = [b]
    while out[-1] != a: out.append(pr[out[-1]])
    return out[::-1]

# 3) 다리마다: 기증 고리, 발 쪽 삼각형(면을 따라 퍼지되 고리 변은 넘지 않음)
eTri = defaultdict(list)
for t, fw in enumerate(WD[ID]):
    for a, b in ((fw[0], fw[1]), (fw[1], fw[2]), (fw[2], fw[0])): eTri[(min(a, b), max(a, b))].append(t)
regions = []
fans = []
for side, Es in sides.items():
    chords = []; wall = set(); ring = set()
    for ea, eb in Es:
        ta, tb = rep[ea], rep[eb]
        p = path(WD[t2d(ta)], WD[t2d(tb)]); chords.append((ta, tb, p)); ring |= set(p)
        for a, b in zip(p, p[1:]): wall.add((min(a, b), max(a, b)))
    cand = [t for t in range(len(ID)) if np.sign(PW[WD[ID[t]], 0].mean()) == side]
    start = min(cand, key=lambda t: PW[WD[ID[t]], 1].mean())
    def flood(cap):
        Rt = {start}; st = [start]
        while st:
            t = st.pop(); fw = WD[ID[t]]
            for a, b in ((fw[0], fw[1]), (fw[1], fw[2]), (fw[2], fw[0])):
                e = (min(a, b), max(a, b))
                if e in wall: continue
                for u in eTri[e]:
                    if u not in Rt and PW[WD[ID[u]], 1].max() <= cap: Rt.add(u); st.append(u)
        return Rt
    Rt = flood(1e9)
    if len(Rt) > len(ID) * .3:
        # 테두리가 다리를 한 바퀴 감싸지 않음(메이: 장화 위 다리가 조각만 남음) → 테두리 가장 낮은 높이 아래만 채움(신발 속, 그리지 않음)
        cap = min(PW[w, 1] for c_ in chords for w in c_[2]) + 1e-4
        Rt = flood(cap); print('    테두리가 닫히지 않아 높이', round(cap, 3), '아래만')
    if len(Rt) > len(ID) * .3: sys.exit('발 영역이 너무 큼(고리가 닫히지 않음) — 멈춤')
    # 발 영역에 닿는 테두리 변만(옷 속에 숨긴 다른 구멍 테두리는 뺌)
    chords = [c_ for c_ in chords if any(any(u in Rt for u in eTri[(min(a, b), max(a, b))]) for a, b in zip(c_[2], c_[2][1:]))]
    Lt = sorted(set(x for c_ in chords for x in c_[:2])); Ld = [WD[t2d(i)] for i in Lt]
    regions.append((sorted(Rt), Lt, Ld, chords))
    print('  다리', '+' if side > 0 else '-', '테두리 변', len(chords), '/', len(Es), '기증 고리 점', len(ring), '발 삼각형', len(Rt))

# 4) 기증 발 조각 → 줄이기(테두리 그대로) → 꼭짓점마다 원래 삼각형에서 UV·무게·법선을 가져옴
import pyfqmr
names_D = [b['name'] for b in DJ['bones']]; par_D = {b['name']: b['parent'] for b in DJ['bones']}
names_T = [b['name'] for b in TJ['bones']]
def bmap(j):
    n = names_D[j]
    while n and n not in names_T: n = par_D.get(n, '')
    return names_T.index(n) if n else 0
SI = np.array(D['skinIndex']).reshape(-1, 4); SW = np.array(D['skinWeight']).reshape(-1, 4)
ND = np.array(D['n']).reshape(-1, 3)
bone = {b['name']: b for b in TJ['bones']}; boneD = {b['name']: b for b in DJ['bones']}
addP = []; addU = []; addN = []; addS = []; addW = []; addT = []
tpos = {}   # 대상 점: 위치 키 → 대상 점들(UV 이음 때문에 여러 개)
for i in range(nv0): tpos.setdefault(WT[i], []).append(i)
def bary(p, a, b, c):
    v0, v1, v2 = b - a, c - a, p - a
    d00, d01, d11, d20, d21 = v0 @ v0, v0 @ v1, v1 @ v1, v2 @ v0, v2 @ v1
    den = d00 * d11 - d01 * d01 + 1e-12
    v = (d11 * d20 - d01 * d21) / den; w = (d00 * d21 - d01 * d20) / den
    return np.array([1 - v - w, v, w])
for Rt, Lt, Ld, chords in regions:
    tris = ID[Rt]
    vs = sorted(set(v for f in tris for v in f)); vi = {v: k for k, v in enumerate(vs)}
    V = PD[vs]; F = np.array([[vi[v] for v in f] for f in tris])   # 원래 점 그대로(UV 이음이 테두리가 되어 줄여도 섬을 넘는 삼각형이 안 생김)
    s = pyfqmr.Simplify(); s.setMesh(V, F)
    s.simplify_mesh(target_count=max(40, int(len(F) * A.keep)), preserve_border=True, verbose=False, aggressiveness=5)
    V2, F2, _ = s.getMesh(); print('    줄이기', len(V), len(F), '→', len(V2), len(F2))
    side = 'l' if np.sign(PT[Lt, 0].mean()) > 0 else 'r'
    hD = np.array(boneD['foot_' + side]['head']); tD = np.array(boneD['foot_' + side]['tail'])
    hT = np.array(bone['foot_' + side]['head']); tT = np.array(bone['foot_' + side]['tail'])
    a = (tD - hD); b = (tT - hT); sc = np.linalg.norm(b) / np.linalg.norm(a); a /= np.linalg.norm(a); b /= np.linalg.norm(b)
    v = np.cross(a, b); cth = a @ b
    K = np.array([[0, -v[2], v[1]], [v[2], 0, -v[0]], [-v[1], v[0], 0]])
    Rm = np.eye(3) + K + K @ K / (1 + cth)
    X = lambda p: hT + sc * (p - hD) @ Rm.T
    ringT = np.array([PT[i] for i in Lt]); ringD = np.array([PW[w] for w in Ld]); dlt = ringT - X(ringD)
    rt = cKDTree(ringD); fl = 0.35 * np.linalg.norm(tT - hT)
    def place(p):
        dd, jj = rt.query(p, k=min(4, len(ringD))); w_ = 1 / (dd + 1e-4) ** 2; w_ /= w_.sum()
        return X(p) + np.exp(-(dd[0] / fl) ** 2) * (w_ @ dlt[jj])
    Q = np.array([place(p) for p in V2])
    tc = cKDTree(PD[tris].mean(1))
    dLt = list(Lt); dkt = cKDTree(np.array([PW[w] for w in Ld]))   # 대상 테두리 점 자리
    def dkey_get(p):
        d_, j = dkt.query(p); return dLt[j] if d_ < 2e-4 else None
    vid = {}
    # UV 섬(원래 점 번호로 이어진 삼각형 묶음): 이음새 너머로 UV를 끌어오지 않게
    par = list(range(len(tris)))
    def fd(x):
        while par[x] != x: par[x] = par[par[x]]; x = par[x]
        return x
    byv = defaultdict(list)
    for t, f in enumerate(tris):
        for v in f: byv[v].append(t)
    for ts in byv.values():
        for t in ts[1:]: par[fd(t)] = fd(ts[0])
    isl = np.array([fd(t) for t in range(len(tris))])
    def vert(k, t0, p):
        """조각 점 k를 원래 삼각형 t0의 UV 섬 안에서 가장 가까운 삼각형으로 만든 꼭짓점 번호(같은 자리·같은 UV면 하나로)"""
        _, cs = tc.query(p, k=24); cl = []
        uc0 = UD[tris[t0]].mean(0)
        for t in list(cs) + [t0]:
            if isl[t] != isl[t0]: continue
            f = tris[t]; bc = np.clip(bary(p, PD[f[0]], PD[f[1]], PD[f[2]]), 0, None); bc /= bc.sum()
            cl.append((np.linalg.norm(bc @ PD[f] - p), np.linalg.norm(UD[f].mean(0) - uc0), f, bc))
        dm = min(c[0] for c in cl)
        # 섬 안에 칼집(같은 섬의 두 가장자리가 만나는 이음새)이 있어 같은 자리에 UV가 둘일 수 있음 → 가까운 것 중 UV가 t0에 가까운 삼각형
        _, _, f, bc = min((c for c in cl if c[0] <= dm + 0.02), key=lambda c: c[1])
        uv = bc @ UD[f]
        i = dkey_get(p)
        if i is not None:   # 대상 테두리 점: UV가 같은 대상 점이 있으면 그대로 씀
            c_ = min(tpos[WT[i]], key=lambda c_: np.linalg.norm(UT[c_] - uv))
            if np.abs(UT[c_] - uv).max() < 0.01: return c_
            # 테두리가 UV 이음새이기도 함(다리 섬 ↔ 발 섬): 같은 자리·같은 뼈 무게로 발 섬 UV 점을 새로 만듦(틈 안 생김)
            key = ('T', c_)
            for u2, j2 in vid.get(key, []):
                if np.abs(u2 - uv).max() < 0.01: return j2
            addP.append(PT[c_]); addU.append(uv); addN.append(np.array(T['n'][3 * c_:3 * c_ + 3]))
            addS.append(T['skinIndex'][4 * c_:4 * c_ + 4]); addW.append(T['skinWeight'][4 * c_:4 * c_ + 4])
            vid.setdefault(key, []).append((uv, nv0 + len(addP) - 1)); return nv0 + len(addP) - 1
        for u2, j2 in vid.get(k, []):
            if np.abs(u2 - uv).max() < 0.01: return j2   # 같은 UV 섬

        nn = Rm @ (bc @ ND[f]); nn /= np.linalg.norm(nn) + 1e-9
        acc = defaultdict(float)
        for j, wj in zip(f, bc):
            for q in range(4):
                if SW[j, q] > 0: acc[bmap(SI[j, q])] += max(wj, 0) * SW[j, q]
        top = sorted(acc.items(), key=lambda x: -x[1])[:4]; tot = sum(x[1] for x in top) or 1
        top += [(0, 0.0)] * (4 - len(top))
        addP.append(Q[k]); addU.append(uv); addN.append(nn); addS.append([x[0] for x in top]); addW.append([x[1] / tot for x in top])
        vid.setdefault(k, []).append((uv, nv0 + len(addP) - 1)); return nv0 + len(addP) - 1
    def near_tri(c):
        _, cs = tc.query(c, k=8)
        best = None
        for t in cs:
            f = tris[t]; bc = bary(c, PD[f[0]], PD[f[1]], PD[f[2]])
            pr = bc @ PD[f]; d_ = np.linalg.norm(pr - c) + (0 if bc.min() >= -1e-3 else 1 + -bc.min())
            if best is None or d_ < best[0]: best = (d_, t)
        return best[1]
    for f in F2:
        t = near_tri(V2[f].mean(0))
        addT.append([vert(k, t, V2[k]) for k in f])
    # 틈 메우기: 대상 긴 변(a,b) ↔ 기증 경로 a..b
    for ta, tb, p in chords:
        if len(p) < 3: continue
        mids = []
        for w in p[1:-1]:
            k = np.where(np.linalg.norm(V2 - PW[w], axis=1) < 2e-4)[0]
            if not len(k): break
            k = k[0]; mids.append(vert(k, near_tri(V2[k]), V2[k]))
        else:
            seq = [ta] + mids + [tb]
            for j in range(1, len(seq) - 1): addT.append([ta, seq[j], seq[j + 1]])
            fans.append(len(seq)); continue
        print('    경고: 고리 점이 줄이기에서 사라짐')
# 감기 방향: 새 삼각형 법선이 점 법선과 같은 쪽이 되게
AP = np.vstack([PT, np.array(addP)]); AN = np.vstack([np.array(T['n']).reshape(-1, 3), np.array(addN)])
US = np.vstack([UT, np.array(addU)])
bad = sum(np.ptp(US[t], 0).max() > .05 for t in addT); print('UV 섬을 넘는 새 삼각형', bad)
fix = 0
for t in addT:
    nf = np.cross(AP[t[1]] - AP[t[0]], AP[t[2]] - AP[t[0]])
    if nf @ (AN[t[0]] + AN[t[1]] + AN[t[2]]) < 0: t[1], t[2] = t[2], t[1]; fix += 1
# 이음새 법선: 대상 테두리 점(잘린 테두리라 법선이 바깥으로 기울어 띠처럼 밝게 보였음)과 새 점은 위아래 면을 모두 써서 다시 계산
AP = np.vstack([PT, np.array(addP)]); AN = np.vstack([np.array(T['n']).reshape(-1, 3), np.array(addN)])
WA = weld(AP); allT = np.vstack([IT, np.array(addT)])
ringw = set(WA[i] for R_ in regions for i in R_[1]) | set(WA[nv0:])
acc = defaultdict(lambda: np.zeros(3))
for f in allT:
    if not any(WA[v] in ringw for v in f): continue
    nf = np.cross(AP[f[1]] - AP[f[0]], AP[f[2]] - AP[f[0]])
    for v in f: acc[WA[v]] += nf
for i in range(len(AP)):
    if WA[i] in ringw and WA[i] in acc: AN[i] = acc[WA[i]] / (np.linalg.norm(acc[WA[i]]) + 1e-9)
T['n'] = [round(float(x), 4) for x in AN[:nv0].ravel()]; addN = list(AN[nv0:])
print('새 점', len(addP), '새 삼각형', len(addT), '(틈 메움 부채', len(fans), ', 뒤집음', fix, ')', '새 바닥', round(min(p[1] for p in addP), 3))
if A.dry: sys.exit()
r4 = lambda x: [round(float(y), 4) for y in x]
T['pos'] += [r4(p) for p in addP]; T['uv'] += [r4(u) for u in addU]
for nn in addN: T['n'] += r4(nn)
for s_ in addS: T['skinIndex'] += [int(x) for x in s_]
for w_ in addW: T['skinWeight'] += r4(w_)
T['feetIdx'] = [int(x) for t in addT for x in t]; T['feet0'] = nv0
json.dump(TJ, open(A.target, 'w'), separators=(',', ':'))
print('저장', A.target)
