# 비키니(2026-12-06 K 의상 11, 사용자 "다음은 비키니 흰색으로"): 몸 겉면을 그대로 본떠 살짝 띄운 천.
# 몸 점마다 '안쪽 정도' s(>0이면 천 안)를 정하고, 삼각형을 s=0 선에서 잘라(몸 면 크기와 상관없이 매끈한 테두리) 법선 쪽으로 OFF만큼 띄운다.
# 위: 삼각 컵 2개 + 밑 끈(가슴 아래 한 바퀴) + 목 뒤로 묶는 홀터 끈. 아래: 낮은 허리 삼각 팬티(옆은 띠).
# python3 bikini.py 기본몸.json 출력.json   (그림: tex 이름 NAME_01.jpg, 바탕은 tex_bikini 없이 단색 + 점 밝기로 가장자리 박음질)
import json, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from garment import Body, runs, mesh_json

SRC, DST = sys.argv[1], sys.argv[2]
E = lambda k, d: float(os.environ.get(k, d))
NAME = os.environ.get('NAME', 'bikini')
B = Body(json.load(open(SRC))); P = B.P; N = B.N; trunk = ~B.isarm & ~B.ishead
UV = np.array(B.mesh['uv'], float)
x, y, z = P[:, 0], P[:, 1], P[:, 2]; ax = np.abs(x)


def tri_sdf(px, py, A, Bv, C):   # 2D 삼각형 안쪽 거리(+ 안, - 밖)
    ar = (Bv[0] - A[0]) * (C[1] - A[1]) - (Bv[1] - A[1]) * (C[0] - A[0]); sg = 1 if ar > 0 else -1
    out = np.full(len(px), np.inf)
    for a, b in ((A, Bv), (Bv, C), (C, A)):
        ex, ey = b[0] - a[0], b[1] - a[1]; L = np.hypot(ex, ey)
        out = np.minimum(out, sg * ((b[0] - a[0]) * (py - a[1]) - (b[1] - a[1]) * (px - a[0])) / L)
    return out


def seg2(px, py, pts):   # 2D 꺾은선까지 거리
    d = np.full(len(px), np.inf)
    for a, b in zip(pts[:-1], pts[1:]):
        ex, ey = b[0] - a[0], b[1] - a[1]; t = np.clip(((px - a[0]) * ex + (py - a[1]) * ey) / (ex * ex + ey * ey), 0, 1)
        d = np.minimum(d, np.hypot(px - a[0] - t * ex, py - a[1] - t * ey))
    return d


def poly_dist(Q, pts):   # 점들 Q에서 꺾은선 pts까지 3D 거리
    d = np.full(len(Q), np.inf)
    for a, b in zip(pts[:-1], pts[1:]):
        ab = b - a
        if ab @ ab < 1e-12: continue
        t = np.clip(((Q - a) @ ab) / (ab @ ab), 0, 1)
        d = np.minimum(d, np.linalg.norm(Q - (a + t[:, None] * ab), axis=1))
    return d


def snap(p):   # 대략 자리 → 가장 가까운 몸 겉면 점(몸통만)
    idx = np.nonzero(trunk | B.ishead)[0]; return P[idx[np.argmin(np.linalg.norm(P[idx] - p, axis=1))]]


def path(ctrl, n=40):   # 조절점을 잇고 잘게 나눠 몸 겉면에 붙인 끈 길
    ctrl = [snap(np.array(c, float)) for c in ctrl]; out = []
    for a, b in zip(ctrl[:-1], ctrl[1:]):
        for t in np.linspace(0, 1, n, endpoint=False): out.append(snap(a + (b - a) * t))
    out.append(ctrl[-1]); return np.array(out)


def fields(P, N, trunk, head):   # 점마다 천 안쪽 정도(위, 아래). 몸 면을 잘게 나눈 뒤에도 다시 계산하려고 함수로
    x, y, z = P[:, 0], P[:, 1], P[:, 2]; ax = np.abs(x)
    # ---- 위(브라) ----
    CB = E('CB', 3.64); CT = E('CT', 4.92); CI = E('CI', 0.2); CO = E('CO', 1.42); CX = E('CX', 0.74)
    front = (z > E('CUPZ', 0.55)) & (N[:, 2] > E('CUPN', -0.1)) & trunk   # CUPZ·CUPN: 컵을 앞면에만 두는 기준(가슴 폭이 좁은 몸은 낮춰야 컵 바깥 모서리가 톱니로 잘리지 않음)
    A_, B_, C_ = (CI, CB), (CO, CB + 0.06), (CX, CT)
    cup = np.where(front & (y > 3.2) & (y < 5.3), tri_sdf(ax, y, A_, B_, C_), -9)
    if E('WRAP', 0) > 0:   # 컵이 옆을 감싸는 정도를 몸통 둘레 각도로 매끈하게 자름(앞 0°, 옆 90°, 법선 기준 CUPN은 톱니가 남, 2026-12-13 케이 흰 비키니)
        # WTOP: 위로 갈수록 덜 감쌈(바깥 테두리가 세로로 잘리지 않고 비스듬하게). WY0·WBOT: 컵 바깥 끝을 WY0 높이(옆 끈 BKY)로 뾰족하게 모음(아래로도 WBOT만큼 덜 감쌈, WTN 끈 바로 위 0.25 안에서 덜 감쌈, 끈과 자연스럽게 이어지게)
        ang = np.degrees(np.arctan2(ax, z - E('WZ0', 0.5)))
        ss = (lambda t: np.clip(t, 0, 1) ** 2 * (3 - 2 * np.clip(t, 0, 1))) if E('WSM', 0) > 0 else (lambda t: np.clip(t, 0, 1))   # WSM>0: 꺾임 없는 곡선(smoothstep) + 두 경계를 부드럽게 합침(반경 WSM)
        Y0 = E('WY0', CB); lim = np.maximum(E('WRAP', 0) - E('WTOP', 0) * ss((y - Y0) / (CT - Y0)) - E('WBOT', 0) * ss((Y0 - y) / 0.3) - E('WTN', 0) * ss((y - Y0) / 0.25), E('WMIN', 55))
        ta, wa = tri_sdf(ax, y, A_, B_, C_), (lim - ang) * 0.02; k_ = E('WSM', 0)
        cm = -k_ * np.logaddexp(-ta / k_, -wa / k_) if k_ > 0 else np.minimum(ta, wa)
        cup = np.where(trunk & (z > E('WZMIN', -0.1)) & (y > 3.2) & (y < 5.3), cm, -9)
    if E('CBC', 0) > 0:   # 컵 아랫선을 가슴 밑 곡선처럼 둥글게(가운데 CBX에서 가장 낮고 안·밖 끝으로 CBC만큼 올라감, 2026-12-13 베스 비키니)
        xm = E('CBX', (CI + CO) / 2); hw_ = (CO - CI) / 2
        yb = CB + E('CBC', 0) * ((ax - xm) / hw_) ** 2
        yb = yb + E('CBO', 0) * np.clip((ax - xm) / hw_, 0, 1.5) ** 2   # 바깥쪽만 더 올림(넓은 컵이 옆구리로 판처럼 퍼지지 않게)
        cup = np.where(cup > -9, np.minimum(cup, y - yb), -9)
    BY, BW = E('BY', 3.6), E('BW', 0.06)
    band = np.where(trunk & (y > 3.0) & (y < 4.2), BW - np.abs(y - BY), -9)
    if E('NOBAND', 0) > 0:   # 밑 끈 없이 두 컵 사이만 가는 끈(CTRW 반폭, CTRY 높이, 2026-12-13 베스 비키니)
        band = np.where(front & (ax < E('CI', 0.2) + 0.12) & (y > 3.0) & (y < 4.2), E('CTRW', 0.025) - np.abs(y - E('CTRY', E('CB', 3.64) + 0.04)), -9)
    if E('BACKS', 0) > 0:   # 컵 바깥 모서리에서 옆·뒤로 도는 가는 끈(BKY 높이, BKW 반폭, BKG 앞(컵 쪽)으로 갈수록 넓힘, 앞 |x|<BKX는 컵 자리라 뺌, 2026-12-13 케이 흰 비키니)
        sb = np.where(trunk & (y > 3.0) & (y < 4.6) & ((ax > E('BKX', 1.1)) | (z < E('BKZ', 0.3))), E('BKW', 0.025) + E('BKG', 0) * np.clip(z / 0.9, 0, 1) - np.abs(y - E('BKY', 3.95)), -9)
        band = np.maximum(band, sb)
    SW = E('SW', 0.045)
    # 홀터 끈: 앞(목 중심보다 앞)은 컵 꼭대기 → 목 옆, 뒤는 목 옆 → 목 뒤 가운데. 앞에서 본 (x, y) 평면 거리라 매끈함
    NX, NY = E('NX', 0.42), E('NY', 6.0)
    fpts = [(CX, CT - 0.05), (NX, NY)]; bpts = [(NX, NY), (0.0, NY + E('NBY', 0.12))]
    zc = np.interp(y, [5.0, 5.6, 6.3], [0.8, 0.3, 0.0])
    hf = np.where(z > zc, SW - seg2(ax, y, fpts), -9); hb = np.where(z <= zc, SW - seg2(ax, y, bpts), -9)
    hal = np.where((ax < 1.0) & (y > CT - 0.3) & (y < 6.5), np.maximum(hf, hb), -9)   # 쇄골 쪽 살은 팔 뼈에 붙어 있어 몸통 조건을 쓰면 끈이 끊김
    TOP = os.environ.get('TOP', 'tri')
    zf = np.clip((z - 0.0) / 0.8, 0, 1)   # 0 뒤 ~ 1 앞(옆은 그 사이)
    if TOP == 'bandeau':   # 끈 없는 튜브 탑: 가슴 아래 BBOT ~ 앞 윗선 BTF(가운데는 BTC만큼 낮게)·뒤 윗선 BTB
        yt = E('BTB', 3.98) + (E('BTF', 4.62) - E('BTB', 3.98)) * zf - E('BTC', 0.12) * np.exp(-(ax / 0.35) ** 2) * zf
        cup = np.where(trunk & (y > 3.0) & (y < 5.2), np.minimum(yt - y, y - E('BBOT', 3.56)), -9); hal = band = np.full(len(y), -9.0)
    elif TOP == 'sport':   # 스포티 크롭 탑: 둥근 앞목(SNF)·등(SNB), 어깨 위로 넘어가는 넓은 끈(SX0~SX1)
        yn = E('SNB', 4.55) + (E('SNF', 4.72) - E('SNB', 4.55)) * zf + E('SNK', 0.9) * np.clip(ax / 1.0, 0, 1.3) ** 2
        X0, X1 = E('SX0', 0.6), E('SX1', 0.98)
        okm = np.where(y > E('SARM', 4.7), ax < 1.6, trunk)   # 어깨 쪽 살은 팔 뼈에 붙어 있어 몸통 조건 대신 매끈한 진동둘레(arm)로 자름
        arm = X1 + E('SAK', 0.6) * np.clip(5.25 - y, 0, 1) - ax
        body_ = np.where(okm & (y > 3.0) & (y < 6.0), np.minimum.reduce([yn - y, y - E('SBOT', 3.5), arm]), -9)
        strap = np.where((y > 4.5) & (y < 6.4) & (ax < 1.6), np.minimum(ax - X0, X1 - ax), -9)
        cup = np.maximum(body_, strap); hal = band = np.full(len(y), -9.0)
    elif TOP == 'bra':   # 끈 달린 발코넷 브라(2026-12-07 K 의상 15 란제리): bandeau 식 컵(가운데 BTC만큼 깊게 파임) + 어깨 끈(BX0~BX1, 앞·뒤로 넘어감)
        yt = E('BTB', 3.98) + (E('BTF', 4.62) - E('BTB', 3.98)) * zf - E('BTC', 0.12) * np.exp(-(ax / E('BTCW', 0.35)) ** 2) * zf
        cup = np.where(trunk & (y > 3.0) & (y < 5.2), np.minimum(yt - y, y - E('BBOT', 3.56)), -9)
        X0, X1 = E('BX0', 0.66), E('BX1', 0.74)
        okm = np.where(y > 4.7, ax < 1.6, trunk)
        strap = np.where(okm & (y > yt - 0.08) & (y < 6.5), np.minimum(ax - X0, X1 - ax), -9)
        hal = strap; band = np.full(len(y), -9.0)
    s_top = np.maximum.reduce([cup, band, hal])
    if TOP == 'garter':    # 가터벨트(K 의상 15): 허리 띠(GB0~GB1) + 앞·뒤 가는 끈(GXF·GXB 둘레, GSW 폭)이 스타킹 윗단 GEND까지
        belt = np.where(trunk & (y > 1.0) & (y < 3.2), np.minimum(y - E('GB0', 1.85), E('GB1', 2.3) - y), -9)
        GSW = E('GSW', 0.035); GEND = E('GEND', -1.45)
        leg = trunk & (y < E('GB0', 1.85) + 0.05) & (y > GEND)
        # 다리마다 중심 x(높이 따라)에서 앞 끈은 GXF만큼 바깥, 뒤 끈은 GXB만큼 바깥
        xc = np.interp(y, [-2.0, -1.0, 0.0, 1.0, 2.0], E('XC', 0.0) + np.array([0.95, 0.95, 0.9, 0.85, 0.85]))
        fr = np.where(leg & (z > E('GZF', 0.45)), GSW - np.abs(ax - (xc + E('GXF', -0.12))), -9)
        bk = np.where(leg & (z < E('GZB', 0.0)), GSW - np.abs(ax - (xc + E('GXB', 0.1))), -9)
        endc = np.minimum(y - GEND, 9)
        s = np.maximum(belt, np.minimum(np.maximum(fr, bk), endc))
        return s, np.full(len(y), -9.0), np.maximum(fr, bk)
    if TOP == 'leotard':   # 바니걸 레오타드(2026-12-07 K 의상 14): 끈 없는 하트 윗선(bandeau 식) ~ 옆 LOWY까지 통 + 그 아래는 하이컷 삼각
        yt = E('BTB', 4.0) + (E('BTF', 4.7) - E('BTB', 4.0)) * zf - E('BTC', 0.14) * np.exp(-(ax / 0.35) ** 2) * zf
        LOWY = E('LOWY', 2.05)
        tube = np.where(trunk & (y > 1.0) & (y < 5.3), np.minimum(yt - y, y - LOWY), -9)
        pel = trunk & (y < LOWY + 0.4) & (y > -0.6); back = z < E('ZC', 0.1)
        hw = E('HW0', 0.2) + (y - E('YC', 0.25)) * np.where(back, E('KB', 1.35), E('KF', 0.95))
        tri = np.where(pel, np.minimum(LOWY + 0.3 - y, hw - ax), -9)
        return np.maximum(tube, tri), np.full(len(y), -9.0), np.full(len(y), -9.0)
    if TOP == 'shoes':     # 굽 낮은 구두(펌프스): 발등 앞쪽이 깊게 파인 윗선(뒤 SHB, 앞 SHF)
        yt = E('SHB', -7.25) + (E('SHF', -7.75) - E('SHB', -7.25)) * np.clip((z - 0.3) / 1.2, 0, 1)
        return np.where(trunk & (y < -6.5), yt - y, -9), np.full(len(y), -9.0), np.full(len(y), -9.0)
    if TOP == 'tights':    # 스타킹: 다리 전체 + 골반(레오타드 아래) — 망사는 투명 그림(ALPHA=1)
        st = np.where(trunk & (y < E('TTOP', 1.6)) & (y > E('TANK', -6.3)), np.minimum(E('TTOP', 1.6) - y, y - E('TANK', -6.3)), -9)
        if E('TCLEAN', 0) > 0:   # 2026-12-25 미진 요가팬츠: 선 바로 밖을 -9로 끊으면 자르는 자리가 몸 점으로 끌려가 허리선·밑단이 톱니가 됨 → 다리·몸통에서는 거리 그대로. TSIDE = 옆 밑단을 그만큼 올림(짧은 바지)
            hemy = E('TANK', -6.3) + E('TSIDE', 0) * np.clip((ax - 0.5) / 1.2, 0, 1) ** 1.5
            st = np.where(trunk, np.minimum(E('TTOP', 1.6) - y, y - hemy), -9)
        return st, np.full(len(y), -9.0), np.full(len(y), -9.0)

    # ---- 아래(팬티) ----
    pel = (trunk) & (y < 2.8) & (y > -0.6)
    back = z < E('ZC', 0.1)
    K = np.where(back, E('KB', 1.35), E('KF', 1.0))
    TOPF, TOPB = E('TOPF', 1.7), E('TOPB', 1.82)
    ytop = np.where(back, TOPB, TOPF) + 0.08 * (ax / 1.7)
    KBL = E('KBLEND', 0)   # 앞뒤 폭(KF↔KB)·윗선을 옆에서 z 폭 KBL만큼 고르게 이음(옆 계단 없앰, 2026-12-13 베스 비키니). 0이면 예전 그대로
    if KBL > 0:
        t_ = np.clip((E('ZC', 0.1) + KBL - z) / (2 * KBL), 0, 1); t_ = t_ * t_ * (3 - 2 * t_)
        K = E('KF', 1.0) + (E('KB', 1.35) - E('KF', 1.0)) * t_; ytop = TOPF + (TOPB - TOPF) * t_ + 0.08 * (ax / 1.7)
    hw = E('HW0', 0.2) + (y - E('YC', 0.25)) * K
    s1 = np.minimum(ytop - y, hw - ax)
    s2 = np.minimum(ytop - y, y - (ytop - E('SBAND', 0.13)))
    BSMK = E('BSMK', 0)   # 팬티 삼각과 옆 띠가 만나는 모서리를 둥글게(부드러운 max, 2026-12-13 베스 비키니). 0이면 예전 그대로
    if BSMK > 0: h_ = np.clip(0.5 + 0.5 * (s2 - s1) / BSMK, 0, 1); s12 = s1 + (s2 - s1) * h_ + BSMK * h_ * (1 - h_)
    else: s12 = np.maximum(s1, s2)
    s_bot = np.where(pel, s12, -9)
    thin = np.maximum(band, hal)
    if E('SBAND', 0.13) < 0.1: thin = np.maximum(thin, np.where(pel, s2, -9))   # 옆 끈 팬티: 옆 끈도 잘게
    return s_top, s_bot, thin   # 셋째: 가는 끈(밑 끈·홀터)만 — 잘게 나눌 곳

def subdivide(P, N, UV, D, tr, hd, F, it=int(E('SUB', 2)), band=E('SUBB', 0.03)):
    """천 테두리 가까운 몸 면만 잘게(한 번에 변을 반으로). 가는 끈이 몸 점 사이에 빠지지 않게"""
    for _ in range(it):
        st = fields(P, N, tr > 0.5, hd > 0.5)[2]
        sel = np.zeros(len(F), bool)
        Pc = P[F].mean(1); Nc = N[F].mean(1); Nc /= np.linalg.norm(Nc, axis=1)[:, None] + 1e-12
        ct = fields(Pc, Nc, tr[F].min(1) > 0.5, hd[F].max(1) > 0.5)[2]   # 큰 면 한가운데를 지나는 가는 끈(꼭짓점은 모두 밖)도 잡게
        for s, sc in ((st, ct),):
            S = s[F]; sel |= ((S.max(1) > -band) | (sc > -band)) & (np.minimum(S.min(1), sc) < band)
        # 그림 이음선에서는 같은 자리에 점이 둘(그림 좌표만 다름) → 나눌 변은 자리(용접 번호)로 정해야 양쪽이 같이 나뉘어 틈이 안 생김
        g = np.unique(np.round(P, 4), axis=0, return_inverse=True)[1].ravel()
        gk = lambda a, b: (g[a], g[b]) if g[a] < g[b] else (g[b], g[a])
        split = set()
        for f in F[sel]:
            for k in range(3): split.add(gk(f[k], f[(k + 1) % 3]))
        mids = {}
        for f in F:
            for k in range(3):
                a, b = f[k], f[(k + 1) % 3]
                if gk(a, b) in split:
                    kk = (a, b) if a < b else (b, a)
                    if kk not in mids: mids[kk] = len(P) + len(mids)
        if not mids: break
        ks = list(mids.keys()); A_ = np.array([k[0] for k in ks]); B2 = np.array([k[1] for k in ks])
        P = np.concatenate([P, (P[A_] + P[B2]) / 2]); N = np.concatenate([N, (N[A_] + N[B2]) / 2])
        N /= np.linalg.norm(N, axis=1)[:, None] + 1e-12
        UV = np.concatenate([UV, (UV[A_] + UV[B2]) / 2]); D = np.concatenate([D, (D[A_] + D[B2]) / 2])
        tr = np.concatenate([tr, np.minimum(tr[A_], tr[B2])]); hd = np.concatenate([hd, np.maximum(hd[A_], hd[B2])])
        NF = []
        for f in F:
            m = [mids.get((min(f[k], f[(k + 1) % 3]), max(f[k], f[(k + 1) % 3]))) for k in range(3)]
            c = sum(v is not None for v in m)
            if c == 0: NF.append(f); continue
            if c == 3:
                a, b, cc = f; ab, bc, ca = m; NF += [[a, ab, ca], [ab, b, bc], [ca, bc, cc], [ab, bc, ca]]; continue
            # 한두 변만 나뉜 면(이웃 면이 나뉨): 나뉜 변의 가운데 점에서 부채꼴로
            k0 = next(k for k in range(3) if m[k] is not None)
            ring = []
            for k in range(3):
                kk = (k0 + k) % 3; ring.append(f[kk])
                if m[kk] is not None: ring.append(m[kk])
            # ring은 꼭짓점·가운데 점을 차례로. 첫 가운데 점(ring[1])에서 부채꼴
            r = ring[1:] + ring[:1]
            for k in range(1, len(r) - 1): NF.append([r[0], r[k], r[k + 1]])
        F = np.array(NF)
    return P, N, UV, D, tr, hd, F

def build(s, off, name_part, P, N, UV, D, F):
    S = s[F]
    verts = {}; pos = []; uv = []; W = []; nrm = []; sv = []
    def vid(key, p, u, w, n_, sval):
        if key not in verts:
            verts[key] = len(pos); pos.append(p); uv.append(u); W.append(w); nrm.append(n_); sv.append(sval)
        return verts[key]
    def orig(i): return vid(('v', i), P[i], UV[i], D[i], N[i], s[i])
    def cut(i, j):
        a, b = (i, j) if i < j else (j, i); t = s[a] / (s[a] - s[b])
        return vid(('e', a, b), P[a] + (P[b] - P[a]) * t, UV[a] + (UV[b] - UV[a]) * t, D[a] + (D[b] - D[a]) * t,
                   N[a] + (N[b] - N[a]) * t, 0.0)
    out = []
    for f, sf in zip(F, S):
        if (sf <= 0).all(): continue
        if (sf > 0).all(): out.append([orig(f[0]), orig(f[1]), orig(f[2])]); continue
        poly = []
        for k in range(3):
            i, j = f[k], f[(k + 1) % 3]
            if s[i] > 0: poly.append(orig(i))
            if (s[i] > 0) != (s[j] > 0): poly.append(cut(i, j))
        for k in range(1, len(poly) - 1): out.append([poly[0], poly[k], poly[k + 1]])
    pos = np.array(pos); nrm = np.array(nrm); nrm /= np.linalg.norm(nrm, axis=1)[:, None] + 1e-12
    pos = pos + nrm * off
    if name_part == 'top' and E('BRIDGE', 0) > 0:   # 가슴 사이 골로 파고들지 않고 건너가게(밴도·스포티): 같은 높이 가슴 앞 끝에서 가운데로 갈수록 BRIDGE만큼 낮춘 면보다 앞으로
        ys_ = np.linspace(3.3, 5.0, 35); zA = np.array([P[(np.abs(P[:, 1] - yy) < 0.05) & (np.abs(P[:, 0]) > 0.5) & (np.abs(P[:, 0]) < 1.2), 2].max() for yy in ys_])
        ax_ = np.abs(pos[:, 0]); zb = np.interp(pos[:, 1], ys_, zA) + off - E('BRIDGE', 0) * np.clip((0.88 - ax_) / 0.88, 0, 1) ** 2
        m_ = (pos[:, 2] > 0.3) & (ax_ < 0.88) & (pos[:, 1] > 3.3) & (pos[:, 1] < 5.0)
        pos[m_, 2] = np.maximum(pos[m_, 2], zb[m_])
    W = np.array(W); uv = np.array(uv); sv = np.array(sv); out = np.array(out)
    print(name_part, 'verts', len(pos), 'tris', len(out))
    return pos, uv, W, out, sv


s_top, s_bot, _ = fields(P, N, trunk, B.ishead)
P2, N2, UV2, D2, tr2, hd2, F2 = subdivide(P, N, UV, B.D, trunk.astype(float), B.ishead.astype(float), B.F)
st2, sb2, _ = fields(P2, N2, tr2 > 0.5, hd2 > 0.5)
if os.environ.get('NOBOT') == '1': sb2 = np.full(len(sb2), -9.0); s_bot = np.full(len(s_bot), -9.0)   # 위만(2026-12-10 사용자 '상의만 비키니')
parts = []
for s, off, nm in ((st2, E('OFFT', 0.03), 'top'), (sb2, E('OFFB', 0.022), 'bottom')):
    if (s > 0).sum() == 0: continue
    parts.append(build(s, off, nm, P2, N2, UV2, D2, F2))
off_ = 0; pos, uv, W, Fs, sv = [], [], [], [], []
for p_, u_, w_, f_, s_ in parts:
    pos.append(p_); uv.append(u_); W.append(w_); Fs.append(f_ + off_); sv.append(s_); off_ += len(p_)
pos, uv, W, F, sv = map(np.concatenate, (pos, uv, W, Fs, sv))
col = np.round(E('EDGEDK', 0.82) + (1 - E('EDGEDK', 0.82)) * np.clip(sv / E('EDGEW', 0.035), 0, 1), 3)   # 가장자리 박음질: 테두리 가까이 살짝 어둡게
mat = {'double': True, 'rough': E('ROUGH', 0.55), 'col': col.tolist()}
if os.environ.get('ALPHA') == '1': mat['alpha'] = True
mesh = mesh_json(NAME, pos, uv, F, W, B.NB, NAME + os.environ.get('TEXSUF', '_01.jpg'), mat, nsmooth=0)
s_all = np.maximum(s_top, s_bot)
hid = np.nonzero((s_all[B.F] > E('HIDEIN', 0.02)).all(1))[0]
out = {'shape': NAME, 'meshes': [mesh], 'hide': runs(hid.tolist()), 'noBase': ['slippers']}
json.dump(out, open(DST, 'w'), separators=(',', ':'))
print('hidden body faces', len(hid), 'size', os.path.getsize(DST))
