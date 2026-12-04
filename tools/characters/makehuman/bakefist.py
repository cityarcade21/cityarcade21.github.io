# 주먹 전용 손 (2026-12-04, 주먹 다듬기 방법 5번). 릴스용 고해상도 모델에만 쓴다.
# 1) 굳히기: fight.js bakeHands()가 꺼낸 '주먹 쥔 손' 피부 위치(손 뼈 기준)를 손 점들의 기본 위치로 넣고, 손 뼈 하나에만 묶는다.
#    그러면 손가락 뼈를 돌리지 않아도 손은 늘 주먹이다(손목·팔은 그대로 움직임). 이미 넣은 모양 보정(palmfill 등)은 손 점에서 뺀다.
# 2) 다듬기: 주먹 상태 그대로에서 손가락 사이 틈을 좁히고(GAP), 홈·각진 곳을 매끄럽게(SM) 한다. 접은 상태에서 고치므로 방향이 어긋나지 않는다.
# python3 bakefist.py 모델.json fist_bake.json   환경 변수: GAP=0.15(이보다 가까운 이웃 손가락 피부를 붙임, 모델 단위 약 10cm → 1.5cm) PULL=1.0 SM=14(매끄럽게 반복) SMA=0.5. 2026-12-04 비교(약·중·강) 후 강하게
# fist_bake.json 다시 만들기: palmfill·corrective까지 넣은 모델로 가드 자세(o.yaw=0, 엄지 t3=0.12)에서 fight(...);bakeHands() → 출력의 LOGBAKE 뒤 JSON
# 굳힌 뒤에는 손가락 뼈를 돌려도 손 모양이 안 바뀐다(fist()의 엄지 t3 등 동작별 값도 효과 없음)
import json, os, sys
import numpy as np

GAP = float(os.environ.get('GAP', 0.15)); PULL = float(os.environ.get('PULL', 1.0)); SM = int(os.environ.get('SM', 14)); SMA = float(os.environ.get('SMA', 0.5))
p, bp = sys.argv[1], sys.argv[2]; M = json.load(open(p)); BK = json.load(open(bp))
names = [b['name'] for b in M['bones']]; H = {b['name']: np.array(b['head']) for b in M['bones']}
body = [m for m in M['meshes'] if m['name'] == 'body'][0]
X = np.array(body['pos']); F = np.array(body['idx']).reshape(-1, 3)
SI = np.array(body['skinIndex']).reshape(-1, 4); SW = np.array(body['skinWeight']).reshape(-1, 4)
_, g = np.unique(np.round(X, 4), axis=0, return_inverse=True); g = g.ravel()
E = np.concatenate([F[:, [0, 1]], F[:, [1, 2]], F[:, [2, 0]]]); E = np.unique(np.sort(E, 1), axis=0)

for s in 'lr':
    rows = np.array(BK[s]); idx = rows[:, 0].astype(int); loc = rows[:, 1:]
    # 손가락 이름표(원래 가장 많이 묶인 손가락)
    lab = np.full(len(idx), -1)
    for fi, f in enumerate(('thumb', 'index', 'middle', 'ring', 'pinky')):
        ids = [names.index(f'{f}_{j}_{s}') for j in ('01', '02', '03')]
        wf = np.zeros(len(idx))
        for k in range(4): wf += SW[idx, k] * np.isin(SI[idx, k], ids)
        lab[wf > 0.5] = fi
    P = loc.copy(); pos = {v: k for k, v in enumerate(idx)}
    # 같은 위치에 겹친 점은 함께 움직이도록 묶음 번호
    gi = g[idx]
    # 2-1) 틈 좁히기: 이웃 손가락(검지-중지, 중지-약지, 약지-새끼, 엄지-검지)끼리 가까운 피부를 서로 당긴다
    moved = np.zeros_like(P); cnt = np.zeros(len(P))
    for a, b in ((1, 2), (2, 3), (3, 4), (0, 1)):
        A = np.where(lab == a)[0]; Bv = np.where(lab == b)[0]
        if len(A) == 0 or len(Bv) == 0: continue
        D = np.linalg.norm(P[A][:, None] - P[Bv][None], axis=2)
        for ia, ib in ((A, Bv), (Bv, A)):
            DD = D if ia is A else D.T
            j = DD.argmin(1); d = DD[np.arange(len(ia)), j]
            m = d < GAP
            w = PULL * (1 - d[m] / GAP)
            moved[ia[m]] += (P[ib[j[m]]] - P[ia[m]]) * 0.5 * w[:, None]; cnt[ia[m]] += 1
    P += moved
    # 겹친 점 평균(틈 방지)
    for grp in np.unique(gi):
        k = np.where(gi == grp)[0]
        if len(k) > 1: P[k] = P[k].mean(0)
    # 2-2) 매끄럽게: 손가락 점만, 이웃 평균(Taubin: 줄어들지 않게 +/- 번갈아)
    inside = np.zeros(len(X), bool); inside[idx] = True
    EE = E[inside[E[:, 0]] & inside[E[:, 1]]]
    a0 = np.array([pos[v] for v in EE[:, 0]]); a1 = np.array([pos[v] for v in EE[:, 1]])
    mov = (lab >= 0).astype(float)
    for it in range(SM * 2):
        lam = SMA if it % 2 == 0 else -SMA * 1.04
        acc = np.zeros_like(P); deg = np.zeros(len(P))
        np.add.at(acc, a0, P[a1]); np.add.at(acc, a1, P[a0]); np.add.at(deg, a0, 1); np.add.at(deg, a1, 1)
        avg = acc / np.maximum(deg, 1)[:, None]
        P += (lam * mov)[:, None] * (avg - P)
        for grp in np.unique(gi):
            k = np.where(gi == grp)[0]
            if len(k) > 1: P[k] = P[k].mean(0)
    # 굳히기: 손 뼈 기본 자세는 회전이 없으므로 기본 위치 = 손 뼈 머리 + 손 뼈 기준 위치
    X[idx] = H['hand_' + s] + P
    SI[idx] = [names.index('hand_' + s), 0, 0, 0]; SW[idx] = [1, 0, 0, 0]
    print(s, len(idx), 'verts baked, gap pulled', int((cnt > 0).sum()))
    # 손 점은 모양 보정에서 뺀다(이미 굳힌 모양에 들어 있음)
    for nm in ('palmfill', 'knuckle', 'webfill'):
        mo = body['morph'].get(nm)
        if not mo: continue
        keep = [k for k, v in enumerate(mo['i']) if v not in pos]
        mo['d'] = [mo['d'][3 * k + c] for k in keep for c in range(3)]; mo['i'] = [mo['i'][k] for k in keep]
body['pos'] = np.round(X, 5).tolist(); body['skinIndex'] = SI.ravel().astype(int).tolist(); body['skinWeight'] = SW.ravel().tolist()
json.dump(M, open(p, 'w'), separators=(',', ':'))
