# 가슴을 매끈한 둥근 모양으로 새로 올리기 (2026-12-05, 사용자 "가슴 부분 다시 다듬기")
# 예전 방식(size → bustpos → bustshape WIDTH)은 점을 좌우·위아래로 당겨 모아 면이 구겨지고 주름(골)이 생겼다. 여기서는 점의 좌우·높이는 그대로 두고 앞뒤(z)만 정한다
# python3 bustdome.py 입력.json 출력.json   (입력: teefine.py로 티셔츠 면을 나눈 모델. size.py·bustpos.py·bustshape.py 대신 쓴다)
# 1) 가슴 구역을 갈비뼈 앞면(RIB_Z)까지 평평하게(size.py의 BUST=0과 같은 식)  2) 좌우에 둥근 봉우리를 올림  3) 봉우리 사이에 티셔츠가 걸친 다리(BRIDGE)  4) 이음매만 살짝 고르게
#   H 나온 깊이, RX 밑넓이 반지름, UPK·DNK 위·아래 반지름 배율(위가 길면 물방울 꼴), XC·YC 꼭대기 자리, POW 클수록 봉긋(가장자리 완만), BRIDGE 0~1, FIT 아래 선 눌러 주기. 단위 0.1m
import json, os, sys
import numpy as np
E = lambda k, v: float(os.environ.get(k, v))
H, RX, UPK, DNK, XC, YC, POW, BR, FIT, RIB_Z = E('H', 0.41), E('RX', 0.45), E('UPK', 1.5), E('DNK', 0.95), E('XC', 0.63), E('YC', 3.49), E('POW', 1.5), E('BRIDGE', 0.3), E('FIT', 0), 1.18
ARM = ('upperarm', 'lowerarm', 'hand', 'index', 'middle', 'pinky', 'ring', 'thumb')
M = json.load(open(sys.argv[1])); arm = [i for i, b in enumerate(M['bones']) if b['name'].startswith(ARM)]
def ss(a, b, x):
    t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
for m in M['meshes']:
    if m['name'] != 'tee': continue
    P = np.array(m['pos'], float); SI = np.array(m['skinIndex']).reshape(len(P), -1); SW = np.array(m['skinWeight']).reshape(len(P), -1)
    keep = 1 - np.clip(sum(SW[:, j] * np.isin(SI[:, j], arm) for j in range(SI.shape[1])), 0, 1)
    x, y, z = P[:, 0].copy(), P[:, 1].copy(), P[:, 2].copy(); P0 = P.copy()
    key = {}; rep = np.array([key.setdefault(tuple(np.round(q, 4)), j) for j, q in enumerate(P)]); F = rep[np.array(m['idx']).reshape(-1, 3)]
    for _ in range(int(E('KSM', 12))):   # 팔 쪽 경계(keep)를 이웃과 고르게: 겨드랑이 옆에서 봉우리가 뚝 끊겨 접힌 선이 보이던 것(2026-12-05 "끝부분 정리")
        acc = np.zeros(len(P)); cnt = np.zeros(len(P))
        for a_, b_ in ((0, 1), (1, 2), (2, 0)):
            np.add.at(acc, F[:, a_], keep[F[:, b_]]); np.add.at(cnt, F[:, a_], 1); np.add.at(acc, F[:, b_], keep[F[:, a_]]); np.add.at(cnt, F[:, b_], 1)
        av = (acc / np.maximum(cnt, 1))[rep]; keep = np.minimum(keep, av) if _ < 4 else av   # 처음 몇 번은 안쪽으로 넓히고, 그다음은 그냥 고르게(경계가 선으로 남지 않게)
    reg = ss(E('YLO', 2.45), E('YLO', 2.45) + 0.25, y) * (1 - ss(4.7, 5.1, y)) * keep   # 아래 끝을 size.py(2.75~3.0)보다 낮게: 거기서 끊으면 원래 가슴 아랫부분이 덜 펴져 밑선에 혹이 남는다
    # 1) 바탕 펴기. 가운데는 평평한 판(RIB_Z), 옆구리 쪽(|x| > CX0)은 뒤로 둥글게 굽은 판: 평평한 판만 쓰면 판 끝과 옆면이 각지게 만나 "가슴과 몸이 만나는 곳"에 꺾인 선이 생겼다(2026-12-05)
    CX0, CXW, CRD = E('CX0', 0.55), E('CXW', 0.6), E('CRD', 0.3); tq = np.clip((np.abs(x) - CX0) / CXW, 0, 1.6)
    cap = RIB_Z - CRD * tq * tq; dcx = -CRD * 2 * tq / CXW * np.sign(x); nl = np.hypot(dcx, 1); nx, nz = -dcx / nl, 1 / nl   # 굽은 판의 바깥 방향(옆으로 갈수록 옆을 봄)
    front = z > cap
    z = np.where(front, cap + (z - cap) * (1 - reg), z)
    # 1-2) 편 자리의 점을 면 안에서 고르게 퍼뜨리기. 원래 가슴의 옆벽·밑면(옆이나 아래를 보던 면)은 펴면 한 줄로 겹쳐 납작하게 접힌 면이 되고, 그 접힌 줄이 "가슴과 몸이 만나는 곳"의 꺾인 선으로 보였다(2026-12-05 진단: 접힌 면 96개). 좌우·높이를 이웃 평균 쪽으로 옮기고 앞뒤는 판 위에 다시 얹는다
    capf = lambda xx: RIB_Z - CRD * np.clip((np.abs(xx) - CX0) / CXW, 0, 1.6) ** 2
    wr = reg * front; res = z - np.where(front, cap, z)
    for _ in range(int(E('RELAX', 40))):
        ax_ = np.zeros(len(P)); ay_ = np.zeros(len(P)); cnt = np.zeros(len(P))
        for a_, b_ in ((0, 1), (1, 2), (2, 0)):
            for s_, t_ in ((a_, b_), (b_, a_)):
                np.add.at(ax_, F[:, s_], x[F[:, t_]]); np.add.at(ay_, F[:, s_], y[F[:, t_]]); np.add.at(cnt, F[:, s_], 1)
        c_ = np.maximum(cnt, 1); x = (x + (ax_ / c_ - x) * 0.5 * wr)[rep]; y = (y + (ay_ / c_ - y) * 0.5 * wr)[rep]
    z = np.where(front, capf(x) + res, z); P[:, 1] = y
    tq = np.clip((np.abs(x) - CX0) / CXW, 0, 1.6); cap = capf(x)
    ry = RX * np.where(y > YC, UPK, DNK); v = (y - YC) / ry
    def dome(u): r2 = np.clip(u * u + v * v, 0, 1); return (1 - r2) ** POW
    # 가로 자리는 x가 아니라 "몸통 둘레를 따라 잰 거리": 봉우리 바깥 끝이 몸통 옆면보다 넓으면(XC+RXO > 몸 반폭) 옆구리에서 봉우리가 잘려 턱이 졌다. 둘레로 재면 옆면을 따라 감기며 0으로 끝난다(2026-12-05)
    EA, ZC = E('EA', 1.15), E('ZC', 0.35); EB = RIB_Z - ZC; th = np.arctan2(x / EA, (z - ZC) / EB); nx, nz = np.sin(th) / EA, np.cos(th) / EB; nl = np.hypot(nx, nz); nx, nz = nx / nl, nz / nl
    ax = np.abs(EA * th); d = dome((ax - XC) / np.where(ax > XC, E('RXO', RX), RX))   # RXO: 바깥쪽(겨드랑이 쪽) 반지름만 따로(작으면 옆으로 처진 부분이 줄어듦)
    b = BR * np.clip(1 - v * v, 0, 1) ** POW * (1 - ss(XC - 0.15, XC + 0.05, ax)); d = (d ** 4 + b ** 4) ** 0.25   # 3) 사이 다리(부드럽게 합침: 그냥 큰 쪽을 고르면 이음매가 울퉁불퉁)
    # (가운데 들어간 점을 갈비뼈 면까지 올리던 줄은 뺐다: 가슴 밑 배 쪽 점까지 올라가 테두리에 턱이 생겼다. 2026-12-05 "테두리가 부자연스럽다")
    DRP = E('DRAPE', 0)   # DRAPE: 밑선 정리. 가슴 아래에서 옷이 허리 쪽(YB)으로 비스듬히 내려오게(0이면 밑이 선반처럼 꺾여 들어감)
    if DRP:
        YB = E('YB', 2.5)
        u0 = (ax - XC) / np.where(ax > XC, E('RXO', RX), RX); c0 = np.clip(1 - u0 * u0, 0, 1) ** POW; c0 = (c0 ** 4 + (BR * (1 - ss(XC - 0.15, XC + 0.05, ax))) ** 4) ** 0.25   # 그 세로줄의 가장 높은 값(v=0)
        dr = DRP * c0 * np.clip((y - YB) / (YC - YB), 0, 1) ** 1.5 * (y < YC); d = (d ** 4 + dr ** 4) ** 0.25
    fw = 1 - ss(1.9, 2.4, np.abs(th))   # 등 쪽은 안 올린다(봉우리는 그 전에 이미 0). 올리는 방향은 몸통 면의 바깥 방향
    x = x + H * d * reg * fw * nx * E('SIDE', 1.0); z = z + H * d * reg * fw * nz; front = fw > 0; P[:, 0] = x
    if os.environ.get('DBG'): np.savez(os.environ['DBG'], P0=P0, zf=z - H * d * reg * fw * nz, d=d, reg=reg, th=th, keep=keep, x=x, z=z, F=F)
    if FIT: z = np.where(front, z - FIT * 0.1 * reg * ss(0.9, 1.3, -v) * (1 - ss(1.3, 2.2, -v)), z)   # 아래 선 또렷하게
    for _ in range(int(E('SMOOTH', 0))):                                           # 4) 고르기(기본 0 = 안 함. 점 간격이 고르지 않아 경사면에서 오히려 혹을 만든다. 쓰지 말 것)
        acc = np.zeros(len(P)); cnt = np.zeros(len(P))
        for a_, b_ in ((0, 1), (1, 2), (2, 0)):
            np.add.at(acc, F[:, a_], z[F[:, b_]]); np.add.at(cnt, F[:, a_], 1); np.add.at(acc, F[:, b_], z[F[:, a_]]); np.add.at(cnt, F[:, b_], 1)
        zs = np.where(cnt > 0, acc / np.maximum(cnt, 1), z)[rep]; k_ = 0.5 * reg * front; z = z + (zs - z) * k_; z = z[rep]
    k = front & (reg > 0.5); pk = 1   # 고르며 깎인 꼭대기 깊이를 H로 되돌림
    P[:, 2] = z; m['pos'] = P.tolist(); m.pop('n', None)
    print('bustdome: H', H, 'RX', RX, 'apex z %.2f' % z[reg > 0.5].max())
json.dump(M, open(sys.argv[2], 'w'), separators=(',', ':'))
