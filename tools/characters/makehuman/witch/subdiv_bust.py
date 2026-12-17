# 가슴 둘레만 Loop 나누기(2026-12-11 딥다크8): python3 subdiv_bust.py <모델.json> [횟수 2]
# 가슴을 키워 면이 커져서 아랫선이 각져 보였다. 꼭지(UV로 찾음) 둘레 반지름 R(기본 2.3) 안의 삼각형을 Loop 방식으로 4개씩 나누고 둥글게 편다.
# 경계 점은 그대로, 경계 바로 바깥 삼각형은 갈라진 변에 맞춰 2~3개로 나눠 틈이 생기지 않게 한다. uv·뼈 무게는 섞는다. 법선 'n'은 지우므로 뒤에 weldn.py를 부른다.
import json, os, sys
import numpy as np
NIP = [(666 / 2047, 1 - 616 / 2047), (893 / 2047, 1 - 616 / 2047)]
R = float(os.environ.get('BUSTR', 2.3))

def once(P, U, SI, SW, F, sel_v):
    nv = len(P); key = {}  # 같은 자리 점 묶음(이음선)
    G = np.array([key.setdefault(tuple(p), len(key)) for p in np.round(P, 5)])
    reg = sel_v[F].all(1)  # 나눌 삼각형
    E = {}  # (a,b) 정렬 → 맞닿은 삼각형의 맞은편 점들
    for fi, f in enumerate(F):
        for k in range(3):
            a, b, c = f[k], f[(k + 1) % 3], f[(k + 2) % 3]; E.setdefault((min(a, b), max(a, b)), []).append((fi, c))
    split = {e for e, v in E.items() if any(reg[fi] for fi, _ in v)}
    # 새 점(변 가운데)
    newp, newu, nsi, nsw, mid = [], [], [], [], {}
    gnb = {}  # 묶음 기준 이웃(옛 점 위치 고치기용)
    for (a, b), v in E.items():
        gnb.setdefault(G[a], set()).add(G[b]); gnb.setdefault(G[b], set()).add(G[a])
    gpos = np.zeros((len(key), 3)); gpos[G] = P
    for e in split:
        a, b = e; v = E[e]
        inner = len(v) == 2 and all(reg[fi] for fi, _ in v)
        if inner:
            c, d = v[0][1], v[1][1]; p = 3 / 8 * (P[a] + P[b]) + 1 / 8 * (P[c] + P[d])
        else:
            p = (P[a] + P[b]) / 2
        mid[e] = nv + len(newp); newp.append(p); newu.append((U[a] + U[b]) / 2)
        w = {}
        for i in (a, b):
            for j, ww in zip(SI[i], SW[i]): w[j] = w.get(j, 0) + ww / 2
        top = sorted(w.items(), key=lambda t: -t[1])[:4]; s = sum(t[1] for t in top) or 1
        top += [(0, 0)] * (4 - len(top)); nsi.append([t[0] for t in top]); nsw.append([t[1] / s for t in top])
    # 같은 자리에서 생긴 새 점(이음선 양쪽)은 위치를 맞춘다
    pk = {}
    for e, i in mid.items():
        k = tuple(sorted((G[e[0]], G[e[1]]))); pk.setdefault(k, []).append(i - nv)
    newp = np.array(newp)
    for v in pk.values():
        if len(v) > 1: newp[v] = newp[v].mean(0)
    # 옛 점: 나눌 삼각형에만 둘러싸인 점만 Loop 규칙으로 옮긴다(경계는 그대로)
    inside_g = np.ones(len(key), bool)
    for fi, f in enumerate(F):
        if not reg[fi]: inside_g[G[f]] = False
    P2 = P.copy()
    for g in np.nonzero(inside_g)[0]:
        nb = list(gnb[g]); n = len(nb); be = (5 / 8 - (3 / 8 + np.cos(2 * np.pi / n) / 4) ** 2) / n
        P2[G == g] = (1 - n * be) * gpos[g] + be * gpos[nb].sum(0)
    # 삼각형 다시 짜기
    NF = []
    for fi, f in enumerate(F):
        a, b, c = f; ms = [mid.get((min(x, y), max(x, y))) for x, y in ((a, b), (b, c), (c, a))]
        cnt = sum(m is not None for m in ms)
        if cnt == 0: NF.append(f); continue
        if cnt == 3:
            ab, bc, ca = ms; NF += [[a, ab, ca], [ab, b, bc], [ca, bc, c], [ab, bc, ca]]; continue
        # 1~2개: 돌려서 맞춘다
        for r in range(3):
            vs = [f[(r + k) % 3] for k in range(3)]; mm = [ms[(r + k) % 3] for k in range(3)]
            if cnt == 1 and mm[0] is not None:
                x, y, z = vs; NF += [[x, mm[0], z], [mm[0], y, z]]; break
            if cnt == 2 and mm[0] is not None and mm[1] is not None:
                x, y, z = vs; NF += [[x, mm[0], z], [mm[0], y, mm[1]], [mm[0], mm[1], z]]; break
    P3 = np.vstack([P2, newp]); U3 = np.vstack([U, newu]); SI3 = np.vstack([SI, nsi]); SW3 = np.vstack([SW, nsw])
    sel3 = np.concatenate([sel_v, np.ones(len(newp), bool)])
    return P3, U3, SI3, SW3, np.array(NF), sel3

f = sys.argv[1]; times = int(sys.argv[2]) if len(sys.argv) > 2 else 2
M = json.load(open(f)); b = [x for x in M['meshes'] if x['name'] == 'body'][0]
P = np.array(b['pos'], float); U = np.array(b['uv'], float)
SI = np.array(b['skinIndex']).reshape(-1, 4); SW = np.array(b['skinWeight'], float).reshape(-1, 4); F = np.array(b['idx']).reshape(-1, 3)
C = [P[np.argmin(((U - q) ** 2).sum(1))] for q in NIP]
sel = np.min([np.linalg.norm(P - c, axis=1) for c in C], 0) < R
n0 = len(F)
for _ in range(times): P, U, SI, SW, F, sel = once(P, U, SI, SW, F, sel)
b['pos'] = np.round(P, 5).tolist(); b['uv'] = np.round(U, 6).tolist(); b['idx'] = F.ravel().tolist()
b['skinIndex'] = SI.astype(int).ravel().tolist(); b['skinWeight'] = np.round(SW, 4).ravel().tolist(); b.pop('n', None)
json.dump(M, open(f, 'w'), separators=(',', ':'))
print('가슴 나누기: 삼각형', n0, '→', len(F))
