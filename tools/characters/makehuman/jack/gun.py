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
if __name__ == '__main__':   # python3 gun.py <출력폴더> → gun.jpg(색 띠 4개)
    import sys, os
    from PIL import Image
    A = np.zeros((16, 64, 3), np.uint8)
    for i, c in enumerate(((28, 28, 30), (62, 63, 64), (150, 124, 86), (95, 97, 100))): A[:, i * 16:(i + 1) * 16] = c
    Image.fromarray(A).save(os.path.join(sys.argv[1], 'gun.jpg'), quality=95)
