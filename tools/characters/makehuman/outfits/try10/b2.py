import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *
WH = (240, 240, 236)
which = sys.argv[1:] or list('FGHIJ')

if 'F' in which:   # 라이더
    Jj, mj = dress('rjacket', NK=6, VD=3.2, VW=0.8, VP=0.55, VTOP=6.15, SLEEVE=1, CAP=1.9, SRS=24, SLV=0.1, HEM=2.9, OFF=0.14, ROUGH=0.3, CAP0=float(os.environ.get('TCAP0', 0.06)), XSH=float(os.environ.get('TXSH', 1.75)), SHB=float(os.environ.get('TSHB', 0.05)))
    t = Tex(mj, (36, 34, 40)); fr = np.abs(t.a) < 1.2
    t.put(t.rng(t.dtop, -9, 0.42, 0.01) * fr * (t.y > 4.0), (58, 56, 64)); t.put(t.rng(t.dtop, 0.42, 0.46, 0.008) * fr, (150, 152, 160))
    t.put(t.rng(t.dhem, -9, 0.22), (26, 25, 30)); t.put(t.rng(t.dhem, 0.2, 0.24, 0.008), (110, 110, 118))
    t.put(t.rng(np.abs(t.a), 0.62, 0.9, 0.01) * t.rng(t.y, 3.55, 3.6, 0.01), (170, 172, 180))
    t.put(t.rng(t.st, 0.86, 0.9, 0.02), (120, 120, 128), 'slv'); t.save('rjacket_01.jpg', grain=0.035)
    Jt, mt = dress('rtop', NK=2, HEM=3.32); Tex(mt, (236, 236, 230)).save('rtop_01.jpg')
    Js, ms = dress('rskirt', NK=0, TOPC=3.5, TOPS=3.5, TOPA=3.5, TOPSD=3.5, TOPBK=3.5, TOPB=3.5, HEM=-0.6, FL=0.1, FOLD=0, OFF=0.09, HEMFOLLOW=0.6, ROUGH=0.35)
    t = Tex(ms, (28, 27, 32)); t.put(t.rng(t.dtop, 0.2, 0.24, 0.008), (90, 90, 98)); t.put(t.rng(t.a, 0.55, 0.57, 0.006) * (t.dtop > 0.24), (150, 152, 160)); t.save('rskirt_01.jpg', grain=0.035)
    save('rider', [Jt, Js, Jj])

if 'G' in which:   # 간호사복
    J, m = dress('nurse', NK=4, SLEEVE=1, CAP=0.4, HEM=-1.3, FL=0.09, FLF=1.9, FOLD=0.02, OFF=0.08, HEMFOLLOW=0.6)
    PK = (232, 132, 168); t = Tex(m, (240, 242, 238))
    t.put(t.rng(t.dtop, -9, 0.34), (252, 252, 250)); t.put(t.rng(t.dtop, 0.3, 0.35, 0.008), PK)
    t.put(t.rng(t.a, 0.2, 0.225, 0.006) * (t.dtop > 0.34), PK)
    for y0 in np.arange(5.3, -1.0, -0.75): t.put(t.disc(0.1, y0, 0.045, 0.008), PK)
    t.put(t.rng(t.y, 2.86, 2.9, 0.008), PK); t.put(t.rng(t.dhem, 0.1, 0.15, 0.008), PK)
    pk = t.rng(t.a, 0.42, 0.85, 0.008) * t.rng(t.y, 1.2, 1.95, 0.008); pin = t.rng(t.a, 0.445, 0.825, 0.008) * t.rng(t.y, 1.2 - 1, 1.925, 0.008); t.put(pk * (1 - pin) + pk * t.rng(t.y, 1.2, 1.23, 0.008), PK)
    t.put(t.rng(t.st, 0.74, 0.86, 0.03), PK, 'slv'); t.save('nurse_01.jpg')
    cz = 0.45; body = tube([[0, 8.25, cz], [0, 8.55, cz], [0, 8.9, cz + 0.02], [0, 8.93, cz + 0.02], [0, 8.94, cz + 0.02]], [0.6, 0.66, 0.74, 0.4, 0.01], 24, 0.75)
    st_ = tube([[0, 8.5, cz], [0, 8.62, cz]], [0.665, 0.69], 24, 0.25)
    p, u, f = join([body, st_]); flat('ncap.jpg', WH, PK)
    save('nurse', [J, {'meshes': [acc_mesh('ncap', p, u, f, 'head', 'ncap.jpg', 0.85)]}])

if 'H' in which:   # 치어리더
    BL = (38, 92, 214); YL = (250, 208, 60)
    Jt, mt = dress('chtop', NK=4, SLEEVE=1, CAP=0.16, SRS=5, HEM=3.42)
    t = Tex(mt, BL); d = (4.75 + 0.95 * np.abs(t.a)) - t.y
    t.put(t.rng(d, -0.16, 0.16), WH); t.put(t.rng(d, -0.05, 0.05), YL)
    t.put(t.rng(t.dhem, -9, 0.14), WH); t.put(t.rng(t.dhem, 0.14, 0.2, 0.008), YL); t.put(t.rng(t.dtop, -9, 0.08), WH); t.save('chtop_01.jpg')
    Js, ms = dress('chsk', NK=0, TOPC=3.15, TOPS=3.15, TOPA=3.15, TOPSD=3.15, TOPBK=3.15, TOPB=3.15, HEM=-0.3, FL=0.36, FLF=1.3, FOLD=0.05, NF=22)
    t = Tex(ms, BL); t.put(0.3 * (np.sin(22 * 2 * np.pi * t.u * 2) > 0.9) * (t.dtop > 0.3), (20, 50, 140))
    t.put(t.rng(t.dtop, -9, 0.26), WH); t.put(t.rng(t.dhem, 0.1, 0.32), WH); t.put(t.rng(t.dhem, 0.36, 0.44), YL); t.save('chsk_01.jpg')
    ms_ = []
    for sd in 'lr':
        h = B.bone('hand_' + sd); c = np.array(h['head']) + 3.0 * (np.array(h['tail']) - np.array(h['head']))
        p, u, f = sphere(c, 0.72, 12, 0.5, spike=0.22, seed=3 if sd == 'l' else 4)
        ms_.append(acc_mesh('pom' + sd, p, u, f, 'hand_' + sd, 'pom.jpg', 0.9, nsmooth=0))
    im = np.zeros((64, 64, 3)); im[:] = YL; im[:, ::3] = WH; im[:, 1::7] = (255, 232, 120); Image.fromarray(im.astype(np.uint8)).save(OW + 'pom.jpg')
    save('cheer', [Jt, Js, {'meshes': ms_}])

if 'I' in which:   # 요가복
    Jt, mt = dress('ytop', NK=2, HEM=3.62, ROUGH=0.6)
    t = Tex(mt, (172, 104, 146)); t.put(t.rng(t.dhem, -9, 0.16), (150, 86, 126)); t.save('ytop_01.jpg')
    flat('legg.jpg', (58, 52, 80))
    L = tights('legg', -6.85, 3.2, 0.035, 'legg.jpg', 0.55)
    save('yoga', [Jt, L])

if 'J' in which:   # 데님
    Jt, mt = dress('dshirt', NK=6, VD=1.75, VW=0.8, VTOP=6.2, SLEEVE=1, CAP=0.95, SRS=12, SLV=0.1, HEM=3.42, OFF=0.09, ROUGH=0.7)
    GR = (176, 184, 200); t = Tex(mt, (240, 242, 240))
    t.put(t.rng(t.dtop, -9, 0.36), (252, 252, 252)); t.put(t.rng(t.dtop, 0.34, 0.375, 0.008), GR)
    t.put(t.rng(np.abs(t.a), 0.0, 0.02, 0.006) * (t.dtop > 0.3), GR)
    for y0 in (4.2, 3.8): t.put(t.disc(0.05, y0, 0.035, 0.008), GR)
    t.put(t.rng(t.st, 0.8, 0.84, 0.02), GR, 'slv'); t.save('dshirt_01.jpg')
    zf = float(B.section(3.42)[:, 1].max()) + 0.16; parts = []
    for sx_ in (1, -1):
        p, u, f = sphere([0, 0, 0], 1.0, 8, 0.5); p = p * [0.34, 0.15, 0.12]; ang = sx_ * 0.5
        R_ = np.array([[np.cos(ang), -np.sin(ang), 0], [np.sin(ang), np.cos(ang), 0], [0, 0, 1]]); p = p @ R_.T + [sx_ * 0.27, 3.28, zf]
        parts.append((p, u, f))
    parts.append(sphere([0, 3.4, zf + 0.03], 0.12, 8, 0.5))
    p, u, f = join(parts); flat('white2.jpg', (240, 242, 240))
    kn = acc_mesh('knot', p, u, f, None, 'white2.jpg', 0.7, double=False, W=B.closest(p))
    TJ = json.load(open(OW + 'tee.json')); sh = [x for x in TJ['meshes'] if x['name'] == 'shorts'][0]; sh = dict(sh); sh['tex'] = 'denim.jpg'
    g = np.array(Image.open(OW + 'shorts.jpg').convert('L'), float) / 255; g = g / max(g.mean(), 1e-3)
    n = 1 + 0.05 * np.random.default_rng(3).normal(size=g.shape)
    Image.fromarray(np.clip(g[..., None] * np.array([70, 112, 168.0]) * n[..., None], 0, 255).astype(np.uint8)).save(OW + 'denim.jpg', quality=90)
    cen = B.P[B.F].mean(1); ytop_s = float(np.array(sh['pos'])[:, 1].max()); print('shorts top', ytop_s)
    hs = [i for i in unruns(TJ['hide']) if cen[i, 1] < ytop_s - 0.2 and not B.isarm[B.F[i]].any()]
    save('denim', [Jt, {'meshes': [kn, sh], 'hide': runs(hs)}])
