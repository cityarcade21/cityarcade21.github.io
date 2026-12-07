"""자연 코스 공통 도구(NATURE_PLAN 4·5): 높이 자료 -> cities/<id>/terrain.js (window.CITY_TERRAIN)
  - 땅 그물(가까운 산, 2층): 길은 평평하게(높이 0). 땅 높이 = (실제 높이 - 가까운 길들의 실제 높이 평균), 길 가장자리 36m 안과 건물 둘레는 0으로 누른다
  - 하늘 지평선(먼 산, 1층) hz: 원점에서 방위마다 3~60km 산의 가장 높은 높이각(지구 곡률·빛 굽음 포함)
  - 땅 종류 c: 0 풀 1 바위 2 모래 3 바다. map.js nat(rock·beach·sea·stack)와 water로 칠하고, 나머지는 --base
엔진(index.html GND·HZ)이 그물과 하늘을 그린다. 형식은 비크 terrain.js가 표준(tools/vik/build_terrain.py를 일반화)

사용:
  python3 tools/nature/build_nature.py cities/<id> [--dem 폴더] [--step 25] [--pad 250] [--hz-km 60] [--base 0]
                                       [--keep=경도,위도 ...] [--no-mesh] [--pal '{"kinds":[...]}'] [--snow-deg 1.2]
  - 높이 자료: Copernicus GLO-30 (30m, 무료). 필요한 1도 칸을 --dem 폴더(기본 /tmp/dem)에 자동으로 받는다(바다라 없는 칸은 높이 0)
    출처 표시: © DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018, provided under COPERNICUS by the European Union and ESA
  - --keep=경도,위도(여러 번): 누르지 않을 건물(언덕 위 교회 등, 도시 코드가 땅 높이에 세운다)
  - --no-mesh: 하늘 지평선만 쓰고 땅 그물은 그리지 않는다(mesh:false. 높이 h는 도시 코드가 쓸 수 있다)
  - --hz-only: 하늘 지평선 hz만 쓴다(땅 그물·높이 없음, 파일이 작다. 엘 찰텐)
  - --ex 1.8: 하늘 지평선 높이 배율(30m 자료가 뾰족한 봉우리를 뭉개서 낮게 나오는 것을 보탬)
  - --snow-deg: 하늘 지평선에서 이 높이각(도)보다 높은 봉우리 끝을 눈으로 칠한다
"""
import json, math, sys, os, glob, base64, argparse, urllib.request
import numpy as np
from PIL import Image, ImageDraw
Image.MAX_IMAGE_PIXELS = None

ap = argparse.ArgumentParser()
ap.add_argument('city'); ap.add_argument('--dem', default='/tmp/dem')
ap.add_argument('--step', type=float, default=25.0); ap.add_argument('--pad', type=float, default=250)
ap.add_argument('--hz-km', type=float, default=60); ap.add_argument('--hz-step', type=float, default=.5)
ap.add_argument('--base', type=int, default=0); ap.add_argument('--keep', action='append', default=[])
ap.add_argument('--no-mesh', action='store_true'); ap.add_argument('--pal', default=None)
ap.add_argument('--snow-deg', type=float, default=None); ap.add_argument('--out', default=None)
ap.add_argument('--hz-only', action='store_true'); ap.add_argument('--ex', type=float, default=None)
A = ap.parse_args()
OUT = A.out or A.city
s = open(A.city + '/map.js').read(); M = json.loads(s[s.index('=') + 1:].rstrip().rstrip(';'))
if M.get('rot'): sys.exit('map.js rot가 0이 아닌 도시는 아직 안 됨')
lon0, lat0 = M['origin']; kx = 111320 * math.cos(math.radians(lat0)); ky = 110574
xy2ll = lambda x, z: (lon0 + x / kx, lat0 - z / ky)

# ---------- 높이 자료(1도 칸, 자동 받기) ----------
os.makedirs(A.dem, exist_ok=True)
TILES = {}
def tname(la, lo):
    return 'Copernicus_DSM_COG_10_%s%02d_00_%s%03d_00_DEM' % ('N' if la >= 0 else 'S', abs(la), 'E' if lo >= 0 else 'W', abs(lo))
def tile(la, lo):
    if (la, lo) in TILES: return TILES[(la, lo)]
    n = tname(la, lo); f = f'{A.dem}/{n}.tif'
    if not os.path.exists(f) and not os.path.exists(f + '.none'):
        try:
            print('받기', n, flush=True)
            urllib.request.urlretrieve(f'https://copernicus-dem-30m.s3.amazonaws.com/{n}/{n}.tif', f + '.part'); os.rename(f + '.part', f)
        except Exception as e:
            print('  없음(바다)', e); open(f + '.none', 'w').close()
    TILES[(la, lo)] = np.array(Image.open(f), dtype=np.float32) if os.path.exists(f) else None
    return TILES[(la, lo)]
def dem(lon, lat):
    lon = np.asarray(lon, np.float64); lat = np.asarray(lat, np.float64); out = np.zeros(lon.shape, np.float32)
    LA = np.floor(lat).astype(int); LO = np.floor(lon).astype(int)
    for la, lo in set(zip(LA.ravel().tolist(), LO.ravel().tolist())):
        a = tile(la, lo)
        if a is None: continue
        m = (LA == la) & (LO == lo); H, W = a.shape
        c = (lon[m] - lo) * W - .5; r = (la + 1 - lat[m]) * H - .5
        c0 = np.clip(np.floor(c).astype(int), 0, W - 2); r0 = np.clip(np.floor(r).astype(int), 0, H - 2); fc = np.clip(c - c0, 0, 1); fr = np.clip(r - r0, 0, 1)
        out[m] = a[r0, c0] * (1 - fc) * (1 - fr) + a[r0, c0 + 1] * fc * (1 - fr) + a[r0 + 1, c0] * (1 - fc) * fr + a[r0 + 1, c0 + 1] * fc * fr
    return np.maximum(out, 0)

# ---------- 그물 ----------
STEP = A.step; bx = [v / 10 for v in M['box']]
x0, z0, x1, z1 = bx[0] - A.pad, bx[1] - A.pad, bx[2] + A.pad, bx[3] + A.pad
nx = int((x1 - x0) / STEP) + 1; nz = int((z1 - z0) / STEP) + 1
X, Z = np.meshgrid(x0 + np.arange(nx) * STEP, z0 + np.arange(nz) * STEP)
LON, LAT = xy2ll(X, Z); H = dem(LON, LAT)

# 땅 종류
cls = Image.new('L', (nx, nz), A.base); d = ImageDraw.Draw(cls)
P = lambda f: [((f[i] / 10 - x0) / STEP, (f[i + 1] / 10 - z0) / STEP) for i in range(0, len(f) - 1, 2)]
N = M.get('nat') or {}
def polys(v):
    if not v: return []
    return [v] if isinstance(v[0], (int, float)) else v
for key, k in (('rock', 1), ('sea', 3), ('stack', 3)):
    for f in polys(N.get(key)):
        if len(f) >= 6: d.polygon(P(f), fill=k)
for w in M.get('water') or []:   # 물: 납작한 배열 또는 [바깥, 구멍...]
    if w and isinstance(w[0], list):
        if len(w[0]) >= 6: d.polygon(P(w[0]), fill=3)
        for h in w[1:]:
            if len(h) >= 6: d.polygon(P(h), fill=A.base)
    elif len(w) >= 6: d.polygon(P(w), fill=3)
for f in polys(N.get('beach')):   # 모래는 물(바다 구멍=땅) 다음에 칠한다(2026-12-05 피지: 바다 고리의 땅 구멍이 모래를 덮던 것)
    if len(f) >= 6: d.polygon(P(f), fill=2)
C = np.array(cls, dtype=np.uint8)
C[(C == 3) & (H > 2.5)] = 1   # 거친 해안선 그림이 땅을 바다로 칠한 곳은 바위로

# 길 위의 점(5m마다), 그 자리 실제 높이, 길 반폭
nd = M['nodes']; pts = []; hws = []
for e in M['edges']:
    a, b = e[0], e[1]; q = [(nd[2 * a] / 10, nd[2 * a + 1] / 10)] + [(e[i] / 10, e[i + 1] / 10) for i in range(7, len(e) - 1, 2)] + [(nd[2 * b] / 10, nd[2 * b + 1] / 10)]
    for (ax, az), (bx_, bz) in zip(q, q[1:]):
        L = math.hypot(bx_ - ax, bz - az); n = max(1, int(L / 5))
        for k in range(n): t = k / n; pts.append((ax + (bx_ - ax) * t, az + (bz - az) * t)); hws.append(e[2] / 20)
    pts.append(q[-1]); hws.append(e[2] / 20)
RP = np.array(pts); RH = dem(*xy2ll(RP[:, 0], RP[:, 1])); RW = np.array(hws)
# 건물(중심, 반지름): map.js bld + 칸 파일 tiles/*.json b
blds = list(M.get('bld') or [])
for f in glob.glob(A.city + '/tiles/*.json'): blds += json.load(open(f)).get('b', [])
KEEP = [xy for xy in ((((float(v.split(',')[0]) - lon0) * kx), -(float(v.split(',')[1]) - lat0) * ky) for v in A.keep)]
BC = []; BR = []
for b in blds:
    f = b[1:] if len(b) % 2 else b; xs = np.array(f[0::2]) / 10; zs = np.array(f[1::2]) / 10; cx, cz = xs.mean(), zs.mean()
    if KEEP and min(math.hypot(cx - a, cz - c) for a, c in KEEP) < 14: continue
    BC.append((cx, cz)); BR.append(np.hypot(xs - cx, zs - cz).max())
BC = np.array(BC).reshape(-1, 2); BR = np.array(BR)
V = np.stack([X.ravel(), Z.ravel()], 1); n = len(V)
droad = np.full(n, 1e9); base = np.zeros(n); dbld = np.full(n, 1e9)
for i in range(0, n, 1500):
    v = V[i:i + 1500]; dd = np.hypot(v[:, None, 0] - RP[None, :, 0], v[:, None, 1] - RP[None, :, 1])
    k = dd.argmin(1); droad[i:i + 1500] = dd[np.arange(len(v)), k] - RW[k]
    w = 1 / (dd + 30) ** 3; base[i:i + 1500] = (w * RH[None, :]).sum(1) / w.sum(1)
    if len(BC): dbld[i:i + 1500] = (np.hypot(v[:, None, 0] - BC[None, :, 0], v[:, None, 1] - BC[None, :, 1]) - BR[None, :]).min(1)
ss = lambda a, b, x: np.clip((x - a) / (b - a), 0, 1) ** 2 * (3 - 2 * np.clip((x - a) / (b - a), 0, 1))
ramp = np.minimum(ss(36, 95, droad), ss(3, 25, dbld))   # 그물 한 칸 대각선보다 넓게 눌러야 세모 하나가 길을 덮지 않는다
h = np.maximum((H.ravel() - base) * ramp, 0)   # 엔진 바닥판(-0.08)보다 낮으면 바닥이 비친다
c = C.ravel()
rb = ss(36, 60, droad)[c == 2]; h[c == 2] = np.minimum(np.maximum(h[c == 2], .6 * rb), np.maximum(.6 * rb, h[c == 2] * .3))   # 모래는 낮게
h[c == 3] = -4
q = np.round(h * 8).astype(np.int16)

# ---------- 하늘 지평선(먼 산) ----------
R = 6371000; K = .13   # 빛 굽음 계수
h0 = float(dem(lon0, lat0)) + 2
az = np.arange(0, 360, A.hz_step); dist = []
dd_ = 3000.0
while dd_ <= A.hz_km * 1000: dist.append(dd_); dd_ += max(60, dd_ * .01)
dist = np.array(dist)
AZ, D = np.meshgrid(np.radians(az), dist, indexing='ij')
HX = np.sin(AZ) * D; HZ = -np.cos(AZ) * D   # 북 0, 동 90 (게임 z는 남쪽이 +)
HH = dem(*xy2ll(HX, HZ))
el = np.degrees(np.arctan((HH - h0 - D ** 2 / (2 * R) * (1 - K)) / D)).max(1)
el = np.maximum(el, 0)
hz = {'step': A.hz_step, 'el': [int(round(v * 20)) for v in el]}
if A.snow_deg is not None: hz['snow'] = int(round(A.snow_deg * 20))

if A.ex: hz['ex'] = A.ex
T = {'x0': x0, 'z0': z0, 'step': STEP, 'nx': nx, 'nz': nz, 'h': base64.b64encode(q.tobytes()).decode(), 'c': base64.b64encode(c.astype(np.uint8).tobytes()).decode(), 'hz': hz}
if A.no_mesh: T['mesh'] = False
if A.hz_only: T = {'hz': hz}
if A.pal: T['pal'] = json.loads(A.pal)
js = ('/* 지형. tools/nature/build_nature.py로 만듦. 높이: Copernicus GLO-30 (© DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018, provided under COPERNICUS by the European Union and ESA).\n'
      '   x0,z0: 첫 점(m), step: 간격(m), nx·nz: 점 수, h: Int16(높이×8, 길=0) base64, c: Uint8 땅 종류(0 풀 1 바위 2 모래 3 바다) base64, hz: 하늘 지평선(step도마다 높이각×20) */\n'
      'window.CITY_TERRAIN=' + json.dumps(T, separators=(',', ':')) + ';\n')
open(OUT + '/terrain.js', 'w').write(js)
print('그물', nx, nz, '높이', round(float(h.min()), 1), round(float(h.max()), 1), '종류', np.bincount(c, minlength=4).tolist(),
      '지평선 최고', round(float(el.max()), 2), '도 @', float(az[el.argmax()]), 'KB', len(js) // 1024)
