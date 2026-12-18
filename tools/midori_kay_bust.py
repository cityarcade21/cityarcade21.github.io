# 케이 가슴 모양을 미도리에 옮기기 (2026-12-18 가슴 스킬 4, 사용자 선택 1: "케이 가슴이 가장 이쁘니까 케이 가슴 참고", 33인치).
# 케이(room1009/outfits/base.json, 앞 14,517점)와 미도리(chars/midori/*_game.json body)는 MakeHuman 기본 몸이라 점 번호가 같다.
# 가슴 자리(MakeHuman 가슴 조절값이 움직이는 점 + 둘레)를 두 몸 모두 '바깥 경계에 맞춘 평평한 판'(조화 채움)으로 바꿔
# 솟은 살(몸 - 판)을 구하고, 미도리 판 + 케이 솟은 살 × S 로 만든다. 꼭지 자리·짜임은 미도리 그대로(같은 점 번호).
# MPFB_DATA=<mpfb/data> python3 tools/midori_kay_bust.py 입력.json 출력.json S
import json, sys, gzip, os, numpy as np
import scipy.sparse as sp, scipy.sparse.linalg as spl
MP = os.environ['MPFB_DATA']; N = 14517
src, dst, S = sys.argv[1], sys.argv[2], float(sys.argv[3])
KAY = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'room1009/outfits/base.json')

def base_src():   # kmorph.py와 같은 순서: 게임 몸 점 → base.obj 점
    V = []; F = []; g = None
    for l in open(MP + '/3dobjs/base.obj'):
        t = l.split()
        if not t: continue
        if t[0] == 'v': V.append(1)
        elif t[0] == 'g': g = t[1]
        elif t[0] == 'f' and g == 'body':
            F.append([(int(c.split('/')[0]) - 1, int(c.split('/')[1]) - 1 if len(c.split('/')) > 1 and c.split('/')[1] else -1) for c in t[1:]])
    key = {}; out = []
    for f in F:
        for vi, ti in f:
            if (vi, ti) not in key: key[(vi, ti)] = len(out); out.append(vi)
    return np.array(out)
SRC = base_src(); assert len(SRC) == N
# 가슴 자리: 가슴 조절값이 움직이는 base 점
mv = set()
for n in ('female-young-averagemuscle-averageweight-maxcup-maxfirmness', 'breast-trans-up', 'breast-dist-decr', 'breast-volume-vert-up'):
    for line in gzip.open(MP + '/targets/breast/' + n + '.target.gz', 'rt'):
        t = line.split()
        if len(t) == 4 and not line.startswith('#') and np.linalg.norm([float(x) for x in t[1:]]) > 1e-3: mv.add(int(t[0]))
inside = np.isin(SRC, list(mv))

M = json.load(open(src)); m = [x for x in M['meshes'] if x['name'] == 'body'][0]
P = np.array(m['pos'], float).reshape(-1, 3); I = np.array(m['idx']).reshape(-1, 3)
K = np.array(json.load(open(KAY))['meshes'][0]['pos'], float).reshape(-1, 3)[:N]
# 같은 자리 겹친 점(이음매)은 하나로 묶음
g = SRC; ng = g.max() + 1
E = np.vstack([I[:, [0, 1]], I[:, [1, 2]], I[:, [2, 0]]]); E = g[E]; E = E[E[:, 0] != E[:, 1]]
E = np.unique(np.vstack([E, E[:, ::-1]]), axis=0)
# 가슴 자리를 이웃 2겹 넓힘(경계가 살 위에 걸리지 않게)
ins = np.zeros(ng, bool); ins[g[inside]] = True
for _ in range(2):
    nx = ins.copy(); nx[E[ins[E[:, 0]], 1]] = True; ins = nx
A = sp.coo_matrix((np.ones(len(E)), (E[:, 0], E[:, 1])), shape=(ng, ng)).tocsr()
deg = np.asarray(A.sum(1)).ravel(); L = sp.diags(deg) - A
ii = np.where(ins)[0]; bb = np.where(~ins)[0]
def flat(X):   # 가슴 자리 안을 바깥 경계에 맞춘 판으로(라플라스 = 0)
    Xg = np.zeros((ng, 3)); c = np.zeros(ng); np.add.at(Xg, g, X); np.add.at(c, g, 1); Xg /= np.maximum(c, 1)[:, None]
    Lii = L[ii][:, ii].tocsc(); Lib = L[ii][:, bb]
    out = Xg.copy()
    for k in range(3): out[ii, k] = spl.spsolve(Lii, -Lib @ Xg[bb, k])
    return out, Xg
Kf, Kg = flat(K); Mf, Mg = flat(P)
R = Kg - Kf                       # 케이 솟은 살
# 케이와 미도리 가슴판 높이 차(키)만큼 크기 맞춤: 꼭지 높이 둘레 비율은 S로 따로 줌
new = Mf + R * S
new[~ins] = Mg[~ins]
Q = new[g]
m['pos'] = np.round(Q, 5).tolist() if isinstance(m['pos'][0], list) else np.round(Q, 5).ravel().tolist()
m.pop('n', None)
json.dump(M, open(dst, 'w'), separators=(',', ':'))
print('가슴 자리 점', int(ins.sum()), '최대 이동 cm', round(float(np.linalg.norm(Q - P, axis=1).max()) * 10, 2))
