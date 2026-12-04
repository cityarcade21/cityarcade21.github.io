# 주먹 전용 손 (2026-12-04, 주먹 다듬기 방법 5번). 릴스용 고해상도 모델에만 쓴다.
# 1) 굳히기: fight.js bakeHands()가 꺼낸 '주먹 쥔 손' 피부 위치(손 뼈 기준)를 손 점들의 기본 위치로 넣고, 손 뼈 하나에만 묶는다.
#    그러면 손가락 뼈를 돌리지 않아도 손은 늘 주먹이다(손목·팔은 그대로 움직임). 이미 넣은 모양 보정(palmfill 등)은 손 점에서 뺀다.
# 2) 다듬기: 주먹 상태 그대로에서 손가락 사이 틈을 좁히고(GAP), 홈·각진 곳을 매끄럽게(SM) 한다. 접은 상태에서 고치므로 방향이 어긋나지 않는다.
# 3) 2026-12-04 다듬기 3차(기본값): SHIFT=1(손가락을 통째로 옮겨 붙임. 벽을 당기는 GAP은 0으로 끔: 검지-중지 사이에 얇은 날이 남던 원인), SUB=2(굳힌 손 면을 두 번 나눠 16배, 마디 윤곽 둥글게), FADE=0.25(손목 쪽 가장자리 2.5cm는 서서히)
#    예전 2차 모양으로 만들려면 SHIFT=0 GAP=0.15 SUB=0
# 4) 2026-12-04 다듬기 5차: THUMBR=1(엄지를 뼈 줄기 둘레로 둥글게), THENAR=1(엄지 뿌리의 오목한 턱을 바깥으로만 메움). 엄지 자세 자체는 fight.js FIST_TD(gallery/thumbfit.py)
# 5) 2026-12-04 다듬기 7차: PLUG=1(검지 말린 속 구멍에 살짝 들어간 피부 막을 덧댐), PSM=25(면 나눈 뒤 굳힌 손바닥 살 펴기), DENT=1(손가락이 덮은 자리의 손바닥을 손가락 겉면 뒤로 밂). 셋 다 파일 아래쪽, 면 나누기 뒤에 있다
# python3 bakefist.py 모델.json fist_bake.json   환경 변수: WALL=1(손등 마디 피부까지 매끄럽게) NRM=1(면 방향 직접 계산), GAP=0.15(이보다 가까운 이웃 손가락 피부를 붙임, 모델 단위 약 10cm → 1.5cm) PULL=1.0 SM=14(매끄럽게 반복) SMA=0.5. 2026-12-04 비교(약·중·강) 후 강하게
# fist_bake.json 다시 만들기: NOBAKE=1 bash make_reel_hi.sh 폴더 → python3 gallery/rebake.py 폴더 fist_bake.json (가드 자세, o.yaw=0, 엄지 t3=0.06·to=0.17에서 fight(...);bakeHands())
# 굳힌 뒤에는 손가락 뼈를 돌려도 손 모양이 안 바뀐다(fist()의 엄지 t3 등 동작별 값도 효과 없음)
import json, os, sys
import numpy as np

WALL = int(os.environ.get('WALL', 1)); NRM = int(os.environ.get('NRM', 1)); THUMB = int(os.environ.get('THUMB', 0)); FOLD = int(os.environ.get('FOLD', 0))  # 1은 2026-12-04 시험에서 관절 안쪽까지 펴서 찢어짐 → 끔
GAP = float(os.environ.get('GAP', 0)); PULL = float(os.environ.get('PULL', 1.0)); SM = int(os.environ.get('SM', 30)); SMA = float(os.environ.get('SMA', 0.5))
PALM = int(os.environ.get('PALM', 20)); ROOT = float(os.environ.get('ROOT', 0))   # 다듬기 4차: 손바닥 주름 펴기 반복(손가락 아닌 손바닥 쪽 점만), ROOT=엄지 뿌리까지 펴는 세기(1로 시험하니 엄지 뿌리에 톱니 모양이 생겨 끔). 엄지의 튀어나온 점만 깎는 방법도 시험했으나 엄지가 가늘게 망가져 뺌
THUMBR = float(os.environ.get('THUMBR', 1)); TR = float(os.environ.get('TR', 0.085)); TIPR = float(os.environ.get('TIPR', 0.85)); TIPS = float(os.environ.get('TIPS', 0.72)); THENAR = float(os.environ.get('THENAR', 1)); THR = float(os.environ.get('THR', 0.3)); THN = int(os.environ.get('THN', 60))   # 다듬기 5차: 엄지 둥글게(세기, 첫 마디 굵기), 엄지 뿌리 도톰하게(세기, 굵기)
PLUG = int(os.environ.get('PLUG', 1)); PLUGAO = float(os.environ.get('PLUGAO', 0.38)); PLUGR = float(os.environ.get('PLUGR', 0.05)); PLUGD = float(os.environ.get('PLUGD', 0.03)); PLUGW = float(os.environ.get('PLUGW', 0.1)); PLUGT = float(os.environ.get('PLUGT', 0.05)); PLUGB = float(os.environ.get('PLUGB', 0.035)); PLUGG = float(os.environ.get('PLUGG', 0.45)); PLUGC = float(os.environ.get('PLUGC', 0.02)); PLUGUV = float(os.environ.get('PLUGUV', 0.07))   # 다듬기 7차: 검지 말린 속 구멍 막기(켜기, 찾는 구멍 반지름, 테두리에서 들어간 깊이, 검지 가운데에서 찾는 범위)
PSM = int(os.environ.get('PSM', 25)); DENT = int(os.environ.get('DENT', 1)); DENTM = float(os.environ.get('DENTM', 0.012)); DENTX = float(os.environ.get('DENTX', 0.06)); DENTS = int(os.environ.get('DENTS', 10)); DENTG = int(os.environ.get('DENTG', 2)); DENTF = float(os.environ.get('DENTF', 0.92))   # 다듬기 7차: 손가락에 눌린 손바닥(켜기, 손가락 겉면보다 뒤로 미는 여유, 가장 많이 미는 양, 이웃으로 번지는 횟수, 손가락 둘레로 넓히는 칸 수, 번질 때 줄어드는 비율)
EXT = int(os.environ.get('EXT', 1)); WRIST = float(os.environ.get('WRIST', 0)); WKEEP = float(os.environ.get('WKEEP', 0.3)); SHIFT = float(os.environ.get('SHIFT', 1)); SUB = int(os.environ.get('SUB', 2)); FADE = float(os.environ.get('FADE', 0.25))   # 손가락 통째로 옮겨 붙이기(0=끔, 1=틈 가운데값만큼), 굳힌 손 면 나누기 횟수(한 번에 면 4배)
p, bp = sys.argv[1], sys.argv[2]; M = json.load(open(p)); BK = json.load(open(bp))
names = [b['name'] for b in M['bones']]; H = {b['name']: np.array(b['head']) for b in M['bones']}
body = [m for m in M['meshes'] if m['name'] == 'body'][0]
X = np.array(body['pos']); F = np.array(body['idx']).reshape(-1, 3)
SI = np.array(body['skinIndex']).reshape(-1, 4); SW = np.array(body['skinWeight']).reshape(-1, 4)
_, g = np.unique(np.round(X, 4), axis=0, return_inverse=True); g = g.ravel()
E = np.concatenate([F[:, [0, 1]], F[:, [1, 2]], F[:, [2, 0]]]); E = np.unique(np.sort(E, 1), axis=0)

baked = np.zeros(len(X), bool); LAB = np.full(len(X), -2)   # LAB: 손 점의 손가락 이름표(-1 손바닥·손등, 0 엄지, 1~4 검지~새끼), 손이 아니면 -2
for s in 'lr':
    rows = np.array(BK[s]); idx = rows[:, 0].astype(int); loc = rows[:, 1:]
    # 손가락 이름표(원래 가장 많이 묶인 손가락)
    lab = np.full(len(idx), -1)
    for fi, f in enumerate(('thumb', 'index', 'middle', 'ring', 'pinky')):
        ids = [names.index(f'{f}_{j}_{s}') for j in ('01', '02', '03')]
        wf = np.zeros(len(idx))
        for k in range(4): wf += SW[idx, k] * np.isin(SI[idx, k], ids)
        lab[wf > 0.5] = fi
    t1 = names.index('thumb_01_' + s); root = np.zeros(len(idx))
    for k in range(4): root += SW[idx, k] * (SI[idx, k] == t1)
    P = loc.copy(); pos = {v: k for k, v in enumerate(idx)}
    # 같은 위치에 겹친 점은 함께 움직이도록 묶음 번호
    gi = g[idx]
    # 2-0) 손가락 통째로 옮겨 붙이기(SHIFT): 벽을 늘려 당기면 틈이 넓은 검지-중지 사이에 중지 옆면이 얇은 날처럼 남는다(2026-12-04 확인).
    #      그래서 먼저 손가락 모양은 그대로 둔 채 중지 쪽으로 옮긴다(검지→중지, 약지→중지, 새끼→약지). 뿌리 마디는 그대로, 2.5cm 밖부터 다 옮김
    inside = np.zeros(len(X), bool); inside[idx] = True
    EE = E[inside[E[:, 0]] & inside[E[:, 1]]]
    a0 = np.array([pos[v] for v in EE[:, 0]]); a1 = np.array([pos[v] for v in EE[:, 1]])
    if SHIFT > 0:
        Dv = np.zeros_like(P)
        Fl = np.vectorize(pos.get)(F[inside[F].all(1)]); nP = np.zeros_like(P); fnP = np.cross(P[Fl[:, 1]] - P[Fl[:, 0]], P[Fl[:, 2]] - P[Fl[:, 0]])
        for k in range(3): np.add.at(nP, Fl[:, k], fnP)
        nP /= np.linalg.norm(nP, axis=1, keepdims=True) + 1e-12                                  # 점마다 바깥 방향
        FN = ('thumb', 'index', 'middle', 'ring', 'pinky'); rw = np.clip((np.linalg.norm(P, axis=1) - 0.45) / 0.35, 0, 1)   # 손목 쪽은 그대로, 마디 쪽으로 갈수록 다 옮김
        for a, b in ((1, 2), (3, 2), (4, 3)):
            A = np.where(lab == a)[0]; Bv = np.where(lab == b)[0]; Pb = P[Bv] + Dv[Bv]
            D = np.linalg.norm(P[A][:, None] - Pb[None], axis=2); j = D.argmin(1); d = D[np.arange(len(A)), j]; vec = Pb[j] - P[A]
            dv = H[FN[b] + '_01_' + s] - H[FN[a] + '_01_' + s]; dv /= np.linalg.norm(dv)          # 옮기는 방향: 뿌리 마디에서 이웃 뿌리 마디 쪽
            face = ((vec @ dv) / np.maximum(d, 1e-9) > 0.75) & (d < 0.3) & (nP[A] @ dv > 0.5)    # 이웃 손가락을 마주 보는 벽(바깥 방향이 이웃 쪽인 점만: 반대쪽 벽을 넣으면 손가락 굵기까지 틈으로 재서 납작해진다)
            val = np.zeros(len(P)); known = np.zeros(len(P), bool); val[A[face]] = vec[face] @ dv; known[A[face]] = True
            inA = np.zeros(len(P), bool); inA[A] = True; ea = inA[a0] & inA[a1]; b0, b1 = a0[ea], a1[ea]; un = inA & ~known
            for it in range(80):                                                                 # 벽에서 잰 틈을 그 손가락 둘레 전체로 퍼뜨린다(단면마다 그 자리 틈만큼 옮김)
                acc = np.zeros(len(P)); deg = np.zeros(len(P))
                np.add.at(acc, b0, val[b1]); np.add.at(acc, b1, val[b0]); np.add.at(deg, b0, 1); np.add.at(deg, b1, 1)
                val[un] = (acc / np.maximum(deg, 1))[un]
            Dv[A] = dv * (val[A] * SHIFT * rw[A])[:, None]
            print(s, 'shift', FN[a], '->', FN[b], 'wall verts', int(face.sum()), 'gap median', round(float(np.median(val[A[face]])), 3), 'max', round(float(val[A].max()), 3))
        free = lab < 0                                            # 손가락에 속하지 않는 점은 이웃 평균으로 이어 준다
        for it in range(60):
            acc = np.zeros_like(P); deg = np.zeros(len(P))
            np.add.at(acc, a0, Dv[a1]); np.add.at(acc, a1, Dv[a0]); np.add.at(deg, a0, 1); np.add.at(deg, a1, 1)
            Dv[free] = (acc / np.maximum(deg, 1)[:, None])[free]
        Dv[free] *= rw[free][:, None]
        P += Dv
        for grp in np.unique(gi):
            k = np.where(gi == grp)[0]
            if len(k) > 1: P[k] = P[k].mean(0)
    # 2-0b) 다듬기 5차(2026-12-04): 엄지 둥글게(THUMBR). 엄지 뼈 줄기(뿌리→첫 마디→끝 마디→끝, 꺾이는 곳은 둥글게 깎은 선)에서 피부까지 거리를
    #       정해 둔 굵기의 0.85~1.12배 안으로 맞춘다(눌려 납작한 곳은 밀어내고 튀어나온 모서리는 당김). 엄지 뿌리(손목~첫 마디)는 안쪽으로 꺼진 곳만 밀어내 도톰하게(THENAR).
    #       fist_bake.json에 뼈 위치(bones_l/r)가 있어야 한다(fight.js bakeHands가 넣음)
    BN = BK.get('bones_' + s)
    if THUMBR and BN:
        wt = {}
        for j in ('01', '02', '03'):
            b = names.index(f'thumb_{j}_{s}'); w = np.zeros(len(idx))
            for k in range(4): w += SW[idx, k] * (SI[idx, k] == b)
            wt[j] = w
        T = [np.array(BN[f'thumb_{j}_{s}']) for j in ('01', '02', '03')] + [np.array(BN[f'thumb_03_{s}_tip'])]
        def nearest(P, pts):
            best = np.full(len(P), 1e9); C = np.zeros_like(P); U = np.zeros(len(P)); acc = 0
            for a_, b_ in zip(pts[:-1], pts[1:]):
                ab = b_ - a_; L = np.linalg.norm(ab); t = np.clip(((P - a_) @ ab) / (L * L), 0, 1); c = a_ + t[:, None] * ab; d = np.linalg.norm(P - c, axis=1)
                m = d < best; best[m] = d[m]; C[m] = c[m]; U[m] = acc + t[m] * L; acc += L
            return best, C, U, acc
        pts = [T[1], T[2], T[3]]
        for it in range(3):                                           # 꺾이는 곳을 둥글게(모서리 깎기 3번)
            q = [pts[0]]
            for a_, b_ in zip(pts[:-1], pts[1:]): q += [0.75 * a_ + 0.25 * b_, 0.25 * a_ + 0.75 * b_]
            pts = q + [pts[-1]]
        if TIPS < 1:   # 7차 2판: 엄지 끝마디의 바깥쪽 60%를 TIPS배로 줄인다(손바닥 쪽에서 보면 엄지가 길고 손톱 끝이 뾰족해 보였다)
            ax_ = T[3] - T[2]; L3 = np.linalg.norm(ax_); ax_ = ax_ / L3; sv = (P - T[2]) @ ax_; w3 = np.clip((wt['03'] - 0.3) / 0.4, 0, 1); P -= ax_[None] * (np.clip(sv - 0.4 * L3, 0, None) * (1 - TIPS) * w3)[:, None]; T[3] = T[2] + ax_ * L3 * (0.4 + 0.6 * TIPS); pts = [T[1], T[2], T[3]]
            for it in range(3):
                q = [pts[0]]
                for a_, b_ in zip(pts[:-1], pts[1:]): q += [0.75 * a_ + 0.25 * b_, 0.25 * a_ + 0.75 * b_]
                pts = q + [pts[-1]]
        d, C, U, tot = nearest(P, pts); R = np.interp(U / tot, [0, 0.3, 0.55, 0.8, 1], [TR * 1.12, TR, TR * 0.92, TR * 0.84, TR * 0.74])
        w = np.clip((wt['02'] + wt['03'] - 0.3) / 0.5, 0, 1) * THUMBR; nd = np.clip(d, 0.85 * R, 1.12 * R); beyond = ((P - pts[-1]) @ (pts[-1] - pts[-2])) > 0; nd = np.where(beyond, np.minimum(nd, TIPR * R), nd)   # 7차 2판: 뼈 끝을 넘어 뻗은 손톱 끝은 TIPR배 안으로 당겨 뭉툭하게
        P += ((C + (P - C) * (nd / np.maximum(d, 1e-9))[:, None]) - P) * w[:, None]
        print(s, 'thumb round: pushed out', int(((d < 0.85 * R) & (w > 0.5)).sum()), 'pulled in', int(((d > 1.12 * R) & (w > 0.5)).sum()))
        if THENAR:                                                    # 엄지 뿌리 오목한 곳 메우기: 이웃 평균 쪽으로 옮기되 바깥(면 방향)으로만 → 꺼진 턱은 차오르고 볼록한 곳은 그대로
            d, C, U, tot = nearest(P, [T[0], T[1]]); sdv = H['pinky_01_' + s] - H['index_01_' + s]; sdv /= np.linalg.norm(sdv)
            Fl2 = np.vectorize(pos.get)(F[inside[F].all(1)]); P0 = P.copy()
            def vnorm(P):
                n = np.zeros_like(P); fn = np.cross(P[Fl2[:, 1]] - P[Fl2[:, 0]], P[Fl2[:, 2]] - P[Fl2[:, 0]])
                for k in range(3): np.add.at(n, Fl2[:, k], fn)
                G = np.zeros((gi.max() + 1, 3)); np.add.at(G, gi, n); n = G[gi]; return n / (np.linalg.norm(n, axis=1, keepdims=True) + 1e-12)
            n0 = vnorm(P); fwv = H['middle_01_' + s] - H['hand_' + s]; fwv /= np.linalg.norm(fwv); dorv = np.cross(sdv, fwv) * (-1 if s == 'l' else 1)
            w = np.clip(1 - (d - THR) / THR, 0, 1) * ((lab < 1) | (lab > 4)) * np.clip(np.maximum(n0 @ -sdv, n0 @ -dorv) * 3, 0, 1) * THENAR
            for it in range(THN):
                acc = np.zeros_like(P); deg = np.zeros(len(P))
                np.add.at(acc, a0, P[a1]); np.add.at(acc, a1, P[a0]); np.add.at(deg, a0, 1); np.add.at(deg, a1, 1)
                n = vnorm(P) if it % 5 == 0 else n; h = np.clip(((acc / np.maximum(deg, 1)[:, None] - P) * n).sum(1), 0, None)
                P += (0.6 * w * h)[:, None] * n
                for grp in np.unique(gi[w > 0]):
                    k = np.where(gi == grp)[0]
                    if len(k) > 1: P[k] = P[k].mean(0)
            mvn = np.linalg.norm(P - P0, axis=1); print(s, 'thenar fill: verts', int((mvn > 0.005).sum()), 'max', round(float(mvn.max()), 3))
        for grp in np.unique(gi):
            k = np.where(gi == grp)[0]
            if len(k) > 1: P[k] = P[k].mean(0)
    # 2-1) 틈 좁히기: 이웃 손가락(검지-중지, 중지-약지, 약지-새끼, 엄지-검지)끼리 가까운 피부를 서로 당긴다
    moved = np.zeros_like(P); cnt = np.zeros(len(P))
    for a, b in ((1, 2), (2, 3), (3, 4)) + (((0, 1),) if THUMB else ()):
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
    # 손목에서 멀수록 많이 매끄럽게(손목 이음매는 그대로). WALL=1이면 손가락뿐 아니라 마디 위 손등 피부까지
    rr = np.linalg.norm(P, axis=1)
    mov = np.clip((rr - 0.25) / 0.35, 0, 1) if WALL else (lab >= 0).astype(float)
    for it in range(SM * 2):
        lam = SMA if it % 2 == 0 else -SMA * 1.04
        acc = np.zeros_like(P); deg = np.zeros(len(P))
        np.add.at(acc, a0, P[a1]); np.add.at(acc, a1, P[a0]); np.add.at(deg, a0, 1); np.add.at(deg, a1, 1)
        avg = acc / np.maximum(deg, 1)[:, None]
        P += (lam * mov)[:, None] * (avg - P)
        for grp in np.unique(gi):
            k = np.where(gi == grp)[0]
            if len(k) > 1: P[k] = P[k].mean(0)
    # 2-2b) 다듬기 4차(2026-12-04 사용자 선택): 손바닥 주름 펴기(PALM)
    #       굳힌 범위 바로 밖(손목 쪽, 아래팔과 섞여 묶인 점)을 움직이지 않는 이웃으로 넣어, 가장자리까지 펴도 손목 이음매가 안 벌어지게 한다
    eo = E[inside[E[:, 0]] != inside[E[:, 1]]]; ei = np.where(inside[eo[:, 0]], eo[:, 0], eo[:, 1]); ex = np.where(inside[eo[:, 0]], eo[:, 1], eo[:, 0])
    c0 = np.array([pos[v] for v in ei]); Q = X[ex] - H['hand_' + s]
    def nbavg(P):
        acc = np.zeros_like(P); deg = np.zeros(len(P))
        np.add.at(acc, a0, P[a1]); np.add.at(acc, a1, P[a0]); np.add.at(deg, a0, 1); np.add.at(deg, a1, 1); np.add.at(acc, c0, Q); np.add.at(deg, c0, 1)
        return acc / np.maximum(deg, 1)[:, None]
    def tie(P):
        for grp in np.unique(gi):
            k = np.where(gi == grp)[0]
            if len(k) > 1: P[k] = P[k].mean(0)
    fw = H['middle_01_' + s] - H['hand_' + s]; fw /= np.linalg.norm(fw); sd = H['pinky_01_' + s] - H['index_01_' + s]; sd /= np.linalg.norm(sd)
    dor = np.cross(sd, fw) * (-1 if s == 'l' else 1); dor /= np.linalg.norm(dor)                         # 손등 방향
    if PALM:
        pm = np.clip((0.05 - P @ dor) / 0.3, 0, 1) * (lab < 0) + ROOT * root * (lab == 0)              # 손바닥 쪽(손가락 아닌 점)
        pm = np.clip(pm, 0, 1)
        for it in range(PALM): P += (0.5 * pm)[:, None] * (nbavg(P) - P); tie(P)
        print(s, 'palm smooth verts', int((pm > 0.05).sum()))
    # 2-3) 접혀 뒤집힌 면 펴기: 이웃 면과 방향이 반대인 면(날개처럼 튀어나온 조각)을 찾아 그 주변만 집중해서 편다
    if FOLD:
        Fh = F[inside[F].all(1)]; Fl = np.vectorize(pos.get)(Fh)
        for rnd in range(3):
            fn = np.cross(P[Fl[:, 1]] - P[Fl[:, 0]], P[Fl[:, 2]] - P[Fl[:, 0]]); fn /= np.linalg.norm(fn, axis=1, keepdims=True) + 1e-12
            # 면끼리 이웃(공유 모서리, 겹친 점 묶음 기준)
            eg = {}
            for fi_, tri in enumerate(Fl):
                for u, v in ((0, 1), (1, 2), (2, 0)):
                    key = tuple(sorted((gi[tri[u]], gi[tri[v]]))); eg.setdefault(key, []).append(fi_)
            bad = set()
            for fs in eg.values():
                if len(fs) == 2 and fn[fs[0]] @ fn[fs[1]] < -0.2: bad.update(fs)
            if not bad: break
            vs = set(Fl[list(bad)].ravel().tolist())
            for _ in range(2):   # 두 겹 넓히기
                vs |= set(a1[np.isin(a0, list(vs))].tolist()) | set(a0[np.isin(a1, list(vs))].tolist())
            fm = np.zeros(len(P)); fm[list(vs)] = 1
            for _ in range(40):
                acc = np.zeros_like(P); deg = np.zeros(len(P))
                np.add.at(acc, a0, P[a1]); np.add.at(acc, a1, P[a0]); np.add.at(deg, a0, 1); np.add.at(deg, a1, 1)
                P += (0.5 * fm)[:, None] * (acc / np.maximum(deg, 1)[:, None] - P)
                for grp in np.unique(gi[fm > 0]):
                    k = np.where(gi == grp)[0]
                    if len(k) > 1: P[k] = P[k].mean(0)
            print(s, 'fold round', rnd, 'faces', len(bad), 'verts', len(vs))
    # 굳히기: 손 뼈 기본 자세는 회전이 없으므로 기본 위치 = 손 뼈 머리 + 손 뼈 기준 위치
    X[idx] = H['hand_' + s] + P; LAB[idx] = lab
    SI[idx] = [names.index('hand_' + s), 0, 0, 0]; SW[idx] = [1, 0, 0, 0]; baked[idx] = True
    print(s, len(idx), 'verts baked, gap pulled', int((cnt > 0).sum()))
    # 손 점은 모양 보정에서 뺀다(이미 굳힌 모양에 들어 있음)
    for nm in ('palmfill', 'knuckle', 'webfill'):
        mo = body['morph'].get(nm)
        if not mo: continue
        keep = [k for k, v in enumerate(mo['i']) if v not in pos]
        mo['d'] = [mo['d'][3 * k + c] for k in keep for c in range(3)]; mo['i'] = [mo['i'][k] for k in keep]
# 다듬기 7차 2판(2026-12-04): 손목 쪽까지 굳히기(EXT). 손목에서 손바닥 가운데까지의 점은 아래팔 끝 비틀림 뼈(lowertwist3)에도 묶여 있어 위 굳히기에서 빠졌고,
# 모델 안에서 편 손 자리에 남아 면 나누기·펴기를 함께 할 수 없었다(손바닥 아래쪽이 각진 원인). 이 점들도 주먹 쥔 자리(fist_bake.json의 xl·xr)로 옮긴다.
# 묶음값은 손가락·엄지 몫만 손 뼈로 합치고 비틀림 뼈 몫은 그대로 둔다(손목 비틀림은 전처럼 이어짐). 비틀림 뼈 몫이 큰 점일수록 원래 자리에 가깝게 둔다
ext = np.zeros(len(X), bool)
if EXT:
    for s in 'lr':
        rows = np.array(BK.get('x' + s, [])).reshape(-1, 4)
        if not len(rows): continue
        idx = rows[:, 0].astype(int); loc = rows[:, 1:]; hbn = names.index('hand_' + s); t3 = names.index('lowertwist3_' + s); fing = [k for k, n in enumerate(names) if n.endswith('_' + s) and n.split('_')[0] in ('thumb', 'index', 'middle', 'ring', 'pinky')]
        wt = (SW[idx] * (SI[idx] == t3)).sum(1); X[idx] += (H['hand_' + s] + loc - X[idx]) * (1 - wt)[:, None]
        for k in range(4):
            m = np.isin(SI[idx, k], fing); SI[idx[m], k] = hbn
        ext[idx] = True; LAB[idx] = -1; pos = set(idx.tolist())
        for nm in ('palmfill', 'knuckle', 'webfill'):
            mo = body['morph'].get(nm)
            if not mo: continue
            keep = [k for k, v in enumerate(mo['i']) if v not in pos]; mo['d'] = [mo['d'][3 * k + c] for k in keep for c in range(3)]; mo['i'] = [mo['i'][k] for k in keep]
        print(s, 'ext: wrist-side verts', len(idx), 'max move', round(float(np.linalg.norm((H['hand_' + s] + loc - X[idx]), axis=1).max()), 3))
def sidev(s):   # 그 손에 속한 점(손 뼈나 아래팔 끝 비틀림 뼈에 묶인 점)
    return ((SI == names.index('hand_' + s)) & (SW > 0)).any(1) | (((SI == names.index('lowertwist3_' + s)) & (SW > 0)).any(1) if 'lowertwist3_' + s in names else False)
UV = np.array(body['uv'], float); EDGE_OLD = None
def subdivide(X, UV, SI, SW, F, reg, g, NC, edge=None, lb=None):
    """굳힌 손 면(reg)을 한 번 나눈다(면 4배, Loop 방식: 새 점과 원래 점을 이웃 가중 평균으로 옮겨 둥글게).
    g = 같은 위치에 겹친 점 묶음(피부 그림 조각 경계). 범위 가장자리(손목 쪽)는 위치를 그대로 두고, 맞닿은 바깥 면도 함께 갈라 틈이 없게 한다.
    가장자리에서 FADE(2.5cm)까지는 둥글게 옮기는 양을 서서히 키운다: 한꺼번에 옮기면 손등에 가장자리 선이 생긴다(2026-12-04 확인). edge = 처음 가장자리 점 위치(두 번째부터 넘겨받음)"""
    Xg = np.zeros((g.max() + 1, 3)); cg = np.zeros(g.max() + 1); np.add.at(Xg, g, X); np.add.at(cg, g, 1); Xg /= np.maximum(cg, 1)[:, None]
    Fr = F[reg]; Gr = g[Fr]
    ed = {}                                                       # 묶음 모서리 → 맞은편 점들
    for t in Gr:
        for k in range(3):
            a, b, c = t[k], t[(k + 1) % 3], t[(k + 2) % 3]; ed.setdefault((min(a, b), max(a, b)), []).append(c)
    outer = set()                                                 # 범위 밖 면과 닿은 모서리
    for t in g[F[~reg]]:
        for k in range(3):
            a, b = t[k], t[(k + 1) % 3]; key = (min(a, b), max(a, b))
            if key in ed: outer.add(key)
    fixed = np.zeros(len(Xg), bool); nb = {}
    for (a, b), opp in ed.items():
        nb.setdefault(a, set()).add(b); nb.setdefault(b, set()).add(a)
        if len(opp) != 2 or (a, b) in outer: fixed[a] = fixed[b] = True
    if edge is None: edge = Xg[fixed]
    def fade(q):
        d = np.sqrt(((q[:, None] - edge[None]) ** 2).sum(2)).min(1) if len(edge) else np.full(len(q), 9.0)
        t = np.clip(d / FADE, 0, 1); t = t * t * (3 - 2 * t)
        if EDGE_OLD is not None and len(EDGE_OLD):   # WRIST로 범위를 넓혀도, 원래 굳힌 범위 가장자리 근처는 예전 세기에 가깝게(WKEEP) 둔다: 다 풀면 손바닥에 묻힌 손가락 끝 자리의 톱니가 커진다
            d2 = np.sqrt(((q[:, None] - EDGE_OLD[None]) ** 2).sum(2)).min(1); t2 = np.clip(d2 / FADE, 0, 1); t = t * (WKEEP + (1 - WKEEP) * t2 * t2 * (3 - 2 * t2))
        return t
    newg = {}; Xn = [Xg]; ng = len(Xg); lin = []
    for (a, b), opp in ed.items():
        if len(opp) == 2 and (a, b) not in outer: q = 0.375 * (Xg[a] + Xg[b]) + 0.125 * (Xg[opp[0]] + Xg[opp[1]])
        else: q = 0.5 * (Xg[a] + Xg[b])
        newg[(a, b)] = ng; ng += 1; Xn.append(q[None]); lin.append(0.5 * (Xg[a] + Xg[b]))
    Xg2 = np.concatenate(Xn)
    for v, ns in nb.items():
        if fixed[v]: continue
        n = len(ns); beta = 3 / 16 if n == 3 else 3 / (8 * n); Xg2[v] = (1 - n * beta) * Xg[v] + beta * Xg[list(ns)].sum(0)
    base = np.concatenate([Xg, np.array(lin).reshape(-1, 3)]); Xg2 = base + (Xg2 - base) * fade(base)[:, None]
    # 실제 점(그림 좌표가 다른 겹친 점은 따로)
    Xl = list(X); UVl = list(UV); SIl = list(SI); SWl = list(SW); gl = list(g); NCl = list(NC); mid = {}; lbl = list(lb)
    def midv(i, j):
        key = (min(i, j), max(i, j))
        if key not in mid:
            w = {}
            for v in (i, j):
                for k in range(4): w[SI[v, k]] = w.get(SI[v, k], 0) + 0.5 * SW[v, k]
            top = sorted(w.items(), key=lambda t: -t[1])[:4]; tot = sum(x[1] for x in top); top += [(0, 0)] * (4 - len(top))
            mid[key] = len(Xl); gk = newg[(min(g[i], g[j]), max(g[i], g[j]))]
            Xl.append(Xg2[gk]); UVl.append((UV[i] + UV[j]) / 2); SIl.append([x[0] for x in top]); SWl.append([x[1] / tot for x in top]); gl.append(gk); NCl.append(NC[i] + NC[j]); lbl.append(lb[i] if lb[i] == lb[j] else (-1 if min(lb[i], lb[j]) >= -1 else -2))   # 새 점 이름표: 두 끝이 같은 손가락이면 그 손가락, 아니면 손바닥
        return mid[key]
    Fn = []; rn = []
    for t, r in zip(F, reg):
        gt = g[t]; sp = [(min(gt[k], gt[(k + 1) % 3]), max(gt[k], gt[(k + 1) % 3])) in newg for k in range(3)]
        if r: sp = [True] * 3
        n = sum(sp)
        if n == 0: Fn.append(t); rn.append(False); continue
        m = [midv(t[k], t[(k + 1) % 3]) if sp[k] else None for k in range(3)]
        if n == 3: new = [(t[0], m[0], m[2]), (m[0], t[1], m[1]), (m[2], m[1], t[2]), (m[0], m[1], m[2])]
        elif n == 1:
            k = sp.index(True); a, b, c = t[k], t[(k + 1) % 3], t[(k + 2) % 3]; new = [(a, m[k], c), (m[k], b, c)]
        else:
            k = sp.index(False); a, b, c = t[(k + 1) % 3], t[(k + 2) % 3], t[k]; mab, mbc = m[(k + 1) % 3], m[(k + 2) % 3]   # 안 갈린 모서리는 c-a
            new = [(mab, b, mbc), (a, mab, mbc), (a, mbc, c)]
        Fn += new; rn += [bool(r)] * len(new)
    X2 = np.array(Xl); g2 = np.array(gl); X2 = Xg2[g2]             # 묶음 위치를 그대로(겹친 점은 같은 자리)
    NC2 = np.array(NCl); NC2 /= np.linalg.norm(NC2, axis=1, keepdims=True) + 1e-9
    return X2, np.array(UVl), np.array(SIl), np.array(SWl), np.array(Fn), np.array(rn), g2, NC2, edge, np.array(lbl)
# 겹친 점 묶음은 굳히기 전 위치로 만든 것(g)을 쓴다. 굳힌 뒤 위치로 묶으면 맞붙인 손가락 벽끼리 잘못 묶여 빛 방향이 섞인다
gb = g.copy()
def normals(X, F, gb):
    Nn = np.zeros_like(X); fn = np.cross(X[F[:, 1]] - X[F[:, 0]], X[F[:, 2]] - X[F[:, 0]])
    for k in range(3): np.add.at(Nn, F[:, k], fn)
    Gs = np.zeros((gb.max() + 1, 3)); np.add.at(Gs, gb, Nn); Nn = Gs[gb]; return Nn / (np.linalg.norm(Nn, axis=1, keepdims=True) + 1e-9)
Nn = None
if SUB:
    nv0 = len(X); reg = (baked | ext)[F].all(1); edge = None; NC = normals(X, F, gb)
    EDGE_OLD = None
    if WRIST > 0:   # 다듬기 6차: 면 나누는 범위를 손목 쪽 아래팔 피부까지 넓힌다(손바닥 아래쪽·손목이 굳힌 범위 밖이라 각져 보였음). 그쪽 점은 뼈 묶음값도 이웃 평균으로 이어받는다
        near = baked.copy()
        for s in 'lr':
            arm = [k for k, n in enumerate(names) if n.endswith('_' + s) and n.split('_')[0] in ('hand', 'lowerarm', 'lowertwist1', 'lowertwist2', 'lowertwist3', 'thumb', 'index', 'middle', 'ring', 'pinky')]
            wa = (SW * np.isin(SI, arm)).sum(1); near |= (wa > 0.99) & (np.linalg.norm(X - H['hand_' + s], axis=1) < WRIST)
        eb = E[baked[E[:, 0]] != baked[E[:, 1]]]; EDGE_OLD = X[np.unique(eb[baked[eb]])]
        reg = near[F].all(1)
    for lv in range(SUB): X, UV, SI, SW, F, reg, gb, NC, edge, LAB = subdivide(X, UV, SI, SW, F, reg, gb, NC, edge, LAB)
    print('subdivide x', SUB, ': verts', nv0, '->', len(X), 'tris', len(F))
    # 다듬기 7차(2026-12-04): 손가락에 눌린 손바닥(DENT). 손가락 끝마디가 손바닥 면을 뚫고 들어가 만나는 선이 톱니처럼 보였다. 나누기 전 손바닥은 큰 삼각형 몇 개뿐이라
    # (손가락 밑에 놓인 손바닥 점이 한 손에 5개) 나눈 뒤에 한다. 손바닥 쪽에서 본 손가락 높이 지도를 만들고, 손가락이 덮은 자리의 손바닥 피부(손가락·엄지 아닌 점)를
    # 손가락 겉면보다 DENTM만큼 뒤로 민다(최대 DENTX). 민 양을 이웃으로 번지게 해서(DENTS번) 눌린 자국이 완만하게 이어진다. 손가락은 그대로다
    if DENT:
        cD = 0.004; bcD = np.array([[i, j, 3 - i - j] for i in range(4) for j in range(4 - i)]) / 3.0
        for s in 'lr':
            hb = names.index('hand_' + s); O = H['hand_' + s]; Fh = F[reg & sidev(s)[F].all(1)]
            if not len(Fh): continue
            sd = H['pinky_01_' + s] - H['index_01_' + s]; sd /= np.linalg.norm(sd); fo = H['middle_01_' + s] - O; dor = np.cross(sd, fo) * (-1 if s == 'l' else 1); dor /= np.linalg.norm(dor); fo = fo - sd * (fo @ sd); fo /= np.linalg.norm(fo)
            Ff = Fh[(LAB[Fh] >= 1).all(1)]; SPd = ((X[Ff] - O)[:, None] * bcD[None, :, :, None]).sum(2).reshape(-1, 3); ua, uz, uk = SPd @ fo, SPd @ sd, -(SPd @ dor)
            a0d, z0d = ua.min() - 0.05, uz.min() - 0.05; ia = ((ua - a0d) / cD).astype(int); iz = ((uz - z0d) / cD).astype(int); kf = np.full((iz.max() + 14, ia.max() + 14), -9.0); np.maximum.at(kf, (iz, ia), uk)
            for it in range(DENTG):                                                                                           # 손가락 둘레 몇 칸까지 넓힘(가장자리 값 이어받기)
                pk = np.pad(kf, 1, constant_values=-9); nbm = np.max([pk[:-2, 1:-1], pk[2:, 1:-1], pk[1:-1, :-2], pk[1:-1, 2:]], 0); kf = np.where(kf < -5, nbm, kf)
            hv = np.unique(Fh); loc = {v: k for k, v in enumerate(hv)}; Eh = np.concatenate([Fh[:, [0, 1]], Fh[:, [1, 2]], Fh[:, [2, 0]]]); e0 = np.vectorize(loc.get)(Eh[:, 0]); e1 = np.vectorize(loc.get)(Eh[:, 1]); gh = gb[hv]
            if PSM:   # 손바닥 쪽 살(손가락·엄지 아닌 점)을 이웃 평균으로 편다: 손가락 뿌리 주름이 접히며 생긴 지그재그 날을 없앤다. 손등 쪽과 범위 가장자리는 그대로
                Q = X[hv] - O; wp = (LAB[hv] == -1) * np.clip(-(Q @ dor) / 0.08, 0, 1)   # 굳힌 손바닥 점만: 굳히지 않은 손목 쪽 점은 편 손 자리에 있어서 섞으면 찢어진다
                if edge is not None and len(edge): wp = wp * np.clip(np.sqrt(((X[hv][:, None] - edge[None]) ** 2).sum(2)).min(1) / FADE, 0, 1)
                for it in range(PSM):
                    acc = np.zeros((len(hv), 3)); deg = np.zeros(len(hv)); np.add.at(acc, e0, Q[e1]); np.add.at(deg, e0, 1)
                    Q = Q + (0.5 * wp)[:, None] * (acc / np.maximum(deg, 1)[:, None] - Q); G = np.zeros((gb.max() + 1, 3)); cg = np.zeros(gb.max() + 1); np.add.at(G, gh, Q); np.add.at(cg, gh, 1); Q = (G / np.maximum(cg, 1)[:, None])[gh]
                print(s, 'palm relax: verts', int((wp > 0.05).sum()), 'max move', round(float(np.linalg.norm(Q - (X[hv] - O), axis=1).max()), 3)); X[hv] = O + Q
            Q = X[hv] - O; va, vz, vk = Q @ fo, Q @ sd, -(Q @ dor)
            ja = ((va - a0d) / cD).astype(int); jz = ((vz - z0d) / cD).astype(int); ok = (ja >= 0) & (jz >= 0) & (ja < kf.shape[1]) & (jz < kf.shape[0]); kk = np.where(ok, kf[np.clip(jz, 0, kf.shape[0] - 1), np.clip(ja, 0, kf.shape[1] - 1)], -9.0)
            palm = LAB[hv] == -1; dl = np.where(palm & (kk > -5), np.clip(vk - (kk - DENTM), 0, DENTX), 0.0); n0d = int((dl > 0.002).sum())
            def tieD(d):
                G = np.zeros(gb.max() + 1); np.maximum.at(G, gh, d); return G[gh]
            dl = tieD(dl)
            for it in range(DENTS):
                acc = np.zeros(len(hv)); deg = np.zeros(len(hv)); np.add.at(acc, e0, dl[e1]); np.add.at(deg, e0, 1)
                dl = tieD(np.where(palm, np.maximum(dl, DENTF * acc / np.maximum(deg, 1)), 0.0))
            if edge is not None and len(edge): dl *= np.clip(np.sqrt(((X[hv][:, None] - edge[None]) ** 2).sum(2)).min(1) / FADE, 0, 1)   # 굳힌 범위 가장자리(손목 쪽)는 그대로
            X[hv] += dor[None] * dl[:, None]
            print(s, 'dent: palm verts under fingers', n0d, 'moved', int((dl > 0.002).sum()), 'max', round(float(dl.max()), 3))
    body['uv'] = np.round(UV, 5).tolist(); body['idx'] = F.ravel().astype(int).tolist()
    # 면 방향: 가장자리 근처(위치를 덜 옮긴 곳)는 나누기 전 방향을 이어받고, 멀어질수록 새 모양에서 계산한 방향으로. 새 모양으로만 계산하면 덜 옮긴 곳의 평평한 면이 삼각형 무늬로 드러난다
    d = np.full(len(X), 9.0)
    if len(edge):
        for k in range(0, len(X), 4000): d[k:k + 4000] = np.sqrt(((X[k:k + 4000, None] - edge[None]) ** 2).sum(2)).min(1)
    t = np.clip(d / FADE, 0, 1); t = (t * t * (3 - 2 * t))[:, None]
    Nn = NC * (1 - t) + normals(X, F, gb) * t; Nn /= np.linalg.norm(Nn, axis=1, keepdims=True) + 1e-9
# 다듬기 7차(2026-12-04): 검지 말린 속 구멍 막기(PLUG). 엄지 쪽에서 보면 검지 첫 마디 뒤·둘째 마디 위·손바닥 아래가 세모난 구멍으로 뚫려 속(깊이 1~2cm)이나 배경이 비쳤다.
# 손을 엄지 쪽에서 본 높이 지도를 만들고, 반지름 PLUGR 원으로 '닫기'(부풀렸다 깎기) 해서 좁고 깊은 구멍만 찾은 뒤, 그 자리에 테두리보다 PLUGD만큼 들어간 피부 막(새 면)을 덧댄다.
# 막의 가장자리는 둘레 피부 속에 묻혀 안 보인다. 피부 그림 좌표는 구멍 테두리의 한 점 것을 통째로 쓴다(한 가지 살색). 주변 피부를 당겨 오므리는 방법은 손가락 마디가 울퉁불퉁해져 버렸다
plugC = None; newC = []
plug = None
if PLUG:
    c_ = 0.003; n_ = 8; bc = np.array([[i, j, n_ - i - j] for i in range(n_ + 1) for j in range(n_ + 1 - i)]) / n_
    reg0 = (baked | ext)[F].all(1) if not SUB else reg; newX = []; newUV = []; newSI = []; newSW = []; newF = []; newN = []
    def morph(x, r, op, fill):
        out = x.copy(); R = int(round(r / c_)); pad = np.pad(x, R, constant_values=fill); h_, w_ = x.shape
        for dy in range(-R, R + 1):
            for dx in range(-R, R + 1):
                if dx * dx + dy * dy <= R * R: out = op(out, pad[R + dy:R + dy + h_, R + dx:R + dx + w_])
        return out
    for s in 'lr':
        hb = names.index('hand_' + s); Fs = F[reg0 & sidev(s)[F].all(1)]; O = H['hand_' + s]; BN = BK.get('bones_' + s)
        if not BN or not len(Fs): continue
        fw = H['middle_01_' + s] - O; fw /= np.linalg.norm(fw); sd = H['pinky_01_' + s] - H['index_01_' + s]; sd /= np.linalg.norm(sd); dor = np.cross(sd, fw) * (-1 if s == 'l' else 1); dor /= np.linalg.norm(dor); fw = fw - sd * (fw @ sd); fw /= np.linalg.norm(fw)   # 세 방향을 서로 직각으로(손가락 뿌리 선이 비스듬해서 그냥 쓰면 막이 어긋난 자리에 놓인다)
        SP = ((X[Fs] - O)[:, None] * bc[None, :, :, None]).sum(2).reshape(-1, 3); sa, sb, sh = SP @ fw, SP @ dor, -(SP @ sd)
        a0_, b0_ = sa.min() - 0.1, sb.min() - 0.1; ia = ((sa - a0_) / c_).astype(int); ib = ((sb - b0_) / c_).astype(int); hf = np.full((ib.max() + 22, ia.max() + 22), -9.0); np.maximum.at(hf, (ib, ia), sh)
        bg = hf < -5; lo = sh.min() - 0.05; hf[bg] = lo; cl = morph(morph(hf, PLUGR, np.maximum, -9), PLUGR, np.minimum, 9); diff = cl - hf
        Jm = np.mean([BN[f'index_{j}_{s}'] for j in ('01', '02', '03')], 0); ja, jb = (Jm @ fw - a0_) / c_, (Jm @ dor - b0_) / c_      # 구멍은 검지 세 마디 가운데 근처
        yy, xx = np.mgrid[0:hf.shape[0], 0:hf.shape[1]]; win = (np.abs(xx - ja) < PLUGW / c_) & (np.abs(yy - jb) < PLUGW / c_); core = win & ~bg & (diff > max(PLUGT, PLUGD))
        if not core.any(): print(s, 'plug: no hole'); continue
        k0 = np.unravel_index(np.where(core, diff, -1).argmax(), diff.shape); comp = np.zeros_like(core); comp[k0] = True                 # 가장 깊은 칸에서 이어진 덩어리만
        while True:
            gcomp = comp.copy(); gcomp[1:] |= comp[:-1]; gcomp[:-1] |= comp[1:]; gcomp[:, 1:] |= comp[:, :-1]; gcomp[:, :-1] |= comp[:, 1:]; gcomp &= core
            if (gcomp == comp).all(): break
            comp = gcomp
        patch = morph(comp.astype(float), 0.03, np.maximum, 0) > 0; er = comp.copy(); dist = np.zeros(comp.shape)
        while er.any():                                                                                                                      # 구멍 가장자리에서 안쪽으로 몇 칸인지 → 가운데로 갈수록 조금 더 오목하게(PLUGB)
            dist += er; e2 = er.copy(); e2[1:] &= er[:-1]; e2[:-1] &= er[1:]; e2[:, 1:] &= er[:, :-1]; e2[:, :-1] &= er[:, 1:]; er = e2
        tt = dist / max(dist.max(), 1); gro = np.sin(np.pi * np.clip(tt / PLUGG, 0, 1)); cen = np.clip((tt - PLUGG * 0.6) / (1 - PLUGG * 0.6), 0, 1); cen = cen * cen * (3 - 2 * cen)
        zp = cl - PLUGD - PLUGB * gro + PLUGC * cen   # 7차 2판: 테두리 바로 안쪽은 고랑, 가운데는 볼록(말려 들어간 검지 끝마디 살처럼). 전에는 가운데로 갈수록 오목한 접시 모양이라 평평한 막으로 보였다
        for it in range(40):                                                                                                                 # 막 높이를 조금 뭉갠다(닫기 결과는 계단처럼 평평)
            pz = np.pad(zp, 1, mode='edge'); zp = np.where(patch, (pz[:-2, 1:-1] + pz[2:, 1:-1] + pz[1:-1, :-2] + pz[1:-1, 2:] + 4 * zp) / 8, zp)
        ys, xs = np.where(patch); vid = -np.ones(patch.shape, int); vid[ys, xs] = np.arange(len(ys)) + len(X) + sum(len(v) for v in newX)
        Vp = O + fw * ((xs + 0.5) * c_ + a0_)[:, None] + dor * ((ys + 0.5) * c_ + b0_)[:, None] - sd * zp[ys, xs][:, None]
        gy, gx = np.gradient(zp); nrm = -sd[None] - fw[None] * (gx[ys, xs] / c_)[:, None] - dor[None] * (gy[ys, xs] / c_)[:, None]; nrm /= np.linalg.norm(nrm, axis=1, keepdims=True)   # 높이 지도의 면 방향(위 = 엄지 쪽)
        hv = np.unique(Fs); Q = X[hv] - O; cy_, cx_ = np.array(np.where(comp)).mean(1); near = ((Q @ fw - (cx_ * c_ + a0_)) ** 2 + (Q @ dor - (cy_ * c_ + b0_)) ** 2) < PLUGUV ** 2; kc = np.where(near)[0][np.argmax(-(Q[near] @ sd))]; uv0 = UV[hv[kc]]   # 구멍 둘레에서 엄지 쪽으로 가장 나온 피부 점(검지 옆면)의 살색
        q = patch[:-1, :-1] & patch[1:, :-1] & patch[:-1, 1:] & patch[1:, 1:]; qy, qx = np.where(q); A_, B_, C_, D_ = vid[qy, qx], vid[qy, qx + 1], vid[qy + 1, qx + 1], vid[qy + 1, qx]
        tri = np.concatenate([np.stack([A_, B_, C_], 1), np.stack([A_, C_, D_], 1)]); allV = np.concatenate([X] + newX + [Vp]) if newX else np.concatenate([X, Vp])
        fnn = np.cross(allV[tri[:, 1]] - allV[tri[:, 0]], allV[tri[:, 2]] - allV[tri[:, 0]]).sum(0)
        if fnn @ -sd < 0: tri = tri[:, ::-1]                                                                                               # 면이 엄지 쪽을 보게
        newX.append(Vp); newUV.append(np.tile(uv0, (len(Vp), 1))); newSI.append(np.tile([hb, 0, 0, 0], (len(Vp), 1))); newSW.append(np.tile([1.0, 0, 0, 0], (len(Vp), 1))); newF.append(tri); newN.append(nrm); newC.append(1 - PLUGAO * np.clip(tt[ys, xs] / 0.5, 0, 1))   # 7차 3판: 막은 자리는 안쪽으로 갈수록 어둡게(한 가지 살색이라 평평해 보이던 것). 몸 점 색(col)에 넣는다
        print(s, 'plug: hole cells', int(comp.sum()), 'depth max', round(float(diff[comp].max()), 3), 'see-through cells', int((comp & bg).sum()), 'patch verts', len(Vp), 'tris', len(tri))
    if newX: plugC = np.concatenate(newC)
    if newX: plug = (np.concatenate(newX), np.concatenate(newUV), np.concatenate(newSI), np.concatenate(newSW), np.concatenate(newF), np.concatenate(newN))
if NRM or SUB:   # 면 방향(빛 받는 방향)을 직접 계산해 넣는다: 같은 위치에 겹친 점(피부 그림 조각 경계)은 같은 방향으로 → 이음매 선이 안 보이게
    if Nn is None: Nn = normals(X, F, gb)
    body['n'] = np.round(Nn, 4).ravel().tolist()
if plug:
    if Nn is None: Nn = np.array(body['n']).reshape(-1, 3) if body.get('n') else normals(X, F, gb)
    X = np.concatenate([X, plug[0]]); UV = np.concatenate([UV, plug[1]]); SI = np.concatenate([SI, plug[2]]); SW = np.concatenate([SW, plug[3]]); F = np.concatenate([F, plug[4]]); Nn = np.concatenate([Nn, plug[5]])
    body['uv'] = np.round(UV, 5).tolist(); body['idx'] = F.ravel().astype(int).tolist(); body['n'] = np.round(Nn, 4).ravel().tolist()
body['pos'] = np.round(X, 5).tolist(); body['skinIndex'] = SI.ravel().astype(int).tolist(); body['skinWeight'] = np.round(SW.ravel(), 5).tolist()
if plugC is not None and PLUGAO > 0: body['col'] = [1.0] * (len(X) - len(plugC)) + np.round(plugC, 3).tolist()   # 막은 점은 맨 끝에 붙어 있다
json.dump(M, open(p, 'w'), separators=(',', ':'))
