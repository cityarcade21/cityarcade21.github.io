# 게임 모델(chars/<id>/*_game.json)에 표정 unit을 넣는다(어려운 일 23, 2026-12-14). 케이 게임 모델과 같은 17개.
# python3 -I tools/characters/makehuman/expr_game.py <game.json> [<game.json> ...]      (저장소 뿌리에서, 그 파일을 고쳐 씀)
# 방법: 인물을 처음부터 다시 만들지 않는다. 모든 인물 몸은 MakeHuman 같은 그물·같은 UV라서
#  고해상도 케이(room1009/outfits/base.json, expr.py가 넣은 표정 37개)의 점을 UV로 찾아 그 점의 표정 옮김 값을 그대로 가져온다
#  (expr.py도 인물 생김새와 상관없이 같은 값을 더하므로 결과가 같다). 인물 머리 크기가 다르면 그 배율만큼 곱한다.
#  눈썹·속눈썹: 점 순서가 고해상도와 같으면 번호로, 줄인 것(세리나·오딘·네이비스)은 UV로(잭 계열 UV는 잭 게임 모델에서 읽음)
# 크기 줄이기: 옮김이 0.0004보다 작은 점은 버리고 소수 넷째 자리까지 적음. 블랙레이(바이저)·오크(나무)는 하지 않음
import sys, json, os, numpy as np
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../..')
UNITS = ['eye-left-closure', 'eye-right-closure', 'eye-left-slit', 'eye-right-slit', 'eye-left-opened-up', 'eye-right-opened-up', 'eyebrows-left-up', 'eyebrows-right-up', 'eyebrows-left-down', 'eyebrows-right-down',
         'eyebrows-left-inner-up', 'eyebrows-right-inner-up', 'mouth-corner-puller', 'mouth-elevation', 'mouth-depression', 'mouth-pursing', 'mouth-compression']
if os.environ.get('UNITS') == 'all':   # 세리나표정1(2026-12-14): 고해상도 케이 얼굴 unit 34개 전부(입 벌림·코·입술 포함)
    UNITS = sorted({k for m in json.load(open(os.path.join(ROOT, 'room1009/outfits/base.json')))['meshes'] for k in m.get('morph', {})} - {'knuckle', 'palmfill', 'webfill'})
THR = float(os.environ.get('THR', 4e-4)); PUSH = float(os.environ.get('PUSH', .08))
B = {m['name']: m for m in json.load(open(os.path.join(ROOT, 'room1009/outfits/base.json')))['meshes']}
J = {m['name']: m for m in json.load(open(os.path.join(ROOT, 'chars/jack/jack_game.json')))['meshes']}
key = lambda u: (round(u[0], 4), round(u[1], 4))
def dense(m, n):
    d = np.zeros((len(m['pos']), 3)); mo = m.get('morph', {}).get(n)
    if mo: d[mo['i']] = np.array(mo['d']).reshape(-1, 3)
    return d
def table(m, uv=None):
    t = {}
    for i, u in enumerate(uv or m['uv']): t.setdefault(key(u), i)
    return t
TB = {n: [table(B[n])] for n in ('body', 'brows', 'lashes')}
for n in ('brows', 'lashes'): TB[n].append(table(B[n], J[n]['uv']))   # 잭 계열 UV(점 순서는 고해상도와 같음)
# 눈 크기 배율: 눈 감기 옮김은 고정 값이라 눈이 큰 인물(딥다크·세리나)은 덜 감기고 작은 인물(베스)은 눈꺼풀이 아래로 넘어감
#  → 속눈썹 그물에서 윗속눈썹 점(감기 옮김이 큰 점)과 그 점이 감겼을 때 닿는 아랫속눈썹 점 사이 거리를 인물과 고해상도 케이에서 재어 그 비(가운데 값)를 눈 unit에 곱함
#  (몸은 점이 줄어 눈꺼풀 짝이 1~3개뿐이라 들쭉날쭉. 속눈썹은 11~23쌍이 남아 같은 인물의 옷 벌끼리 값이 같게 나옴)
LP = np.array(B['lashes']['pos']); LID = {}
for sd in ('left', 'right'):
    d = dense(B['lashes'], 'eye-' + sd + '-closure'); a = np.abs(d).max(1); up = np.nonzero(a > .5 * a.max())[0]; still = np.nonzero(a < .05 * a.max())[0]
    LID[sd] = (up, still[np.linalg.norm(LP[still] - LP[up].mean(0), axis=1) < .3], d)
def match(g, n):
    b = B[n]
    if g['idx'] == b['idx'] and len(g['pos']) == len(b['pos']): return np.arange(len(b['pos']))
    for t in TB[n]:
        a = [t.get(key(u), -1) for u in g['uv']]
        if min(a) >= 0: return np.array(a)
    from scipy.spatial import cKDTree   # 반올림 경계에서 짝을 놓친 점(2026-12-18 미도리13: 미도리 촘촘한 몸은 uv가 1e-5 어긋나 짝을 못 찾았음): 가장 가까운 uv로
    d, a = cKDTree(np.array(b['uv'])).query(np.array(g['uv']))
    if d.max() < 1e-4: return a
    return None
for f in sys.argv[1:]:
    pushed = {}; M = json.load(open(f)); G = {m['name']: m for m in M['meshes']}; size0 = os.path.getsize(f); s = 1; rep = []
    eye = {}; g = G.get('lashes'); ids = match(g, 'lashes') if g else None
    if ids is not None:
        inv = {int(v): i for i, v in enumerate(ids)}; P = np.array(g['pos'])
        for sd in ('left', 'right'):
            up, still, dd = LID[sd]; st = np.array([v for v in still if int(v) in inv]); rr = []
            for u in up:
                if int(u) not in inv or not len(st): continue
                e = np.linalg.norm(LP[st] - (LP[u] + dd[u]), axis=1); l = int(st[np.argmin(e)])
                if e.min() < .03: rr.append(np.linalg.norm(P[inv[int(u)]] - P[inv[l]]) / np.linalg.norm(LP[u] - LP[l]))
            if len(rr) >= 5: eye[sd] = float(np.median(rr))
    # 눈알 공(양쪽): 감긴 눈꺼풀이 눈알 안으로 들어가면(눈알이 큰 픽시) 흰자가 뚫고 나오므로, 감은 자리를 눈알 겉(반지름 × (1+PUSH))으로 밀어냄
    balls = []; ey = G.get('eyes')
    if ey:
        E = np.array(ey['pos'])
        for sg in (1, -1):
            X = E[E[:, 0] * sg > 0]; A = np.c_[2 * X, np.ones(len(X))]; w = np.linalg.lstsq(A, (X**2).sum(1), rcond=None)[0]; balls.append((w[:3], float(np.sqrt(w[3] + (w[:3]**2).sum()))))
    for n in ('body', 'brows', 'lashes'):
        g = G.get(n)
        if not g: continue
        b = B[n]
        ids = match(g, n)
        if ids is None: sys.exit(f + ' ' + n + ': 고해상도 점과 짝을 못 찾음')
        P = np.array(g['pos']); Q = np.array(b['pos'])[ids]
        if n == 'body':   # 머리 배율: 표정이 닿는 점들(얼굴)의 퍼짐 비
            act = np.zeros(len(P), bool)
            for u in UNITS: act |= np.abs(dense(b, u)[ids]).sum(1) > 1e-3
            s = float(np.sqrt(((P[act] - P[act].mean(0))**2).sum() / ((Q[act] - Q[act].mean(0))**2).sum()))
        g['morph'] = {}
        for u in UNITS:
            k = eye.get(u.split('-')[1], s) if u.startswith('eye-') else s
            d = dense(b, u)[ids] * k
            if n != 'brows' and u.split('-')[-1] in ('closure', 'slit'):
                mv = np.linalg.norm(d, axis=1); big = mv > .2 * mv.max()
                for c, R in balls:
                    Fp = P + d - c; r = np.linalg.norm(Fp, axis=1); hit = big & (r < R * (1 + PUSH))
                    if hit.any(): d[hit] = (c + Fp[hit] / r[hit, None] * R * (1 + PUSH)) - P[hit]; pushed[u] = int(hit.sum())
            nz = np.nonzero(np.abs(d).max(1) >= THR)[0]
            if len(nz): g['morph'][u] = {'i': nz.tolist(), 'd': np.round(d[nz], 4).ravel().tolist()}
        rep.append(f"{n} {len(g['morph'])}")
    json.dump(M, open(f, 'w'), separators=(',', ':'))
    print(f, 'scale', round(s, 3), '눈', ' '.join('%.2f' % v for v in eye.values()), ', '.join(rep), f'+{(os.path.getsize(f)-size0)/1024:.0f}KB', '눈알 밖으로 민 점', sum(pushed.values()))
