import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *
WH = (240, 240, 236); GOLD = (224, 186, 92)
which = sys.argv[1:] or list('ABCDE')

if 'A' in which:   # 산타 드레스
    J, m = dress('santa', NK=0, HEM=-0.5, FL=0.2, FOLD=0.07)
    t = Tex(m, (192, 24, 36)); fz = 0.05 * t.n2
    t.put(t.rng(t.y, 2.7, 3.0), (26, 24, 28))
    t.put(t.rng(np.abs(t.a), -1, 0.2) * t.rng(t.y, 2.62, 3.08), GOLD); t.put(t.rng(np.abs(t.a), -1, 0.12) * t.rng(t.y, 2.72, 2.98), (26, 24, 28))
    fur = np.maximum(t.rng(t.dtop + fz, -9, 0.34, 0.03), t.rng(t.dhem + fz, -9, 0.4, 0.03)); t.put(fur, (246, 246, 242))
    t.img *= (1 + 0.05 * noise(t.S, 2.5, 7)[..., None] * fur[..., None]); t.save('santa_01.jpg')
    # 모자
    path = spline([[0, 7.95, 0.25], [0.05, 8.7, 0.2], [0.45, 9.2, 0.15], [1.05, 9.05, 0.15], [1.4, 8.5, 0.2]], 16)
    rad = np.interp(np.linspace(0, 1, 16), [0, 0.3, 0.6, 0.85, 1], [1.0, 0.82, 0.5, 0.26, 0.1])
    cone = tube(path, rad, 24, 0.75, up0=np.array([0, 1, -0.18]))
    an = np.linspace(0, 2 * np.pi, 33); nrm = np.array([0, 1, -0.18]); nrm /= np.linalg.norm(nrm); e1 = np.array([1.0, 0, 0]); e2 = np.cross(nrm, e1)
    ring = np.array([0, 7.97, 0.25]) + np.outer(np.cos(an), e1) * 1.0 + np.outer(np.sin(an), e2) * 1.0
    band = tube(ring, np.full(33, 0.2), 12, 0.25)
    pom = sphere(path[-1] + [0.08, -0.12, 0], 0.26, 8, 0.25)
    p, u, f = join([cone, band, pom]); flat('santa_hat.jpg', (192, 24, 36), (246, 246, 242))
    save('santa', [J, {'meshes': [acc_mesh('shat', p, u, f, 'head', 'santa_hat.jpg', 0.9)]}])

if 'B' in which:   # 차이나드레스
    J, m = dress('china', NK=5, SLEEVE=1, HEM=-5.3, FL=0.0, FOLD=0, KY=-9, SLITY=-0.9, SLITA=0.75, SLITW=0.2, CAP=0.3, ROUGH=0.35)
    t = Tex(m, (164, 22, 38))
    for a0, y0 in ((0.45, 3.9), (-0.55, 1.2), (0.3, -0.6), (-0.35, -2.4), (0.5, -3.9), (2.6, 4.2), (-2.5, 1.5), (2.8, -1.5), (-2.7, -3.6), (1.6, 2.4), (-1.6, 0.0)):
        for k in range(5):
            an = 2 * np.pi * k / 5; t.put(t.disc(a0 + 0.1 * np.cos(an), y0 + 0.11 * np.sin(an), 0.075), (214, 170, 84))
        t.put(t.disc(a0, y0, 0.05), (150, 20, 34))
    t.put(t.rng(t.dtop, -9, 0.07), GOLD); t.put(t.rng(t.dhem, -9, 0.1), GOLD)
    tt = np.clip(-t.a / 1.0, 0, 1); yc = 6.22 - 1.45 * tt ** 1.4
    t.put(t.rng(t.y - yc, -0.028, 0.028, 0.01) * (t.a < 0.02) * (t.a > -1.0), GOLD)
    t.put(t.rng(np.abs(t.a), -1, 0.012, 0.006) * (t.y > 6.2), GOLD)
    for q in (0.1, 0.5, 0.9):
        t.put(t.disc(-q, 6.22 - 1.45 * q ** 1.4, 0.075), GOLD); t.put(t.disc(-q, 6.22 - 1.45 * q ** 1.4, 0.03), (120, 16, 28))
    t.put(t.st > 0.8, GOLD, 'slv'); t.save('china_01.jpg')
    save('china', [J])

if 'C' in which:   # 메이드복
    J, m = dress('maid', NK=4, SLEEVE=1, CAP=0.45, SLV=0.14, SHB=0.2, SLB=0.12, SRS=10, HEM=-1.5, FL=0.3, FLF=1.25, FOLD=0.1, NF=12)
    t = Tex(m, (30, 28, 34)); H = m['HEM']
    t.put(t.rng(t.dhem, -9, 0.16), WH)
    ap = t.rng(np.abs(t.a), -1, 0.95, 0.02) * t.rng(t.y, H + 0.5, 2.8); t.put(ap, WH)
    t.put(t.rng(np.abs(t.a), -1, 0.95, 0.02) * t.rng(t.y, H + 0.5, H + 0.62), (205, 205, 205))
    t.put(t.rng(t.y, 2.75, 3.02), WH)
    t.put(t.rng(np.abs(t.a), -1, 0.4, 0.02) * t.rng(t.y, 3.0, 5.25), WH)
    t.put(t.rng(np.abs(t.a), 0.27, 0.4, 0.02) * t.rng(t.y, 5.2, 9) * t.rng(t.dtop, 0.1, 9), WH)
    t.put(t.rng(np.abs(t.a), 1.7, 9, 0.02) * t.rng(t.y, 3.0, 9) * (np.abs(t.a) < 2.6) * 0, WH)
    t.put(t.rng(t.dtop, -9, 0.26) * (np.abs(t.a) < 1.9), WH)
    t.put(t.disc(0, 6.2 - 0.3 - 0.3, 0.1), (190, 30, 44))
    t.put(t.st > 0.78, WH, 'slv'); t.save('maid_01.jpg')
    a = np.linspace(-1.25, 1.25, 41); pos = []; uv = []; F = []
    for i, an in enumerate(a):
        for k, rr in enumerate((0.98, 1.3)):
            pos.append([np.sin(an) * 0.92 * rr, 7.55 + np.cos(an) * 1.06 * rr, 0.5 + (0.07 * np.sin(i * np.pi / 2) if k else 0)]); uv.append([i / 40, 0.25])
    for i in range(40): F += [[2 * i, 2 * i + 2, 2 * i + 1], [2 * i + 1, 2 * i + 2, 2 * i + 3]]
    flat('white.jpg', WH)
    save('maid', [J, {'meshes': [acc_mesh('mband', pos, uv, F, 'head', 'white.jpg', 0.9, nsmooth=0)]}])

if 'D' in which:   # 테니스복
    J, m = dress('tennis', NK=4, SLEEVE=1, CAP=0.36, HEM=-0.45, FL=0.34, FLF=1.3, FOLD=0.05, NF=22)
    t = Tex(m, (236, 238, 232)); H = m['HEM']; NAVY = (34, 52, 104)
    pl = (np.sin(22 * 2 * np.pi * t.u * 2) > 0.9) * (t.y < 2.75); t.put(pl * 0.35, (150, 160, 180))
    t.put(t.rng(t.y, 2.75, 2.95), (222, 226, 220)); t.put(t.rng(t.dhem, 0.14, 0.24), NAVY)
    t.put(t.rng(t.dtop, -9, 0.34), (250, 250, 248)); t.put(t.rng(t.dtop, 0.3, 0.345, 0.008), NAVY)
    t.put(t.rng(np.abs(t.a), -1, 0.09, 0.008) * t.rng(t.y, 5.1, 9) * t.rng(t.dtop, 0.3, 9), (250, 250, 248))
    t.put(t.rng(np.abs(t.a), 0.08, 0.1, 0.006) * t.rng(t.y, 5.1, 9) * t.rng(t.dtop, 0.3, 9), (190, 196, 210))
    for y0 in (5.3, 5.6): t.put(t.disc(0, y0, 0.035, 0.008), NAVY)
    t.put(t.rng(t.st, 0.72, 0.84, 0.03), NAVY, 'slv'); t.save('tennis_01.jpg')
    cap = [dict(x) for x in json.load(open(OW + 'bbdress.json'))['meshes'] if x['name'] == 'bbcap'][0]; cap['tex'] = 'white.jpg'; flat('white.jpg', WH)
    save('tennis', [J, {'meshes': [cap]}])

if 'E' in which:   # 한복
    Jc, mc = dress('chima', NK=0, TOPC=4.8, TOPS=4.8, TOPA=4.8, TOPSD=4.8, TOPBK=4.8, TOPB=4.8, HEM=-7.7, YW=4.2, AFROM=3.9, FL=0.15, FLF=1.35, FOLD=0.13, NF=14, KY=-9, OFF=0.06, ROUGH=0.45)
    PL = (112, 28, 58)
    t = Tex(mc, (178, 40, 76)); H = mc['HEM']
    t.put(0.25 * (np.sin(14 * 2 * np.pi * t.u + 1.0) > 0.6) * (t.y < 3.6), (120, 20, 50))
    t.put(t.rng(t.dhem, 0.5, 1.0), (214, 176, 96)); t.put(t.rng(t.dhem, 0.62, 0.88) * (np.sin(60 * 2 * np.pi * t.u) > 0), (178, 40, 76))
    t.put(t.rng(t.a, 0.06, 0.2, 0.01) * t.rng(t.y, 0.9, 4.2), PL); t.put(t.rng(t.a, -0.1, 0.02, 0.01) * t.rng(t.y, 1.9, 4.2), PL)
    t.save('chima_01.jpg')
    Jj, mj = dress('jeogori', NK=6, VD=1.25, VW=0.95, VTOP=6.25, SLEEVE=1, CAP=1.85, SRS=24, SLV=0.1, SLB=0.34, SLBP=1.4, HEM=3.7, OFF=0.12, ROUGH=0.55)
    t = Tex(mj, (238, 228, 204))
    t.put(t.rng(t.dtop, -9, 0.3, 0.01) * (np.abs(t.a) < 1.3), PL); t.put(t.rng(t.dtop, -9, 0.1, 0.01) * (np.abs(t.a) < 1.3), (250, 250, 246))
    t.put(t.rng(t.a, 0.0, 0.26, 0.01) * t.rng(t.y, 4.55, 4.85), PL)
    t.put(t.rng(t.a, 0.06, 0.2, 0.01) * t.rng(t.y, 3.6, 4.6), PL); t.put(t.rng(t.a, -0.1, 0.02, 0.01) * t.rng(t.y, 3.6, 4.6), PL)
    t.put(t.st > 0.82, PL, 'slv'); t.save('jeogori_01.jpg')
    save('hanbok', [Jc, Jj])
