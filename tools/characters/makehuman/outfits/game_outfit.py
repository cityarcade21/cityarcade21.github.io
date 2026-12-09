# Room1009 옷을 게임 K(chars/kay/hero_game.json, 가벼운 몸 3,718점·뼈 55)에 맞춰 옮긴다(2026-12-06 K 의상 9, 사용자 선택: 운전석 K 옷 랜덤).
# python3 game_outfit.py room1009/outfits/base.json chars/kay/hero_game.json 옷.json 출력.json [최대점수]
#  게임 몸은 Room1009 몸에서 점을 골라 낸 것(3,718점 중 3,482점이 같은 자리·같은 uv)이고 티 밑 몸통(가슴·어깨·배)은 없다.
#  그래서 옷 자리는 그대로 두고(MOVE=1이면 예전 방식: 게임 몸 겉면까지 이동량을 옮기고 밀어냄, 몸통이 없어 가슴이 상자처럼 됨),
#  옷이 가리지 않는데 게임 몸에 없는 살(어깨·가슴 위 등)은 Room1009 몸에서 잘라 'skin' 조각으로 같이 넣는다(그림은 게임 body.jpg, uv 같음)
#  3) 뼈 번호를 이름으로 다시 매김(lowertwist → lowerarm), 점이 많으면 줄임(fast_simplification, 줄인 점의 uv·가중치는 가장 가까운 원래 점 것)
#  4) hide: Room1009 hide(몸 삼각형 [시작,개수] 줄)를 게임 몸 삼각형으로 바꿈(세 점이 모두 가려진 Room1009 몸 점에 가까우면 가림)
import json, sys, os
import numpy as np
from scipy.spatial import cKDTree

CL = float(os.environ.get('CL', '0.05'))      # 게임 몸에서 띄울 거리(모델 단위, 1 = 약 10cm)
SMN = int(os.environ.get('SMN', '10'))         # 이동량 고르게 하는 횟수

def tri_closest(p, a, b, c):
    # 점 p(n,3)와 삼각형 abc(n,3) 사이 가장 가까운 점(Ericson)
    ab, ac, ap = b - a, c - a, p - a
    d1 = (ab * ap).sum(1); d2 = (ac * ap).sum(1)
    bp = p - b; d3 = (ab * bp).sum(1); d4 = (ac * bp).sum(1)
    cp = p - c; d5 = (ab * cp).sum(1); d6 = (ac * cp).sum(1)
    va = d3 * d6 - d5 * d4; vb = d5 * d2 - d1 * d6; vc = d1 * d4 - d3 * d2
    den = va + vb + vc; den[den == 0] = 1e-12
    v = vb / den; w = vc / den
    res = a + ab * v[:, None] + ac * w[:, None]
    def put(m, val):
        res[m] = val[m]
    m = (d1 <= 0) & (d2 <= 0); put(m, a)
    m = (d3 >= 0) & (d4 <= d3); put(m, b)
    m = (d6 >= 0) & (d5 <= d6); put(m, c)
    vcm = (vc <= 0) & (d1 >= 0) & (d3 <= 0); t = d1 / np.where(d1 - d3 == 0, 1e-12, d1 - d3)
    put(vcm & ~((d1 <= 0) & (d2 <= 0)), a + ab * t[:, None])
    vbm = (vb <= 0) & (d2 >= 0) & (d6 <= 0); t = d2 / np.where(d2 - d6 == 0, 1e-12, d2 - d6)
    put(vbm & ~((d1 <= 0) & (d2 <= 0)), a + ac * t[:, None])
    vam = (va <= 0) & ((d4 - d3) >= 0) & ((d5 - d6) >= 0)
    t = (d4 - d3) / np.where((d4 - d3) + (d5 - d6) == 0, 1e-12, (d4 - d3) + (d5 - d6))
    put(vam, b + (c - b) * t[:, None])
    return res

class Surf:
    def __init__(s, V, F):
        s.V, s.F = V, F
        fn = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]])
        s.fn = fn / (np.linalg.norm(fn, axis=1, keepdims=True) + 1e-12)
        vn = np.zeros_like(V)
        for k in range(3): np.add.at(vn, F[:, k], fn)
        s.vn = vn / (np.linalg.norm(vn, axis=1, keepdims=True) + 1e-12)
        s.vt = [[] for _ in range(len(V))]
        for i, f in enumerate(F):
            for k in f: s.vt[k].append(i)
        s.tree = cKDTree(V)
    def closest(s, P, k=6):
        _, nn = s.tree.query(P, k=k)
        best = np.full(len(P), 1e9); bq = P.copy(); bn = np.zeros_like(P)
        for j in range(k):
            ts = [s.vt[i] for i in nn[:, j]]
            mx = max(len(t) for t in ts)
            for q in range(mx):
                idx = np.array([t[q] if q < len(t) else t[0] for t in ts])
                f = s.F[idx]
                c = tri_closest(P, s.V[f[:, 0]], s.V[f[:, 1]], s.V[f[:, 2]])
                d = np.linalg.norm(c - P, axis=1)
                m = d < best
                best[m] = d[m]; bq[m] = c[m]
                # 법선: 삼각형 세 점 법선을 섞은 것(면 경계에서 튀지 않게)
                nrm = s.vn[f].mean(1); bn[m] = nrm[m]
        bn /= (np.linalg.norm(bn, axis=1, keepdims=True) + 1e-12)
        return bq, bn, best

def body(M):
    b = next(m for m in M['meshes'] if m['name'] == 'body')
    return b, np.array(b['pos'], float), np.array(b['idx']).reshape(-1, 3)

def main():
    bp, hp, op, outp = sys.argv[1:5]
    maxv = int(sys.argv[5]) if len(sys.argv) > 5 else 0
    B = json.load(open(bp)); H = json.load(open(hp)); O = json.load(open(op))
    _, VB, FB = body(B); _, VH, FH = body(H)
    SH = Surf(VH, FH)
    # 1) Room1009 몸 → 게임 몸 이동량
    MOVE = os.environ.get('MOVE') == '1'
    q, _, dB = SH.closest(VB)
    DB = q - VB
    treeB = cKDTree(VB)
    hb = [b['name'] for b in H['bones']]; bb = [b['name'] for b in B['bones']]
    remap = {}
    for i, n in enumerate(bb):
        n2 = n.replace('lowertwist1_', 'lowerarm_').replace('lowertwist2_', 'lowerarm_').replace('lowertwist3_', 'lowerarm_')
        remap[i] = hb.index(n2)
    meshes = []
    for m in O['meshes']:
        P = np.array(m['pos'], float); F = np.array(m['idx']).reshape(-1, 3)
        d, nn = treeB.query(P, k=8)
        w = 1 / (d + 1e-3); w /= w.sum(1, keepdims=True)
        D = (DB[nn] * w[:, :, None]).sum(1)
        # 옷 면 위에서 고르게(이웃 평균)
        nb = [set() for _ in range(len(P))]
        for f in F:
            for a in f:
                nb[a].update(f)
        for _ in range(SMN if MOVE else 0):
            D = np.array([D[list(s)].mean(0) for s in nb])
        P2 = P + D if MOVE else P.copy()
        # 2) 밀어내기
        for _ in range(2 if MOVE else 0):
            c, n, _ = SH.closest(P2)
            sd = ((P2 - c) * n).sum(1)
            m_in = sd < CL
            P2[m_in] += n[m_in] * (CL - sd[m_in])[:, None]
        SI = np.array(m['skinIndex']).reshape(-1, 4); SW = np.array(m['skinWeight'], float).reshape(-1, 4)
        SI = np.vectorize(lambda x: remap[int(x)])(SI)
        # 앉았을 때 엉덩이·허벅지 위 옷이 갈라지지 않게: 엉덩이 둘레(y WY0~WY1) 옷 점의 뼈 가중치를 옷 면 위에서 고르게(WSM번)
        WSM = int(os.environ.get('WSM', '12'))
        if WSM:
            NB = len(hb); Wd = np.zeros((len(P), NB))
            for k in range(4): np.add.at(Wd, (np.arange(len(P)), SI[:, k]), SW[:, k])
            zone = (P[:, 1] > float(os.environ.get('WY0', '-2.5'))) & (P[:, 1] < float(os.environ.get('WY1', '1.8')))
            nbl = [list(s_) for s_ in nb] if 'nb' in dir() else None
            if nbl is None:
                nbs = [set() for _ in range(len(P))]
                for f in F:
                    for a in f: nbs[a].update(f)
                nbl = [list(s_) for s_ in nbs]
            zi = np.where(zone)[0]
            for _ in range(WSM):
                Wn = Wd.copy()
                for i in zi: Wn[i] = Wd[nbl[i]].mean(0)
                Wd = Wn
            top = np.argsort(-Wd[zi], axis=1)[:, :4]
            tw = np.take_along_axis(Wd[zi], top, 1); tw /= tw.sum(1, keepdims=True) + 1e-12
            SI[zi] = top; SW[zi] = tw
        UV = np.array(m['uv'], float)
        COL = np.array(m['col'], float) if m.get('col') else None
        # 3) 줄이기
        if maxv and len(P2) > maxv and m['name'] != 'skin':
            import fast_simplification as fs
            ratio = 1 - maxv / len(P2)
            P3, F3 = fs.simplify(P2.astype(np.float32), F.astype(np.int64), target_reduction=ratio, agg=7)
            _, near = cKDTree(P2).query(P3)
            P2, F = P3.astype(float), F3
            SI, SW, UV = SI[near], SW[near], UV[near]
            if COL is not None: COL = COL[near]
        nm = dict(m)
        nm['pos'] = np.round(P2, 4).tolist(); nm['idx'] = F.reshape(-1).astype(int).tolist()
        nm['uv'] = np.round(UV, 4).tolist()
        nm['skinIndex'] = SI.reshape(-1).astype(int).tolist(); nm['skinWeight'] = np.round(SW.reshape(-1), 4).tolist()
        if COL is not None: nm['col'] = np.round(COL, 3).tolist()
        nm.pop('n', None)
        meshes.append(nm)
    # 4) hide
    hidden = set()
    h = O.get('hide', [])
    killB = np.zeros(len(FB), bool)
    for i in range(0, len(h), 2): killB[h[i]:h[i] + h[i + 1]] = True
    visV = np.zeros(len(VB), bool); visV[FB[~killB].reshape(-1)] = True
    hidV = np.zeros(len(VB), bool); hidV[FB[killB].reshape(-1)] = True
    onlyHid = hidV & ~visV
    _, nh = treeB.query(VH, k=3)
    hv = onlyHid[nh].all(1)
    killH = hv[FH].all(1)
    # 옷 바로 안쪽에 있는 게임 몸 점도 가림(앉으면 엉덩이 살이 바지를 뚫고 나와서). 가까운 옷 점이 몸 법선 쪽(바깥)에 있어야 함
    OP = np.concatenate([np.array(m['pos'], float) for m in O['meshes'] if not m.get('alpha')])   # 비치는 조각은 빼고
    dd, oi = cKDTree(OP).query(VH)
    out_dir = ((OP[oi] - VH) * SH.vn).sum(1)
    cov = (dd < float(os.environ.get('COV', '0.35'))) & (out_dir > 0.6 * dd)
    killH = killH | cov[FH].all(1)
    runs = []; i = 0
    while i < len(killH):
        if killH[i]:
            j = i
            while j < len(killH) and killH[j]: j += 1
            runs += [i, j - i]; i = j
        else: i += 1
    # 5) 살 조각: 옷이 가리지 않고(Room1009 hide 밖) 게임 몸에 없는(게임 몸 겉면에서 GAPB보다 먼) Room1009 몸 삼각형
    GAPB = float(os.environ.get('GAPB', '0.05'))
    far = (dB > GAPB) & (VB[:, 1] > -3)   # 무릎 아래(게임은 신발)는 넣지 않음
    bm = next(m for m in B['meshes'] if m['name'] == 'body')
    # 옷 속에 묻힌 살은 빼기: 옷 점에 아주 가까운 살(안쪽)은 안 보이니 버림
    allP = np.concatenate([np.array(m['pos'], float) for m in O['meshes'] if not m.get('alpha')])   # 비치는 조각(망사 스타킹)은 살을 덮지 않음(2026-12-07 바니걸)
    dO, _ = cKDTree(allP).query(VB)
    # 삼각형 가운데·변 가운데도 게임 몸에서 먼지 봄(꼭짓점만 보면 게임 몸 구멍 가장자리 삼각형이 빠져 틈이 남)
    cen = VB[FB].mean(1); mids = [(VB[FB[:, a]] + VB[FB[:, b]]) / 2 for a, b in ((0, 1), (1, 2), (2, 0))]
    _, _, dc = SH.closest(np.concatenate([cen] + mids))
    dc = dc.reshape(4, -1).max(0)
    core = far[FB].any(1) | ((dc > float(os.environ.get('DC', '0.04'))) & (cen[:, 1] > -3))
    for _ in range(int(os.environ.get('RING', '2'))):   # 게임 몸 구멍 가장자리 틈을 덮게 한두 겹 넓힘
        vv = np.zeros(len(VB), bool); vv[FB[core].reshape(-1)] = True
        core = core | vv[FB].any(1)
    keepT = (~killB) & core
    # 옷이 덮는 살(옷과 INS 안쪽 거리)은 빼되, 경계에서 틈이 없게 한 겹 남김
    covered = dO < float(os.environ.get('INS', '0.12'))
    keepT &= ~covered[FB].all(1)
    if keepT.any():
        used = np.unique(FB[keepT]); re = -np.ones(len(VB), int); re[used] = np.arange(len(used))
        SP = VB[used]; SF = re[FB[keepT]]
        SU = np.array(bm['uv'], float)[used]
        SI = np.array(bm['skinIndex']).reshape(-1, 4)[used]; SW = np.array(bm['skinWeight'], float).reshape(-1, 4)[used]
        SI = np.vectorize(lambda x: remap[int(x)])(SI)
        meshes.append({'name': 'skin', 'pos': np.round(SP, 4).tolist(), 'uv': np.round(SU, 4).tolist(), 'idx': SF.reshape(-1).tolist(),
                       'tex': os.environ.get('SKINTEX', '../body.jpg'), 'alpha': False, 'order': 0, 'skinIndex': SI.reshape(-1).tolist(), 'skinWeight': np.round(SW.reshape(-1), 4).tolist()})
        print('살 조각 점', len(SP), '삼각형', len(SF))
    out = {'shape': O.get('shape'), 'meshes': meshes, 'hide': runs}
    # 몸 morph(Room1009 몸 점 번호)는 게임 몸에 맞지 않아 뺌
    json.dump(out, open(outp, 'w'), separators=(',', ':'))
    print(os.path.basename(op), '점', sum(len(m['pos']) for m in O['meshes']), '→', sum(len(m['pos']) for m in meshes),
          '삼각형', sum(len(m['idx']) // 3 for m in meshes), '가린 게임 몸 삼각형', int(killH.sum()), '/', len(FH),
          '크기', round(os.path.getsize(outp) / 1e6, 2), 'MB')

main()
