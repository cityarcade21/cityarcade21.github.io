# 미도리 볼살: 메이크휴먼 볼 조절값(targets/cheek/*)으로 채우기 (2026-12-18 사용자 "음영이 줄지 않는데 촘촘한 몸 또는 메이크휴먼에서 도구를 다운받아서 해결")
# python3 -I tools/midori_cheek_mh.py <mpfb/data> <들어갈.json> <나올.json> cheek-volume-incr=1 cheek-bones-decr=.5 ...   (이름은 l-/r- 뺀 것, 양쪽에 같이 들어감. head/head-fat-decr=-.25처럼 폴더를 붙이면 그 파일 그대로)
# mpfb/data는 https://files.makehumancommunity.org/plugins/mpfb2-latest.zip 안에 있음. 미도리 게임 몸은 메이크휴먼 원래 몸과 점 순서가 같아서(tools/midori_fit/hi_body.py가 만든 순서) 조절값을 점 번호 그대로 더한다
# fair=세기(0~1): 볼 자리(|x|>.3, y 6.05~6.58, z .3~1.1, 메이크휴먼 귀 조절값이 닿는 점과 그 이웃 두 겹은 빼고)의 울퉁불퉁(광대 혹 + 그 밑 꺼짐)을 둘레에 이어지는 매끈한 곡면으로 폄(얇은 판 풀이).
#   음영의 원인이 꺼짐 하나가 아니라 귀 앞 혹과 그 밑 골이 나란히 있는 것이어서, 살을 더하는 것만으로는 그림자가 안 없어졌음. 얼굴 윤곽은 둘레 점이 고정이라 커지지 않음
# 몸(body) pos·n만 바꿈(표정 morph는 차이값이라 그대로). 조절값 크기는 몸 배율 SC(.913)를 곱함
import sys, os, json, gzip, numpy as np
MPFB, src, dst = sys.argv[1:4]; SC = float(os.environ.get('SC', .913))
VT = []; BF = []; g = None; nv = 0
for line in open(os.path.join(MPFB, '3dobjs', 'base.obj'), errors='ignore'):
    if line.startswith('v '): nv += 1
    elif line.startswith('vt '): VT.append([float(x) for x in line.split()[1:3]])
    elif line.startswith('g '): g = line.split()[1] if len(line.split()) > 1 else None
    elif line.startswith('f ') and g == 'body': BF.append([[int(i) - 1 if i else -1 for i in (c.split('/') + [''])[:2]] for c in line.split()[1:]])
key = {}; sv = []; uv = []
for f in BF:
    for vi, ti in f:
        if (vi, ti) not in key: key[(vi, ti)] = len(sv); sv.append(vi); uv.append(VT[ti])
sv = np.array(sv)
d = json.load(open(src)); m = next(x for x in d['meshes'] if x['name'] == 'body')
P = np.array(m['pos']).reshape(-1, 3); U = np.array(m['uv']).reshape(-1, 2); I = np.array(m['idx']).reshape(-1, 3); N = np.array(m['n']).reshape(-1, 3)
assert len(sv) == len(P), ('점 수가 다름', len(sv), len(P)); print('uv 어긋남 최대', float(np.abs(U - np.array(uv)).max().round(5)))
def tgt(name):
    D = np.zeros((nv, 3))
    for line in gzip.open(os.path.join(MPFB, 'targets', name + '.target.gz'), 'rt'):
        t = line.split()
        if len(t) == 4 and not line.startswith('#'): D[int(t[0])] = [float(x) for x in t[1:]]
    return D
D = np.zeros((nv, 3)); FAIR = 0
for a in sys.argv[4:]:
    n, w = a.split('='); w = float(w)
    if n == 'fair': FAIR = w; continue
    for f in ([n] if '/' in n else ['cheek/l-' + n, 'cheek/r-' + n]):
        t = tgt(f); D += w * SC * t; mg = np.linalg.norm(t, axis=1) * SC
        print(f, w, '점', int((mg > 1e-4).sum()), '가장 크게 %.1fmm' % (abs(w) * mg.max() * 100))
if FAIR:
    import scipy.sparse as sp, scipy.sparse.linalg as spl
    X = np.zeros((nv, 3)); X[sv] = P   # 메이크휴먼 점 번호 자리
    reg = (np.abs(X[:, 0]) > .3) & (X[:, 1] > float(os.environ.get('Y0', 6.05))) & (X[:, 1] < float(os.environ.get('Y1', 6.58))) & (X[:, 2] > float(os.environ.get('Z0', .3))) & (X[:, 2] < 1.1)
    ear = np.zeros(nv, bool)
    for f in os.listdir(os.path.join(MPFB, 'targets', 'ears')):
        if f.endswith('.target.gz') and any(k in f for k in ('shape', 'lobe', 'flap', 'wing')): mg = np.linalg.norm(tgt('ears/' + f[:-10]), axis=1); ear |= mg > float(os.environ.get('EARK', .05)) * max(mg.max(), 1e-9)
    used = np.zeros(nv, bool); used[sv] = True
    reg &= used & ~ear
    for _ in range(int(os.environ.get('EARN', 1))):   # 귀에 붙은 점 한 겹은 그대로(귀 뿌리 모양 지킴)
        nbr = np.zeros(nv, bool)
        for a_, b_ in ((0, 1), (1, 2), (2, 0)): nbr[sv[I[ear[sv[I[:, a_]]], b_]]] = True; nbr[sv[I[ear[sv[I[:, b_]]], a_]]] = True
        ear |= nbr
    reg &= ~ear
    E = np.unique(np.sort(np.r_[sv[I[:, [0, 1]]], sv[I[:, [1, 2]]], sv[I[:, [2, 0]]]], axis=1), axis=0)
    A = sp.coo_matrix((np.ones(len(E)), (E[:, 0], E[:, 1])), shape=(nv, nv)); A = (A + A.T).tocsr()
    deg = np.asarray(A.sum(1)).ravel(); L = sp.diags(1 / np.maximum(deg, 1)) @ A - sp.identity(nv); L2 = (L @ L).tocsr()
    fi = np.where(reg)[0]; fx = np.where(~reg)[0]
    Xf = spl.splu(L2[fi][:, fi].tocsc()).solve(-(L2[fi][:, fx] @ X[fx]))
    D[fi] += FAIR * (Xf - X[fi]); print('펴는 볼 점', len(fi), '(z %.2f~%.2f)' % (X[fi, 2].min(), X[fi, 2].max()), '가장 크게 %.1fmm' % (FAIR * np.linalg.norm(Xf - X[fi], axis=1).max() * 100), '평균 %.1fmm' % (FAIR * np.linalg.norm(Xf - X[fi], axis=1).mean() * 100))
P2 = P + D[sv]
def wn(P):
    fn = np.cross(P[I[:, 1]] - P[I[:, 0]], P[I[:, 2]] - P[I[:, 0]]); W = np.zeros((nv, 3))
    for k in range(3): np.add.at(W, sv[I[:, k]], fn)
    return (W / (np.linalg.norm(W, axis=1, keepdims=True) + 1e-12))[sv]
mv = np.zeros(nv, bool); mv[np.linalg.norm(D, axis=1) > 1e-5] = True
near = mv.copy()
for a, b in ((0, 1), (1, 2), (2, 0)): e = mv[sv[I[:, a]]]; near[sv[I[e, b]]] = True; e = mv[sv[I[:, b]]]; near[sv[I[e, a]]] = True
N2 = N.copy(); nn = wn(P2); N2[near[sv]] = nn[near[sv]]
hb = (P[:, 1] > 6.0) & (P[:, 1] < 6.6)
print('옮긴 점', int(mv[sv].sum()), '가장 크게 %.1fmm' % (np.linalg.norm(D[sv], axis=1).max() * 100), '· 정면 얼굴 너비(반쪽) %.3f → %.3f' % (np.abs(P[hb, 0]).max(), np.abs(P2[hb, 0]).max()))
il = isinstance(m['pos'][0], list); m['pos'] = np.round(P2, 5).tolist() if il else np.round(P2, 5).ravel().tolist(); m['n'] = np.round(N2, 4).ravel().tolist()
json.dump(d, open(dst, 'w'), separators=(',', ':'))
