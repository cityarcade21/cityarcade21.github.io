# 잭 해병대 완전군장용 총 모양 10가지 (2026-12-11 잭의상4, 사용자 요청 "총 10가지"). 실제 제품을 그대로 베끼지 않은 일반적인 모습
# suit.py가 GUN=1~10이면 불러서 가슴 앞에 비스듬히 멘 총(메시 'gun')을 만든다. 단위는 케이 좌표(약 10cm), 앞(총구)이 +x, 위가 +y, 옆이 z
#  1 기본 카빈(가늠자)   2 카빈 + 짧은 조준경   3 긴 총열 자동소총 + 조준경 + 앞 손잡이   4 긴 소총(고정 개머리, 운반 손잡이)
#  5 카빈 + 총열 아래 유탄발사기   6 코요테색 카빈 + 조준경   7 저격소총(긴 총열·큰 조준경·양각대)   8 분대 기관총(탄통·양각대)
#  9 펌프식 산탄총   10 짧은 기관단총 + 소음기
# 그림 gun.jpg(`python3 gun.py <폴더>`)는 세로 띠 4개: u .125 검정 · .375 짙은 회색 · .625 코요테 · .875 쇠색
import numpy as np
BLK, GRY, COY, MET = 0.125, 0.375, 0.625, 0.875
def box(x0, x1, y0, y1, z0, z1, c):
    V8 = np.array([[x0, y0, z0], [x1, y0, z0], [x1, y1, z0], [x0, y1, z0], [x0, y0, z1], [x1, y0, z1], [x1, y1, z1], [x0, y1, z1]])
    P, F = [], []
    for q in ((4, 5, 6, 7), (1, 0, 3, 2), (0, 4, 7, 3), (5, 1, 2, 6), (3, 7, 6, 2), (0, 1, 5, 4)):
        b = len(P); P += [V8[i] for i in q]; F += [[b, b + 1, b + 2], [b, b + 2, b + 3]]
    return np.array(P, float), np.tile([c, 0.5], (len(P), 1)), np.array(F)
def cyl(x0, x1, r, y, z=0.0, c=BLK, n=10, r1=None):   # x 방향 원통(양끝 막음)
    r1 = r if r1 is None else r1; a = 2 * np.pi * np.arange(n) / n
    ring = lambda x, rr: np.stack([np.full(n, x), y + np.cos(a) * rr, z + np.sin(a) * rr], 1)
    P = np.vstack([ring(x0, r), ring(x1, r1), [[x0, y, z], [x1, y, z]]]); F = []
    for i in range(n):
        j = (i + 1) % n; F += [[i, j, n + j], [i, n + j, n + i], [2 * n, j, i], [2 * n + 1, n + i, n + j]]
    return P, np.tile([c, 0.5], (len(P), 1)), np.array(F)
def slant(P, x0, k):   # 손잡이처럼 아래로 갈수록 뒤로 기울임
    P = P.copy(); P[:, 0] += np.minimum(P[:, 1] - x0, 0) * k; return P
def build(kind):
    S = []; furn = COY if kind == 6 else BLK
    def add(p): S.append(p)
    L = {3: 6.2, 4: 6.6, 7: 7.6}.get(kind, 4.2)   # 총열 끝 x
    if kind == 9:   # 산탄총: 둥근 몸통, 펌프 손잡이, 아래 탄창 관, 나무색 대신 검정
        add(box(-0.4, 1.6, -0.1, 0.42, -0.16, 0.16, BLK)); add(cyl(1.6, 6.0, 0.1, 0.3, c=MET)); add(cyl(1.6, 5.2, 0.1, 0.05, c=GRY))
        add(cyl(2.4, 3.8, 0.18, 0.08, c=BLK)); add(box(-3.2, -0.4, -0.35, 0.38, -0.15, 0.15, BLK))
        p = box(0.0, 0.42, -0.85, -0.1, -0.12, 0.12, BLK); add((slant(p[0], -0.1, 0.35), p[1], p[2]))
    else:
        short = kind == 10
        rx0, rx1 = (-0.3, 1.6) if short else (-0.5, 2.2)
        add(box(rx0, rx1, -0.15, 0.45, -0.15, 0.15, BLK))                                   # 몸통
        add(box(rx0 + 0.2, rx1, 0.45, 0.55, -0.09, 0.09, GRY))                               # 위 레일
        hg = 3.2 if short else (5.0 if L > 5 else 4.0)
        add(box(rx1, hg, -0.05, 0.45, -0.19, 0.19, furn))                                    # 총열 덮개
        add(cyl(hg, L if not short else 3.6, 0.07, 0.2, c=MET))                              # 총열
        if kind == 10: add(cyl(3.6, 5.4, 0.17, 0.2, c=BLK))                                  # 소음기
        else: add(cyl(L, L + 0.4, 0.11, 0.2, c=BLK))                                         # 소염기
        if kind in (1, 4, 5): add(box(hg - 0.3, hg - 0.1, 0.45, 0.95, -0.05, 0.05, BLK))     # 앞 가늠쇠
        if kind == 4: add(box(0.2, 1.8, 0.55, 0.95, -0.06, 0.06, BLK)); add(box(-3.4, rx0, -0.4, 0.42, -0.16, 0.16, BLK))   # 운반 손잡이 · 고정 개머리
        else:
            add(cyl(-2.0 if not short else -1.4, rx0, 0.12, 0.25, c=BLK))                   # 개머리 관
            sx = -3.0 if not short else -2.1
            add(box(sx, sx + 1.3, -0.3, 0.45, -0.17, 0.17, furn))                           # 개머리판
        p = box(0.3, 0.75, -1.0, -0.1, -0.13, 0.13, furn); add((slant(p[0], -0.1, 0.35), p[1], p[2]))   # 손잡이
        if kind == 8:   # 분대 기관총: 큰 탄통 + 양각대
            add(box(0.6, 2.0, -1.4, -0.15, -0.35, 0.35, furn)); add(box(L - 0.9, L - 0.75, -1.6, 0.15, 0.12, 0.2, BLK)); add(box(L - 0.9, L - 0.75, -1.6, 0.15, -0.2, -0.12, BLK))
        elif kind == 10: add(box(0.9, 1.35, -1.3, -0.15, -0.11, 0.11, BLK))                 # 짧은 탄창
        else:
            m0 = 0.9; add(box(m0, m0 + 0.6, -0.9, -0.15, -0.13, 0.13, furn)); add(box(m0 + 0.12, m0 + 0.75, -1.6, -0.85, -0.13, 0.13, furn))   # 휜 탄창(두 토막)
        if kind in (2, 3, 6): add(cyl(0.2, 1.8, 0.2, 0.85, c=BLK, r1=0.24)); add(box(0.5, 0.7, 0.55, 0.7, -0.08, 0.08, BLK)); add(box(1.3, 1.5, 0.55, 0.7, -0.08, 0.08, BLK))   # 짧은 조준경
        if kind == 7: add(cyl(-0.2, 2.6, 0.26, 1.0, c=BLK, r1=0.34)); add(box(0.4, 0.6, 0.55, 0.8, -0.08, 0.08, BLK)); add(box(1.8, 2.0, 0.55, 0.8, -0.08, 0.08, BLK))   # 큰 조준경
        if kind in (3,): add(box(hg - 1.2, hg - 0.9, -0.9, -0.05, -0.1, 0.1, BLK))           # 앞 손잡이
        if kind == 5: add(cyl(rx1 + 0.2, hg - 0.2, 0.22, -0.35, c=GRY)); add(box(rx1 + 0.2, rx1 + 0.6, -0.65, -0.05, -0.12, 0.12, GRY))   # 유탄발사기
        if kind == 7:   # 양각대(접어 내린 다리 둘)
            for zz in (0.12, -0.2): add(box(hg - 0.6, hg - 0.45, -1.5, 0.0, zz, zz + 0.08, BLK))
    P, U, F = [], [], []; n = 0
    for p, u, f in S: P.append(p); U.append(u); F.append(f + n); n += len(p)
    return np.vstack(P), np.vstack(U), np.vstack(F)
def tex_real(path):   # 사실적인 총 그림: 띠마다 민무늬(v<.5)와 무늬(v>.5)
    from PIL import Image
    N = 256; v, u = np.mgrid[0:N, 0:N] / N; rng = np.random.default_rng(3)
    base = np.array([[30, 30, 32], [58, 59, 60], [36, 35, 34], [110, 112, 116]], float)
    A = base[np.minimum((u * 4).astype(int), 3)] + rng.normal(0, 3, (N, N, 1))
    pat = v > 0.5; vv = (v - 0.5) * 2
    A[pat & (u < 0.25) & ((vv * 14) % 1 < 0.45) & ((u * 4 * 8) % 1 > 0.3) & ((u * 4 * 8) % 1 < 0.7)] *= 0.35   # 총열 덮개 긴 구멍
    A[pat & (u >= 0.25) & (u < 0.5) & ((vv * 30) % 1 < 0.35)] *= 0.45                                          # 레일 홈
    A[(u >= 0.5) & (u < 0.75) & (((u * 160) % 1 < 0.3) | ((v * 160) % 1 < 0.3))] *= 0.7                        # 손잡이 오돌토돌
    A[pat & (u < 0.25) & ((vv * 6) % 1 < 0.08)] *= 0.6                                                         # 탄창 홈(같은 띠 재사용)
    A[(u >= 0.75)] *= (1 + 0.15 * np.sin(u * 60))[(u >= 0.75)][:, None]
    Image.fromarray(np.clip(A, 0, 255).astype(np.uint8)[::-1]).save(path, quality=92)
if __name__ == '__main__':   # python3 gun.py <출력폴더> [real] → gun.jpg(색 띠 4개) 또는 gun_real.jpg
    import sys, os
    from PIL import Image
    if len(sys.argv) > 2: tex_real(os.path.join(sys.argv[1], 'gun_real.jpg')); sys.exit()
    A = np.zeros((16, 64, 3), np.uint8)
    for i, c in enumerate(((28, 28, 30), (62, 63, 64), (150, 124, 86), (95, 97, 100))): A[:, i * 16:(i + 1) * 16] = c
    Image.fromarray(A).save(os.path.join(sys.argv[1], 'gun.jpg'), quality=95)

# ---- 2026-12-11 사용자 선택 3번을 "좀 더 사실적으로": 부품을 둥글게 나누고 세부를 더한 긴 총열 자동소총 (GUN=11)
# 그림 gun_real.jpg(`python3 gun.py <폴더> real`): u 띠 .0~.25 검정 · .25~.5 짙은 회색 · .5~.75 손잡이 오돌토돌 · .75~1 쇠. v<.5 민무늬, v>.5 무늬(구멍·홈)
def rpart(x0, x1, ys, zs, c, n=12, ex=0.5, pat=False, taper=None):
    """x 방향으로 늘인 둥근 네모(초타원 단면). ys·zs: 단면 반폭 중심 (yc, hy), (zc, hz). taper(t)→크기 배율. 양끝 막음"""
    (yc, hy), (zc, hz) = ys, zs; a = 2 * np.pi * np.arange(n) / n
    cy_, sz_ = np.sign(np.cos(a)) * np.abs(np.cos(a)) ** ex, np.sign(np.sin(a)) * np.abs(np.sin(a)) ** ex
    K = 6 if pat else 2; xs = np.linspace(x0, x1, K)
    P, U, F = [], [], []
    for k, x in enumerate(xs):
        t = k / (K - 1); f = taper(t) if taper else 1.0
        for i in range(n):
            P.append([x, yc + cy_[i] * hy * f, zc + sz_[i] * hz * f]); U.append([c + 0.02 + 0.2 * i / n, (0.55 + 0.4 * t) if pat else 0.25])
    for k in range(K - 1):
        for i in range(n):
            j = (i + 1) % n; a0, a1, b0, b1 = k * n + i, k * n + j, (k + 1) * n + i, (k + 1) * n + j
            F += [[a0, a1, b1], [a0, b1, b0]]
    m = len(P); P += [[x0, yc, zc], [x1, yc, zc]]; U += [[c + 0.1, 0.25]] * 2
    for i in range(n):
        j = (i + 1) % n; F += [[m, j, i], [m + 1, (K - 1) * n + i, (K - 1) * n + j]]
    return np.array(P, float), np.array(U, float), np.array(F)
def rot_xy(part, ang, pivot):   # 부품을 z축으로 돌림(손잡이·탄창 세우기)
    P, U, F = part; c, s = np.cos(ang), np.sin(ang); Q = P - pivot; Q = np.stack([Q[:, 0] * c - Q[:, 1] * s, Q[:, 0] * s + Q[:, 1] * c, Q[:, 2]], 1) + pivot
    return Q, U, F
def sweep(C, ha, hb, c, n=12, ex=0.35, pat=False):
    """xy 평면의 곡선 C(K×2)를 따라 둥근 네모 단면(곡선에 수직 반폭 ha, z 반폭 hb)을 늘임. 양끝 막음"""
    C = np.asarray(C, float); K = len(C); a = 2 * np.pi * np.arange(n) / n
    cu, sz_ = np.sign(np.cos(a)) * np.abs(np.cos(a)) ** ex, np.sign(np.sin(a)) * np.abs(np.sin(a)) ** ex
    tg = np.gradient(C, axis=0); tg /= np.linalg.norm(tg, axis=1, keepdims=True); nm = np.stack([-tg[:, 1], tg[:, 0]], 1)
    P, U, F = [], [], []
    for k in range(K):
        for i in range(n): P.append([C[k, 0] + nm[k, 0] * cu[i] * ha, C[k, 1] + nm[k, 1] * cu[i] * ha, sz_[i] * hb]); U.append([c + 0.02 + 0.2 * i / n, (0.55 + 0.4 * k / (K - 1)) if pat else 0.25])
    for k in range(K - 1):
        for i in range(n):
            j = (i + 1) % n; a0, a1, b0, b1 = k * n + i, k * n + j, (k + 1) * n + i, (k + 1) * n + j; F += [[a0, a1, b1], [a0, b1, b0]]
    m = len(P); P += [[C[0, 0], C[0, 1], 0], [C[-1, 0], C[-1, 1], 0]]; U += [[c + 0.1, 0.25]] * 2
    for i in range(n):
        j = (i + 1) % n; F += [[m, j, i], [m + 1, (K - 1) * n + i, (K - 1) * n + j]]
    return np.array(P, float), np.array(U, float), np.array(F)
def build_real():
    S = []; add = S.append; K0, K1, K2, K3 = 0.0, 0.25, 0.5, 0.75
    add(rpart(-0.6, 2.3, (0.38, 0.17), (0, 0.16), K0, ex=0.25))                     # 윗몸통
    add(rpart(-0.45, 1.7, (0.02, 0.2), (0, 0.15), K0, ex=0.3))                      # 아랫몸통
    add(rpart(0.85, 1.55, (-0.22, 0.12), (0, 0.17), K0, ex=0.3))                    # 탄창 넣는 곳(벌어짐)
    add(rpart(-0.6, 2.3, (0.6, 0.05), (0, 0.1), K1, ex=0.2, pat=True))              # 위 레일(홈)
    add(rpart(0.1, 0.9, (0.38, 0.1), (0.17, 0.02), K1))                             # 탄피 나가는 곳 덮개
    add(rpart(-0.75, -0.55, (0.5, 0.05), (0, 0.18), K1))                            # 장전 손잡이
    add(rpart(2.3, 6.0, (0.3, 0.24), (0, 0.24), K0, n=8, ex=0.9, pat=True))         # 긴 총열 덮개(팔각, 구멍 무늬)
    add(rpart(2.3, 6.0, (0.57, 0.04), (0, 0.09), K1, ex=0.2, pat=True))             # 덮개 위 레일
    add(cyl(6.0, 7.1, 0.075, 0.3, c=K3 + 0.1))                                     # 총열
    add(cyl(7.1, 7.6, 0.12, 0.3, c=K0 + 0.1, n=12))                                 # 소염기
    for zz in (-0.06, 0.06): add(box(7.35, 7.6, 0.36, 0.44, zz - 0.02, zz + 0.02, 0.1))   # 소염기 홈 흉내
    add(rpart(-2.0, -0.6, (0.3, 0.13), (0, 0.13), K0, n=12, ex=0.6))                # 개머리 관
    st = rpart(-3.35, -1.8, (0.1, 0.42), (0, 0.17), K0, ex=0.35, taper=lambda t: 0.85 + 0.15 * t); add(st)   # 개머리(뒤가 높음)
    add(rpart(-3.35, -2.15, (0.48, 0.08), (0, 0.15), K0, ex=0.35))                  # 뺨 받침
    add(rpart(-3.45, -3.32, (0.1, 0.46), (0, 0.18), K1, ex=0.3))                    # 고무 개머리판
    tk = np.linspace(0, 1, 6); add(sweep(np.stack([0.32 - 0.38 * tk, -0.05 - 0.95 * tk], 1), 0.19, 0.15, K2, ex=0.5))   # 손잡이(뒤로 기움)
    add(box(0.25, 0.9, -0.38, -0.33, -0.05, 0.05, 0.1)); add(box(0.25, 0.3, -0.38, -0.12, -0.05, 0.05, 0.1))  # 방아쇠울
    add(box(0.5, 0.56, -0.32, -0.12, -0.02, 0.02, 0.85))                             # 방아쇠
    tk = np.linspace(0, 1, 8); add(sweep(np.stack([1.22 + 0.45 * tk ** 1.6, -0.2 - 1.55 * tk], 1), 0.3, 0.13, K0, ex=0.3, pat=True))   # 앞으로 휜 탄창
    add(box(1.33, 2.0, -1.84, -1.72, -0.15, 0.15, 0.1))                               # 탄창 바닥판
    vg = rpart(-0.42, 0.0, (0, 0.11), (0, 0.11), K2, n=12, ex=0.8); vr = rot_xy(vg, np.pi / 2, np.zeros(3)); add((vr[0] + [4.6, 0.06, 0], vr[1], vr[2]))   # 앞 손잡이
    add(rpart(-0.3, 1.9, (1.12, 0.2), (0, 0.2), K0, n=16, ex=0.95))                  # 조준경 몸통
    add(rpart(1.9, 2.5, (1.12, 0.2), (0, 0.2), K0, n=16, ex=0.95, taper=lambda t: 1 + 0.45 * t))   # 대물렌즈 쪽 벌어짐
    add(rpart(-0.75, -0.3, (1.12, 0.2), (0, 0.2), K0, n=16, ex=0.95, taper=lambda t: 1.3 - 0.3 * t))   # 접안 쪽
    add(box(0.62, 0.98, 1.3, 1.52, -0.14, 0.14, K1 + 0.1))                          # 높이 조절 손잡이
    add(box(0.62, 0.98, 0.98, 1.26, 0.28, 0.42, K1 + 0.1))                          # 좌우 조절 손잡이
    for xr in (0.15, 1.45): add(rpart(xr, xr + 0.22, (0.82, 0.32), (0, 0.2), K0, ex=0.6))   # 조준경 고리
    for xs_ in (-3.3, 5.7): add(box(xs_, xs_ + 0.12, 0.05, 0.25, 0.18, 0.26, 0.85))   # 멜빵 고리
    P, U, F = [], [], []; n = 0
    for p, u, f in S: P.append(p); U.append(u); F.append(f + n); n += len(p)
    return np.vstack(P), np.vstack(U), np.vstack(F)
