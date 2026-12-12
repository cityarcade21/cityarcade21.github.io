import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *
WH = (240, 240, 236); GOLD = (224, 186, 92); SH = dict(XSH=1.75, SHB=0.05, CAP0=0.06)
which = sys.argv[1:] or ['russia', 'dutch', 'mexico', 'greece', 'egypt', 'usa', 'thai', 'mongol']
def flower(t, a0, y0, r, col, core=(240, 210, 90)):
    for k in range(5):
        an = 2 * np.pi * k / 5 + 0.3; t.put(t.disc(a0 + r * np.cos(an) / 1.1, y0 + r * np.sin(an), r * 0.72), col)
    t.put(t.disc(a0, y0, r * 0.4), core)
def headring(y=8.12, r=0.95, rad=0.1, tilt=0.12, vv=0.5):
    an = np.linspace(0, 2 * np.pi, 33); return tube(np.stack([r * np.sin(an), y + tilt * np.cos(an), 0.3 + (r + 0.03) * np.cos(an)], 1), np.full(33, rad), 8, vv)
def arcband(r0, r1, a1, z, vv, wave=0.0, n=40):
    a = np.linspace(-a1, a1, n + 1); pos = []; uv = []; F = []
    for i, an in enumerate(a):
        for k, rr in enumerate((r0, r1)):
            pos.append([np.sin(an) * 0.92 * rr, 7.55 + np.cos(an) * 1.06 * rr, z + (wave * np.sin(i * np.pi / 2) if k else 0)]); uv.append([i / n, vv])
    for i in range(n): F += [[2 * i, 2 * i + 2, 2 * i + 1], [2 * i + 1, 2 * i + 2, 2 * i + 3]]
    return np.array(pos), np.array(uv), np.array(F)
flat('red.jpg', (198, 18, 40)); flat('gold.jpg', GOLD); flat('white.jpg', WH); flat('boot.jpg', (104, 62, 34)); flat('clog.jpg', (232, 190, 70))

if 'russia' in which:   # 러시아 사라판
    RD = (190, 26, 40)
    Jb, mb = dress('rublouse', NK=4, SLEEVE=1, CAP=1.85, SRS=24, SLV=0.1, SLB=0.22, HEM=3.32, OFF=0.05, **SH)
    t = Tex(mb, (244, 244, 240)); t.put(t.rng(t.dtop, -9, 0.24), RD); t.put(t.rng(t.dtop, 0.08, 0.16) * (np.sin(t.a * 30) > 0), WH)
    t.put(t.st > 0.9, RD, 'slv'); t.put(t.rng(t.st, 0.06, 0.2, 0.03), RD, 'slv'); t.save('rublouse_01.jpg')
    Js, ms = dress('sarafan', NK=2, HEM=-6.9, AFROM=4.0, YW=4.2, FL=0.1, FLF=1.3, FOLD=0.08, NF=12, KY=-9, OFF=0.1, ROUGH=0.6)
    t = Tex(ms, RD); t.put(t.rng(np.abs(t.a), -1, 0.13, 0.008), GOLD); t.put(t.rng(np.abs(t.a), -1, 0.08, 0.008), RD)
    for y0 in np.arange(4.6, -6.0, -0.8): t.put(t.disc(0, y0, 0.05, 0.008), GOLD)
    t.put(t.rng(t.dhem, 0.2, 0.7), GOLD); t.put(t.rng(t.dhem, 0.32, 0.58) * (np.sin(t.a * 28) > 0), RD); t.put(t.rng(t.dtop, -9, 0.1), GOLD)
    t.put(t.slv * 1.0, RD, False); t.save('sarafan_01.jpg')
    p, u, f = join([arcband(0.98, 1.5, 1.15, 0.35, 0.25), arcband(1.5, 1.62, 1.15, 0.35, 0.75)]); flat('kok.jpg', GOLD, RD)
    save('russia', [Jb, Js, {'meshes': [acc_mesh('kokoshnik', p, u, f, 'head', 'kok.jpg', 0.6, nsmooth=0)]}])

if 'dutch' in which:   # 네덜란드
    J, m = dress('dutch', NK=4, SLEEVE=1, CAP=0.9, SRS=12, SLV=0.08, HEM=-3.3, FL=0.26, FLF=1.25, FOLD=0.1, NF=12, **SH)
    BK = (30, 30, 38); t = Tex(m, BK); H = m['HEM']
    sk = t.y < 2.95; t.put(sk * 1.0, (44, 64, 128)); t.put(sk * (np.sin(t.u * 2 * np.pi * 48) > 0.3) * 0.8, (84, 108, 170))
    ap = t.rng(np.abs(t.a), -1, 0.9, 0.02) * t.rng(t.y, H + 0.5, 2.95); t.put(ap, WH); t.put(ap * (np.sin(t.a * 26) > 0.4), (150, 180, 220))
    t.put(t.rng(t.y, 2.85, 3.05), (200, 40, 50))
    yoke = t.rng(np.abs(t.a), -1, 0.8, 0.02) * t.rng(t.dtop, -9, 1.05); t.put(yoke, WH)
    t.put(yoke * (((np.floor(t.a * 6) + np.floor(t.y * 6)) % 2) == 0), (200, 40, 50)); t.put(t.rng(t.dtop, -9, 0.1), WH)
    t.put(t.st > 0.88, WH, 'slv'); t.save('dutch_01.jpg')
    dome = tube([[0, 7.9, 0.2], [0, 8.2, 0.14], [0, 8.5, 0.08], [0, 8.72, 0.04], [0, 8.78, 0.03]], [1.02, 1.0, 0.82, 0.45, 0.02], 24, 0.5, up0=np.array([0, 1, -0.2]))
    parts = [dome]
    for sg in (-1, 1): parts.append(tube([[sg * 0.9, 7.85, 0.35], [sg * 1.25, 8.1, 0.4], [sg * 1.55, 8.5, 0.4]], [0.3, 0.2, 0.02], 10, 0.5))
    p, u, f = join(parts)
    save('dutch', [J, {'meshes': [acc_mesh('dcap', p, u, f, 'head', 'white.jpg', 0.9)]}])

if 'mexico' in which:   # 멕시코
    J, m = dress('mexico', NK=0, TOPC=5.0, TOPS=5.0, TOPA=4.9, TOPSD=4.8, TOPBK=4.7, TOPB=4.7, HEM=-7.3, AFROM=2.9, YW=3.0, FL=0.33, FLF=1.1, FOLD=0.22, NF=14, KY=-9)
    PK = (226, 36, 116); t = Tex(m, PK)
    for d0, c in ((0.3, (250, 208, 60)), (0.95, (40, 150, 90)), (1.6, (40, 110, 210)), (2.25, (244, 130, 40))):
        t.put(t.rng(t.dhem, d0, d0 + 0.4), c); t.put(t.rng(t.dhem, d0 + 0.4, d0 + 0.47, 0.008), WH)
    t.put(t.rng(t.dhem, -9, 0.12), WH)
    t.put(t.y > 2.95, WH); t.put(t.rng(t.y, 2.75, 3.05), (200, 30, 44))
    flower(t, 0.0, 3.9, 0.2, (214, 40, 60)); flower(t, 0.5, 3.6, 0.15, (240, 120, 160)); flower(t, -0.5, 3.6, 0.15, (250, 200, 70), (200, 40, 60))
    for a0 in (-0.28, 0.28): t.put(t.disc(a0, 3.65, 0.08), (40, 150, 90))
    t.put(t.rng(t.dtop, 0.42, 0.5, 0.008), (200, 30, 44)); t.put(t.rng(t.dtop, 0.3, 0.36, 0.008), (40, 150, 90)); t.save('mexico_01.jpg')
    parts = [sphere([0.55, 8.35, 0.75], 0.27, 8, 0.75, spike=0.18, seed=6), sphere([0.1, 8.55, 0.85], 0.25, 8, 0.75, spike=0.18, seed=7), sphere([-0.35, 8.42, 0.85], 0.24, 8, 0.75, spike=0.18, seed=8)]
    p, u, f = join(parts); u[:, 0] = 0.5
    save('mexico', [J, {'meshes': [acc_mesh('roses', p, u, f, 'head', 'red.jpg', 0.8, nsmooth=0)]}])

if 'greece' in which:   # 그리스
    J, m = dress('chiton', NK=7, SLEEVE=0, HEM=-7.4, FL=0.05, FLF=1.5, FOLD=0.07, NF=18, KY=-9, OFF=0.07, ROUGH=0.75)
    t = Tex(m, (240, 238, 228)); t.put(0.3 * (np.sin(t.a * 18 + 0.8 * np.sin(t.y * 1.3)) > 0.75), (190, 186, 172))
    t.put(t.rng(t.y, 2.85, 3.02), GOLD); t.put(t.rng(t.y, 3.72, 3.8), GOLD)
    mz = t.rng(t.dhem, 0.18, 0.5); t.put(mz, GOLD); sq = ((t.a * 9) % 1 < 0.5); t.put(mz * t.rng(t.dhem, 0.26, 0.42) * sq, (240, 238, 228))
    t.put(t.rng(t.dtop, -9, 0.1), GOLD); t.save('chiton_01.jpg')
    ring = headring(8.05, 0.95, 0.09, 0.2); leaves = [sphere([0.95 * np.sin(an), 8.05 + 0.2 * np.cos(an) + 0.1, 0.3 + 0.98 * np.cos(an)], 0.13, 5, 0.5) for an in np.linspace(-2.2, 2.2, 13)]
    p, u, f = join([ring] + leaves)
    save('greece', [J, {'meshes': [acc_mesh('laurel', p, u, f, 'head', 'gold.jpg', 0.35)]}])

if 'egypt' in which:   # 이집트
    J, m = dress('egypt', NK=4, SLEEVE=1, CAP=0.14, SRS=5, HEM=-6.6, FL=0.0, FOLD=0.0, KY=-9, OFF=0.05, ROUGH=0.7)
    TQ = (30, 150, 160); t = Tex(m, (240, 238, 228)); t.put(0.22 * (np.sin(t.u * 2 * np.pi * 70) > 0.2), (200, 196, 180))
    t.put(t.rng(t.y, 2.8, 3.08), GOLD); t.put(t.rng(t.y, 2.9, 2.98), TQ)
    sash = t.rng(np.abs(t.a), -1, 0.17, 0.008) * t.rng(t.y, -2.6, 2.85); t.put(sash, GOLD)
    t.put(sash * (((t.y * 2.2) % 1) < 0.33), TQ); t.put(sash * (((t.y * 2.2) % 1) > 0.66), (190, 40, 40)); t.put(t.rng(t.dhem, -9, 0.14), GOLD)
    for k, c in enumerate([GOLD, TQ, GOLD, (190, 40, 40), GOLD, (30, 60, 150), GOLD]): t.put(t.rng(t.dtop, 0.13 * k - (9 if k == 0 else 0), 0.13 * (k + 1), 0.008), c)
    t.put(t.slv * 1.0, GOLD, False); t.save('egypt_01.jpg')
    ring = headring(8.02, 0.95, 0.1, 0.16); cob = tube([[0, 8.1, 1.3], [0, 8.4, 1.38], [0, 8.6, 1.3]], [0.09, 0.13, 0.03], 8, 0.5)
    p, u, f = join([ring, cob])
    save('egypt', [J, {'meshes': [acc_mesh('ecrown', p, u, f, 'head', 'gold.jpg', 0.35)]}])

if 'usa' in which:   # 미국 카우걸
    RD = (188, 30, 40)
    Jt, mt = dress('cwshirt', NK=6, VD=1.75, VW=0.8, VTOP=6.2, SLEEVE=1, CAP=0.95, SRS=12, SLV=0.1, HEM=3.42, OFF=0.09, ROUGH=0.8, **SH)
    t = Tex(mt, (240, 236, 230)); sa = ((t.a * 5) % 1) < 0.5; sy = ((t.y * 5) % 1) < 0.5; t.put(0.5 * sa, RD); t.put(0.5 * sy, RD)
    su = ((t.u * 12) % 1) < 0.5; ss = ((t.st * 6) % 1) < 0.5; t.put(0.5 * su, RD, 'slv'); t.put(0.5 * ss, RD, 'slv')
    t.put(t.rng(t.dtop, -9, 0.3), (250, 248, 244)); t.save('cwshirt_01.jpg')
    zf = float(B.section(3.42)[:, 1].max()) + 0.16; parts = []
    for sx_ in (1, -1):
        p, u, f = sphere([0, 0, 0], 1.0, 8, 0.5); p = p * [0.34, 0.15, 0.12]; ang = sx_ * 0.5
        R_ = np.array([[np.cos(ang), -np.sin(ang), 0], [np.sin(ang), np.cos(ang), 0], [0, 0, 1]]); parts.append((p @ R_.T + [sx_ * 0.27, 3.28, zf], u, f))
    parts.append(sphere([0, 3.4, zf + 0.03], 0.12, 8, 0.5)); p, u, f = join(parts); flat('red.jpg', RD)
    kn = acc_mesh('knot', p, u, f, None, 'red.jpg', 0.8, double=False, W=B.closest(p))
    TJ = json.load(open(OW + 'tee.json')); sh = dict([x for x in TJ['meshes'] if x['name'] == 'shorts'][0]); sh['tex'] = 'denim.jpg'
    ytop_s = float(np.array(sh['pos'])[:, 1].max()); cen = B.P[B.F].mean(1); hs = [i for i in unruns(TJ['hide']) if cen[i, 1] < ytop_s - 0.2 and not B.isarm[B.F[i]].any()]
    hp, hu, hf = tube([[0, 8.16, 0.25], [0, 8.2, 0.25], [0, 8.24, 0.25], [0, 8.8, 0.25], [0, 9.05, 0.25], [0, 9.08, 0.25]], [1.95, 1.0, 0.88, 0.8, 0.6, 0.01], 28, 0.5)
    rr = np.hypot(hp[:, 0], hp[:, 2] - 0.25); hp[:, 1] += np.where(rr > 0.95, 0.38 * (hp[:, 0] / 1.95) ** 2 * (rr - 0.95), 0)
    bt = tights('boots', -7.45, -4.7, 0.08, 'boot.jpg', 0.5)
    save('usa', [Jt, bt, {'meshes': [kn, sh, acc_mesh('cwhat', hp, hu, hf, 'head', 'boot.jpg', 0.8)], 'hide': runs(hs)}])

if 'thai' in which:   # 태국
    GD = (214, 168, 64); EM = (16, 110, 92)
    Jt, mt = dress('sabai', NK=7, SLEEVE=0, HEM=3.42, OFF=0.07, ROUGH=0.35)
    t = Tex(mt, GD); t.put(0.5 * (np.sin((t.a * 1.1 + t.y) * 22) > 0.7), (170, 120, 30)); t.put(0.5 * (np.sin((t.a * 1.1 - t.y) * 22) > 0.7), (170, 120, 30))
    t.put(t.rng(t.dtop, -9, 0.14), (250, 226, 130)); t.save('sabai_01.jpg')
    Js, ms = dress('phasin', NK=0, TOPC=3.0, TOPS=3.0, TOPA=3.0, TOPSD=3.0, TOPBK=3.0, TOPB=3.0, YW=2.5, HEM=-7.4, FL=0.03, FLF=1.6, FOLD=0.03, NF=10, KY=-9, OFF=0.06, ROUGH=0.35)
    t = Tex(ms, EM); bd = t.rng(t.dhem, 0.1, 2.2); dm = (np.abs(((t.a * 5) % 1) - 0.5) + np.abs(((t.y * 2.2) % 1) - 0.5)) < 0.22; t.put(bd * dm, GD)
    t.put(t.rng(t.dhem, 2.2, 2.32), GD); t.put(t.rng(t.dhem, -9, 0.1), GD)
    t.put(t.rng(t.a, -0.32, -0.29, 0.006) * (t.dtop > 0.2), (10, 70, 60)); t.put(t.rng(t.a, 0.12, 0.15, 0.006) * (t.dtop > 0.2), (10, 70, 60))
    t.put(t.rng(t.dtop, -9, 0.22), GD); t.put(t.disc(0, 2.88, 0.16), (250, 226, 130)); t.save('phasin_01.jpg')
    ch = tube([[0, 8.2, 0.25], [0, 8.45, 0.25], [0, 8.5, 0.25], [0, 8.8, 0.24], [0, 8.85, 0.24], [0, 9.15, 0.23], [0, 9.2, 0.23], [0, 9.6, 0.22], [0, 10.0, 0.22]], [0.7, 0.66, 0.56, 0.5, 0.4, 0.34, 0.24, 0.12, 0.02], 16, 0.5)
    save('thai', [Jt, Js, {'meshes': [acc_mesh('chada', *ch, 'head', 'gold.jpg', 0.3)]}])

if 'mongol' in which:   # 몽골 델
    BL = (34, 66, 168); OR = (236, 140, 40)
    J, m = dress('deel', NK=5, SLEEVE=1, CAP=1.85, SRS=24, SLV=0.1, SLE=0.12, HEM=-5.6, FL=0.1, FLF=1.4, FOLD=0.04, NF=8, KY=-9, OFF=0.1, ROUGH=0.4, **SH)
    t = Tex(m, BL)
    for a0, y0 in ((0.5, 4.3), (-0.5, 1.6), (0.45, 0.2), (-0.4, -1.6), (0.5, -3.2), (2.6, 3.8), (-2.6, 1.0), (2.7, -1.8), (-2.5, -3.6), (1.6, 1.8), (-1.6, -0.4)):
        t.put(t.disc(a0, y0, 0.3), (70, 104, 200)); t.put(t.disc(a0, y0, 0.22), BL)
    t.put(t.rng(t.dtop, -9, 0.1), GOLD); t.put(t.rng(t.dhem, -9, 0.3), GOLD); t.put(t.rng(t.dhem, 0.08, 0.2), (30, 30, 36))
    tt = np.clip(-t.a / 1.0, 0, 1); yc = 6.22 - 1.45 * tt ** 1.4; t.put(t.rng(t.y - yc, -0.06, 0.06, 0.01) * (t.a < 0.02) * (t.a > -1.0), GOLD)
    t.put(t.rng(t.a, -1.04, -0.96, 0.01) * t.rng(t.y, 3.2, 4.8), GOLD)
    t.put(t.rng(t.y, 2.7, 3.2), OR); t.put(t.st > 0.82, GOLD, 'slv'); t.put(t.rng(t.st, 0.86, 0.9, 0.01), (30, 30, 36), 'slv'); t.save('deel_01.jpg')
    cone = tube([[0, 8.05, 0.25], [0, 8.4, 0.22], [0, 8.9, 0.2], [0, 9.25, 0.2], [0, 9.3, 0.2]], [1.0, 0.9, 0.5, 0.1, 0.01], 24, 0.25, up0=np.array([0, 1, -0.12]))
    brim = headring(8.05, 0.98, 0.2, 0.12, 0.75); kb = sphere([0, 9.33, 0.2], 0.12, 6, 0.75)
    p, u, f = join([cone, brim, kb]); flat('mhat.jpg', (60, 40, 30), OR)
    bt = tights('mboots', -7.45, -5.0, 0.08, 'boot.jpg', 0.5)
    save('mongol', [J, bt, {'meshes': [acc_mesh('mhat', p, u, f, 'head', 'mhat.jpg', 0.8)]}])
