import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *
WH = (240, 240, 236); GOLD = (224, 186, 92)
which = sys.argv[1:] or ['kimono', 'scot', 'aodai', 'dirndl', 'flamenco', 'sari', 'hula']
def flower(t, a0, y0, r, col, core=(240, 210, 90)):
    for k in range(5):
        an = 2 * np.pi * k / 5 + 0.3; t.put(t.disc(a0 + r * np.cos(an) / 1.1, y0 + r * np.sin(an), r * 0.72), col)
    t.put(t.disc(a0, y0, r * 0.4), core)
def sflower(t, a0, s0, r, col):   # 소매 위 꽃(소매 그림 자리: u 둘레, st 길이)
    d = np.hypot((t.u - a0) * 3.0, (t.st - s0) * 1.6); t.put(np.clip((r - d) / 0.02 + 0.5, 0, 1), col, 'slv')

if 'kimono' in which:   # 일본 기모노
    J, m = dress('kimono', NK=6, VD=1.3, VW=0.95, VTOP=6.3, SLEEVE=1, CAP=1.75, SRS=24, SLV=0.07, SLE=0.6, SLB=0.1, HEM=-7.3, FL=0.0, FOLD=0, KY=-9, OFF=0.08, ROUGH=0.5, XSH=float(os.environ.get('TXSH', 1.75)), SHB=float(os.environ.get('TSHB', 0.05)), CAP0=0.06)
    NV = (44, 52, 112); PK = (244, 170, 196); t = Tex(m, NV)
    for a0, y0, r in ((0.5, -5.6, 0.34), (-0.3, -6.4, 0.28), (1.1, -6.3, 0.3), (-0.9, -5.2, 0.3), (0.1, -4.4, 0.24), (-1.5, -6.2, 0.3), (1.7, -5.0, 0.26), (2.6, -5.8, 0.32), (-2.5, -6.4, 0.3), (0.75, 5.0, 0.2), (-2.9, -4.6, 0.26)):
        flower(t, a0, y0, r, PK)
    t.put(t.rng(t.y, 2.85, 4.15), (226, 196, 128)); t.put(0.5 * t.rng(t.y, 2.85, 4.15) * (np.sin(t.a * 24) * np.sin(t.y * 26) > 0.55), (200, 160, 90))
    t.put(t.rng(t.y, 3.42, 3.6), (176, 30, 48)); t.put(t.disc(0, 3.51, 0.14), (176, 30, 48))
    fr = np.abs(t.a) < 1.4
    t.put(t.rng(t.dtop, -9, 0.34, 0.01) * fr * (t.y > 4.15), (30, 36, 84)); t.put(t.rng(t.dtop, -9, 0.11, 0.01) * fr * (t.y > 4.15), (250, 250, 248))
    t.put(t.rng(t.a, 0.16, 0.19, 0.006) * (t.y < 2.85), (30, 36, 84))
    t.put(t.st > 0.95, (176, 30, 48), 'slv'); t.save('kimono_01.jpg')
    save('kimono', [J])

if 'scot' in which:   # 스코틀랜드
    Jb, mb = dress('scblouse', NK=4, SLEEVE=1, CAP=1.85, SRS=24, SLV=0.1, SLB=0.2, HEM=3.32, OFF=0.07)
    t = Tex(mb, (242, 242, 238)); BK = (28, 28, 34)
    vee = np.abs(t.a) < 0.5 * np.clip((t.y - 3.3) / 2.0, 0, 1)
    vest = t.rng(t.y, -9, 5.45) * (1 - vee) * (np.abs(t.a) < 3.2); t.put(vest, BK)
    edge = np.abs(np.abs(t.a) - 0.5 * np.clip((t.y - 3.3) / 2.0, 0, 1)); t.put(t.rng(edge, 0.03, 0.06, 0.006) * (t.y < 5.4) * (t.y > 3.4), (190, 192, 200))
    for y0 in (3.7, 4.1, 4.5): t.put(t.disc(0.5 * (y0 - 3.3) / 2.0 + 0.1, y0, 0.04, 0.008), (200, 202, 210))
    t.put(t.rng(t.dtop, -9, 0.3), (252, 252, 250)); t.put(t.st > 0.93, (252, 252, 250), 'slv'); t.save('scblouse_01.jpg')
    Jk, mk = dress('kilt', NK=0, TOPC=3.5, TOPS=3.5, TOPA=3.5, TOPSD=3.5, TOPBK=3.5, TOPB=3.5, HEM=-2.6, FL=0.2, FLF=1.3, FOLD=0.05, NF=24, OFF=0.07)
    def tartan(t):
        t.img[:] = (168, 28, 40)
        fy = (t.y / 1.1) % 1; fu = (t.u * 14) % 1
        for f in (fy, fu):
            t.put(0.55 * t.rng(f, 0.0, 0.3, 0.02), (20, 70, 48)); t.put(0.55 * t.rng(f, 0.5, 0.62, 0.02), (24, 34, 90))
        for f in (fy, fu):
            t.put(t.rng(f, 0.4, 0.42, 0.006), (236, 220, 120)); t.put(t.rng(f, 0.8, 0.815, 0.006), (240, 240, 236))
    t = Tex(mk, (168, 28, 40)); tartan(t); t.put(t.rng(t.dtop, -9, 0.28), (40, 34, 30)); t.put(t.rng(np.abs(t.a), -1, 0.1) * t.rng(t.dtop, -0.05, 0.33), (200, 202, 210)); t.save('kilt_01.jpg')
    flat('sock.jpg', (236, 232, 220)); sk = tights('socks', -7.5, -3.55, 0.04, 'sock.jpg', 0.9)
    tm = sphere([0, 0, 0], 1.0, 10, 0.75); p = tm[0] * [1.12, 0.3, 1.12]; ang = 0.22; R_ = np.array([[np.cos(ang), -np.sin(ang), 0], [np.sin(ang), np.cos(ang), 0], [0, 0, 1]])
    p = p @ R_.T + [0.12, 8.62, 0.2]; bd = tube([[0, 8.25, 0.25], [0, 8.5, 0.25]], [0.93, 0.95], 24, 0.75); pm = sphere([0.12, 8.95, 0.2], 0.2, 8, 0.25)
    pp, uu, ff = join([(p, tm[1], tm[2]), bd, pm]); flat('tam.jpg', (24, 60, 44), (168, 28, 40))
    save('scot', [Jb, Jk, sk, {'meshes': [acc_mesh('tam', pp, uu, ff, 'head', 'tam.jpg', 0.9)]}])

if 'aodai' in which:   # 베트남 아오자이
    J, m = dress('aodai', NK=5, SLEEVE=1, CAP=1.9, SRS=24, SLV=0.05, SHB=0.08, HEM=-6.6, FL=0.03, FOLD=0, KY=-9, OFF=0.13, FLF=2.6, HEMFOLLOW=0.75, SLITY=2.75, SLITAS='1.5708,-1.5708', SLITW=0.16, SLITKEEP=0, ROUGH=0.35)
    TQ = (34, 142, 164); t = Tex(m, TQ); LT = (244, 238, 230)
    for a0, y0, r in ((0.35, -4.9, 0.34), (-0.4, -5.6, 0.28), (0.0, -3.9, 0.24), (0.55, -3.2, 0.2), (-0.6, -4.3, 0.22), (2.7, -5.2, 0.32), (-2.8, -4.4, 0.26), (0.45, 4.9, 0.18)):
        flower(t, a0, y0, r, LT)
    t.put(t.rng(t.dtop, -9, 0.06), LT); t.put(t.rng(t.dhem, -9, 0.06), LT)
    tt = np.clip(-t.a / 1.0, 0, 1); yc = 6.2 - 1.4 * tt ** 1.3; t.put(t.rng(t.y - yc, -0.02, 0.02, 0.008) * (t.a < 0.02) * (t.a > -1.0), (20, 100, 120))
    t.save('aodai_01.jpg')
    flat('white.jpg', WH); pt = tights('aopants', -7.25, 3.0, 0.05, 'white.jpg', 0.6)   # 넓은 바지는 앞판을 뚫고 나와서 붙는 바지로
    cone = tube([[0, 7.95, 0.2], [0, 8.4, 0.14], [0, 9.15, 0.03], [0, 9.2, 0.02]], [2.0, 1.3, 0.1, 0.01], 32, 0.5, up0=np.array([0, 1, -0.12])); flat('straw.jpg', (226, 204, 150))
    save('aodai', [J, pt, {'meshes': [acc_mesh('nonla', *cone, 'head', 'straw.jpg', 0.9)]}])

if 'dirndl' in which:   # 독일 디른들
    J, m = dress('dirndl', NK=4, SLEEVE=1, CAP=0.5, SLV=0.14, SHB=0.2, SLB=0.14, SRS=10, HEM=-2.4, FL=0.3, FLF=1.25, FOLD=0.1, NF=12)
    t = Tex(m, (176, 36, 52)); H = m['HEM']; GN = (26, 64, 46); BLU = (150, 190, 224)
    t.put(0.25 * (np.sin(12 * 2 * np.pi * t.u + 0.5) > 0.6) * (t.y < 2.7), (120, 20, 36))
    t.put(t.rng(t.dhem, 0.25, 0.4), (30, 28, 34))
    t.put(t.rng(np.abs(t.a), -1, 0.9, 0.02) * t.rng(t.y, H + 0.45, 2.95), BLU); t.put(t.rng(np.abs(t.a), -1, 0.9, 0.02) * t.rng(t.y, H + 0.45, H + 0.6), (236, 240, 244))
    t.put(t.rng(t.y, 2.95, 5.75), GN)
    t.put(np.maximum(t.rng(t.y, 5.75, 9), t.rng(np.abs(t.a), -1, 0.62, 0.02) * t.rng(t.y, 5.05, 9)), WH)
    t.put(t.rng(t.y, 4.98, 5.05, 0.008) * (np.abs(t.a) < 0.64), GOLD); t.put(t.rng(np.abs(t.a), 0.62, 0.66, 0.008) * t.rng(t.y, 5.0, 5.75), GOLD)
    fy = ((t.y - 3.15) / 0.42) % 1; x1 = np.abs(t.a / 0.2 - (2 * fy - 1)); x2 = np.abs(t.a / 0.2 + (2 * fy - 1))
    lace = (np.minimum(x1, x2) < 0.16) * (np.abs(t.a) < 0.2) * t.rng(t.y, 3.15, 4.85); t.put(lace, WH)
    for y0 in np.arange(3.15, 4.9, 0.42):
        for sg in (-1, 1): t.put(t.disc(sg * 0.2, y0, 0.035, 0.008), GOLD)
    t.put(t.rng(t.y, 2.9, 3.1), BLU); t.put(t.st > 0.78, WH, 'slv'); t.put(t.st <= 0.78, WH, 'slv'); t.save('dirndl_01.jpg')
    save('dirndl', [J])

if 'flamenco' in which:   # 스페인 플라멩코
    J, m = dress('flamenco', NK=6, VD=1.35, VW=0.95, VTOP=6.1, SLEEVE=1, CAP=0.5, SRS=10, SLV=0.06, SLE=0.38, HEM=-7.6, AFROM=-2.2, YW=2.8, FL=0.42, FLF=1.1, FOLD=0.2, NF=16, KY=-9, OFF=0.06, ROUGH=0.45)
    RD = (198, 18, 40); BK = (24, 22, 26); t = Tex(m, RD)
    for d0 in (0.0, 1.75, 3.5): t.put(t.rng(t.dhem, d0, d0 + 0.14), BK); t.put(0.35 * t.rng(t.dhem, d0 + 0.14, d0 + 0.6), (140, 10, 28))
    t.put(t.rng(t.dtop, -9, 0.1), BK); t.put(t.rng(t.y, 2.8, 2.92), BK)
    t.put(t.st > 0.82, BK, 'slv'); t.save('flamenco_01.jpg')
    fl = sphere([0.78, 8.05, 0.78], 0.3, 8, 0.75, spike=0.18, seed=6); lf = sphere([0.9, 7.8, 0.7], 0.14, 6, 0.25)
    p, u, f = join([fl, lf]); u[:len(fl[0]), 0] = 0.5; flat('rose.jpg', (30, 110, 60), RD)
    save('flamenco', [J, {'meshes': [acc_mesh('rose', p, u, f, 'head', 'rose.jpg', 0.8, nsmooth=0)]}])

if 'sari' in which:   # 인도 사리
    MG = (206, 36, 120)
    Jt, mt = dress('pallu', NK=7, SLEEVE=0, HEM=3.42, OFF=0.07, ROUGH=0.45)
    t = Tex(mt, MG); t.put(t.rng(t.dtop, -9, 0.2), GOLD); t.put(t.rng(t.dhem, -9, 0.14), GOLD)
    t.put(0.6 * t.rng(t.dtop, 0.06, 0.14) * (np.sin(t.a * 40) > 0), (170, 120, 40)); t.save('pallu_01.jpg')
    Js, ms = dress('sarisk', NK=0, TOPC=2.85, TOPS=2.85, TOPA=2.85, TOPSD=2.85, TOPBK=2.85, TOPB=2.85, YW=2.4, HEM=-7.6, FL=0.06, FLF=1.6, FOLD=0.05, NF=10, KY=-9, OFF=0.06, ROUGH=0.45)
    t = Tex(ms, MG); t.put(0.3 * (np.sin(t.a * 26) > 0.5) * (np.abs(t.a + 0.1) < 0.55) * (t.dtop > 0.2), (150, 20, 84))
    t.put(t.rng(t.dhem, -9, 0.8), GOLD); t.put(0.7 * t.rng(t.dhem, 0.2, 0.6) * (np.sin(t.a * 30) * np.sin(t.y * 14) > 0.3), (170, 110, 40)); t.put(t.rng(t.dhem, 0.86, 0.94), GOLD)
    t.put(t.rng(t.dtop, -9, 0.12), GOLD); t.save('sarisk_01.jpg')
    save('sari', [Jt, Js])

if 'hula' in which:   # 하와이 훌라
    Jt, mt = dress('hulatop', NK=2, HEM=3.75)
    t = Tex(mt, (214, 40, 52)); flower(t, 0.75, 4.5, 0.2, WH); flower(t, -0.7, 4.35, 0.17, WH); t.save('hulatop_01.jpg')
    Js, ms = dress('hulask', NK=0, TOPC=2.95, TOPS=2.95, TOPA=2.95, TOPSD=2.95, TOPBK=2.95, TOPB=2.95, HEM=-3.3, FL=0.14, FLF=1.4, FOLD=0.06, NF=30, OFF=0.07, ROUGH=0.9)
    t = Tex(ms, (196, 180, 96)); sn = noise(t.S, 0.6, 11)[0][None, :] * np.ones((t.S, 1)); s2 = noise(t.S, 2.5, 12)[0][None, :] * np.ones((t.S, 1))
    t.img *= (1 + 0.16 * sn + 0.14 * s2)[..., None]; t.put(0.45 * (s2 > 0.6), (120, 150, 60))
    t.put(t.rng(t.dtop, -9, 0.3), (60, 130, 60)); t.put(t.rng(t.dtop, 0.05, 0.25) * (np.sin(t.a * 30) > 0.2), (40, 100, 48)); t.save('hulask_01.jpg', grain=0.0, soft=0.0)
    th_ = np.linspace(0, 2 * np.pi, 41); c = np.cos(th_)
    lei = np.stack([0.82 * np.sin(th_), 5.98 - 2.0 * np.clip(c, 0, 1) ** 1.3 + 0.14 * np.clip(-c, 0, 1), 0.25 + 1.75 * np.clip(c, 0, 1) ** 0.6 - 0.75 * np.clip(-c, 0, 1)], 1)
    lp, lu, lf = tube(lei, np.full(41, 0.17), 10, 0.5); lu[:, 0] = np.repeat(np.arange(41) / 40, 11) * 6 % 1
    an = np.linspace(0, 2 * np.pi, 33); cr = np.stack([0.93 * np.sin(an), 8.12 + 0.12 * np.cos(an), 0.3 + 0.97 * np.cos(an)], 1)
    cp, cu, cf = tube(cr, np.full(33, 0.13), 8, 0.5); cu[:, 0] = np.repeat(np.arange(33) / 32, 9) * 5 % 1
    im = np.zeros((16, 64, 3)); cols = [(244, 120, 160), (250, 240, 236), (250, 200, 70), (236, 90, 60)]
    for k in range(64): im[:, k] = cols[(k // 8) % 4]
    Image.fromarray(im.astype(np.uint8)).save(OW + 'lei.jpg', quality=92)
    save('hula', [Jt, Js, {'meshes': [acc_mesh('lei', lp, lu, lf, None, 'lei.jpg', 0.9, W=B.closest(lp)), acc_mesh('crown', cp, cu, cf, 'head', 'lei.jpg', 0.9)]}])
