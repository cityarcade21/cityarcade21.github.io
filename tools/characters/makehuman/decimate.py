# 게임용으로 모델 가볍게 하기 (삼각형 1만 개 이하 목표)
# python3 decimate.py 입력.json 출력.json
# 1) 이·혀와 표정(모양 바꾸기 자료) 빼기: 게임에서는 무표정, 입 다문 얼굴로 고정  2) 옷·신발·모자 속에 가려진 몸 면 지우기  3) 메시마다 목표 개수까지 QEM 반쪽 모서리 합치기
# 반쪽 모서리 합치기는 원래 점 하나를 이웃 점으로 옮겨 붙이는 방식이라, 남는 점의 뼈대 무게·그림 좌표·표정 값이 그대로다.
# 그림 이음매(같은 자리에 점이 둘 이상)와 열린 가장자리 점은 움직이지 않는다.
# 4) 몸과 티셔츠만(NORMAL_MESHES), 줄이기 전 원본에서 잰 빛 방향(법선)을 점마다 'n'에 남긴다. 줄인 모델로 다시 재면 볼·턱에 면 자국이 남아서다.
#    (모자·머리카락에 쓰면 모자 챙 아래가 밝게 떠서 뺐다)
# 5) 모자 밑, 머리카락이 HAIR_LAYERS겹 이상 덮은 뒷머리·정수리 면도 지운다. 이 머리카락은 한 겹이라 기본값 2에서는
#    지워지는 면이 없다. 1로 하면 1,839면을 더 지우지만 머리카락 사이로 속이 비쳐서 쓰지 않는다(2026-12-04 확인).
import json, sys, heapq, os
import numpy as np

SRC, DST = sys.argv[1], sys.argv[2]
TARGET = json.loads(os.environ.get('TARGET', '{}')) or {
    'body': 5590, 'eyes': 320, 'brows': 192, 'lashes': 368, 'shorts': 360, 'tee': 920,
    'shoes': 480, 'hair': 1160, 'cap': 600}
DROP = set(os.environ.get('DROP', 'teeth,tongue').split(','))
HEADY = float(os.environ.get('HEADY', '6.75'))  # 이 높이(0.1m 단위)보다 위(목 위)의 몸 점은
_kw = os.environ.get('KEEPW', '').split(':')   # 'cloth:4.3:200' = cloth 조각에서 y가 4.3보다 위인 앞쪽 점은 합치는 비용 200배(2026-12-17 메이4: V깃 그림선이 들쭉날쭉)
KEEPW = (_kw[0], float(_kw[1]), float(_kw[2])) if len(_kw) == 3 else None
FACEW = float(os.environ.get('FACEW', '400'))   # 합치는 비용을 이만큼 크게 봐서 얼굴 모양을 지킨다
HIDE = float(os.environ.get('HIDE', '0.4'))  # 몸 점에서 바깥으로 이 거리(0.1m 단위) 안에 옷 면이 있으면 가려진 것으로 본다
HAIR_HIDE = float(os.environ.get('HAIR_HIDE', '0.8'))  # 머리카락은 두피에서 조금 떠 있어서 더 멀리까지 본다
HAIR_LAYERS = int(os.environ.get('HAIR_LAYERS', '2'))  # 머리카락은 비치는 곳이 있어 이만큼 겹쳐야 가려진 것으로 본다

M = json.load(open(SRC))
meshes = [m for m in M['meshes'] if m['name'] not in DROP]


def tri_normals(P, F):
    n = np.cross(P[F[:, 1]] - P[F[:, 0]], P[F[:, 2]] - P[F[:, 0]])
    l = np.linalg.norm(n, axis=1, keepdims=True)
    return n / np.maximum(l, 1e-12), l[:, 0]


def smooth_normals(m):
    """같은 자리 점(그림 이음매)을 한 점으로 보고 면 넓이로 가중한 법선. 이음매에 줄이 생기지 않는다."""
    P = np.array(m['pos']); F = np.array(m['idx']).reshape(-1, 3)
    N, A = tri_normals(P, F)
    key = {}; g = np.array([key.setdefault(tuple(p), len(key)) for p in np.round(P, 4)])
    G = np.zeros((len(key), 3))
    for k in range(3): np.add.at(G, g[F[:, k]], N * A[:, None])
    G /= np.maximum(np.linalg.norm(G, axis=1, keepdims=True), 1e-12)
    return G[g]


def build(covers):
    T = np.concatenate([np.array(c['pos'])[np.array(c['idx']).reshape(-1, 3)] for c in covers])
    grid = {}
    for i, q in enumerate(np.floor(T.mean(1) / 0.6).astype(int)): grid.setdefault(tuple(q), []).append(i)
    return T, grid


def ray_hits(p, d, T, grid, far, reach):
    k = np.floor(p / 0.6).astype(int); cand = []
    for dx in range(-reach, reach+1):
        for dy in range(-reach, reach+1):
            for dz in range(-reach, reach+1): cand += grid.get((k[0]+dx, k[1]+dy, k[2]+dz), [])
    if not cand: return 0
    t = T[cand]; e1 = t[:, 1]-t[:, 0]; e2 = t[:, 2]-t[:, 0]
    h = np.cross(d, e2); a = (e1*h).sum(1); ok = np.abs(a) > 1e-9; f = 1/np.where(ok, a, 1)
    s_ = p - t[:, 0]; u = f*(s_*h).sum(1); q = np.cross(s_, e1); v = f*(q*d).sum(1); tt = f*(e2*q).sum(1)
    return int((ok & (u >= 0) & (v >= 0) & (u+v <= 1) & (tt > -0.02) & (tt < far)).sum())


def remove_hidden_body(body, covers, hair):
    P = np.array(body['pos']); F = np.array(body['idx']).reshape(-1, 3)
    VN = np.array(body['n'])
    T, grid = build(covers) if covers else (None, None); TH, gridH = build(hair) if hair else (None, None)
    hidden = np.zeros(len(P), bool)
    for i, (p, d) in enumerate(zip(P, VN)):
        if T is not None and ray_hits(p, d, T, grid, HIDE, 1): hidden[i] = True
        elif TH is not None and p[1] > HEADY and ray_hits(p, d, TH, gridH, HAIR_HIDE, 2) >= HAIR_LAYERS: hidden[i] = True
    fh = hidden[F].all(1)
    vis = np.zeros(len(P), bool); vis[F[~fh].ravel()] = True
    keep = ~fh | vis[F].any(1)  # 보이는 면에 닿은 면 한 줄은 남겨 틈을 막는다
    body['idx'] = F[keep].ravel().tolist()
    return int((~keep).sum())


def compact(m):
    F = np.array(m['idx']).reshape(-1, 3)
    used = np.unique(F.ravel()); remap = -np.ones(len(m['pos']), int); remap[used] = np.arange(len(used))
    for k in ('pos', 'uv'): m[k] = [m[k][i] for i in used]
    m['skinIndex'] = [m['skinIndex'][i*4+j] for i in used for j in range(4)]
    m['skinWeight'] = [m['skinWeight'][i*4+j] for i in used for j in range(4)]
    if 'col' in m: m['col'] = [m['col'][i] for i in used]
    if 'n' in m: m['n'] = [m['n'][i] for i in used]
    if 'morph' in m:
        for k, mo in list(m['morph'].items()):
            ii, dd = [], []
            for j, vi in enumerate(mo['i']):
                if remap[vi] >= 0: ii.append(int(remap[vi])); dd += mo['d'][j*3:j*3+3]
            if ii: m['morph'][k] = {'i': ii, 'd': dd}
            else: del m['morph'][k]
    m['idx'] = remap[F].ravel().tolist()


def decimate(m, target):
    P = np.array(m['pos'], float); F = np.array(m['idx']).reshape(-1, 3).tolist()
    nf = len(F)
    if nf <= target: return nf
    nv = len(P)
    # 잠글 점: 같은 자리 점(그림 이음매), 열린 가장자리
    locked = np.zeros(nv, bool)
    seen = {}
    for i, p in enumerate(np.round(P, 5)):
        t = tuple(p)
        if t in seen: locked[i] = True; locked[seen[t]] = True
        else: seen[t] = i
    ec = {}
    for f in F:
        for a, b in ((f[0], f[1]), (f[1], f[2]), (f[2], f[0])):
            e = (min(a, b), max(a, b)); ec[e] = ec.get(e, 0) + 1
    for (a, b), c in ec.items():
        if c == 1: locked[a] = locked[b] = True
    lk = os.environ.get('LOCKUV', '')   # 'coat:0.98' = coat 조각에서 uv v가 이 값 이상인 점(깃)은 줄이지 않는다(2026-12-12 세리나7: 깃 가장자리 깨짐)
    for it in filter(None, lk.split(',')):
        nm, vv = it.split(':')
        if nm == m['name'] and 'uv' in m: locked |= np.array(m['uv'], float).reshape(-1, 2)[:, 1] >= float(vv)
    # 이음매 점 묶음은 같은 무리로 보고 같이 잠금(위에서 함)
    Fa = np.array(F); N, A = tri_normals(P, Fa)
    Q = np.zeros((nv, 4, 4))
    for fi, f in enumerate(F):
        n = N[fi]; d = -n.dot(P[f[0]]); pl = np.array([*n, d]); K = np.outer(pl, pl) * max(A[fi], 1e-8)
        for v in f: Q[v] += K
    vf = [set() for _ in range(nv)]
    for fi, f in enumerate(F):
        for v in f: vf[v].add(fi)
    alive = [True]*nf; vers = [0]*nv; heap = []

    def cost(u, v):
        if locked[u]: return None
        q = Q[u] + Q[v]; h = np.array([*P[v], 1.0]); c = float(h @ q @ h)
        w_ = FACEW if (m['name'] == 'body' and P[u][1] > HEADY) else 1.0
        if KEEPW and m['name'] == KEEPW[0] and P[u][1] > KEEPW[1] and P[u][2] > 0: w_ *= KEEPW[2]   # 옷 앞 윗부분(목 V깃 그림선)을 덜 줄임
        return c * w_

    def push_edges(v):
        nb = set()
        for fi in vf[v]:
            if alive[fi]: nb.update(F[fi])
        nb.discard(v)
        for w in nb:
            for u, t in ((w, v), (v, w)):
                c = cost(u, t)
                if c is not None: heapq.heappush(heap, (c, u, t, vers[u], vers[t]))

    for (a, b) in ec:
        for u, t in ((a, b), (b, a)):
            c = cost(u, t)
            if c is not None: heapq.heappush(heap, (c, u, t, 0, 0))
    removed_v = np.zeros(nv, bool)
    while nf > target and heap:
        c, u, v, su, sv = heapq.heappop(heap)
        if removed_v[u] or removed_v[v] or su != vers[u] or sv != vers[v]: continue
        fu = [fi for fi in vf[u] if alive[fi]]
        shared = [fi for fi in fu if v in F[fi]]
        if not shared: continue
        # 뒤집힘 검사
        ok = True
        for fi in fu:
            if fi in shared: continue
            f = F[fi]; nf2 = [v if x == u else x for x in f]
            n0 = np.cross(P[f[1]]-P[f[0]], P[f[2]]-P[f[0]]); n1 = np.cross(P[nf2[1]]-P[nf2[0]], P[nf2[2]]-P[nf2[0]])
            l0, l1 = np.linalg.norm(n0), np.linalg.norm(n1)
            if l1 < 1e-12 or n0.dot(n1) < 0.2*l0*l1: ok = False; break
        if not ok:
            vers[u] += 1; continue
        # 연결 조건(이웃 점 공유가 2개 초과면 구멍·겹침이 생김)
        nu = set(x for fi in fu for x in F[fi]); nv_ = set(x for fi in vf[v] if alive[fi] for x in F[fi])
        if len(nu & nv_) > 4: vers[u] += 1; continue
        for fi in shared: alive[fi] = False; nf -= 1
        for fi in fu:
            if alive[fi]: F[fi] = [v if x == u else x for x in F[fi]]; vf[v].add(fi)
        removed_v[u] = True; Q[v] += Q[u]; vers[v] += 1
        push_edges(v)
    m['idx'] = [x for fi, f in enumerate(F) if alive[fi] for x in f]
    return nf


for m in meshes: m['n'] = smooth_normals(m).tolist()
body = next(m for m in meshes if m['name'] == 'body')
covers = [m for m in meshes if m['name'] in os.environ.get('COVERS', 'tee,shorts,shoes,cap').split(',')]  # 옷마다 몸을 따로 숨길 때(outfits/)는 COVERS=shoes,cap
before = sum(len(m['idx'])//3 for m in M['meshes'])
print('hidden body faces removed', remove_hidden_body(body, covers, [m for m in meshes if m['name'] == 'hair'] if os.environ.get('HAIR_HIDE_OFF') != '1' else []))
total = 0
for m in meshes:
    n0 = len(m['idx'])//3
    n1 = decimate(m, TARGET.get(m['name'], n0)) if m['name'] in TARGET else n0
    compact(m)
    total += n1
    print(f"{m['name']:7s} {n0:6d} -> {n1:6d} tris, {len(m['pos'])} verts")
print('total', before, '->', total)
if os.environ.get('KEEP_MORPH') != '1':
    for m in meshes: m.pop('morph', None)
NMESH = os.environ.get('NORMAL_MESHES', 'body,tee').split(',')
for m in meshes:
    if m['name'] not in NMESH: m.pop('n', None)
    else: m['n'] = [round(float(x), 2) for v in m['n'] for x in v]  # 납작한 목록, 소수 둘째 자리(빛 방향은 이 정도면 충분)
M['meshes'] = meshes
json.dump(M, open(DST, 'w'), separators=(',', ':'))
print('size', os.path.getsize(DST))
