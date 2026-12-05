"""카트만두 하늘 두 겹: 분지 둘레 언덕(3~35km, hz.el)과 그 너머 히말라야(35~150km, hz.far).
엔진의 hz는 한 겹이라 둘레 언덕(2,000~2,700m)이 히말라야를 가린다. 그래서 먼 산을 따로 재서
cities/kathmandu/extras.js의 CX.skyPaint가 언덕 뒤에 눈 덮인 봉우리를 조금 키워(ex) 그린다(시안 ②).
사용: python3 tools/kathmandu/himal.py cities/kathmandu [DEM 폴더]   (build_nature.py --hz-only 다음에)
높이: Copernicus GLO-30 (build_nature.py와 같은 자료·출처)
"""
import json, math, sys, os, urllib.request
import numpy as np
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
city = sys.argv[1]; DEM = sys.argv[2] if len(sys.argv) > 2 else '/tmp/dem'
os.makedirs(DEM, exist_ok=True)
s = open(city + '/map.js').read(); M = json.loads(s[s.index('=') + 1:].rstrip().rstrip(';'))
lon0, lat0 = M['origin']; kx = 111320 * math.cos(math.radians(lat0)); ky = 110574
T = {}
def tile(la, lo):
    if (la, lo) in T: return T[(la, lo)]
    n = 'Copernicus_DSM_COG_10_N%02d_00_E%03d_00_DEM' % (la, lo); f = f'{DEM}/{n}.tif'
    if not os.path.exists(f):
        print('받기', n, flush=True); urllib.request.urlretrieve(f'https://copernicus-dem-30m.s3.amazonaws.com/{n}/{n}.tif', f + '.part'); os.rename(f + '.part', f)
    T[(la, lo)] = np.array(Image.open(f), dtype=np.float32); return T[(la, lo)]
def dem(lon, lat):
    out = np.zeros(lon.shape, np.float32); LA = np.floor(lat).astype(int); LO = np.floor(lon).astype(int)
    for la, lo in set(zip(LA.ravel().tolist(), LO.ravel().tolist())):
        a = tile(la, lo); m = (LA == la) & (LO == lo); H, W = a.shape
        c = np.clip(((lon[m] - lo) * W).astype(int), 0, W - 1); r = np.clip(((la + 1 - lat[m]) * H).astype(int), 0, H - 1)
        out[m] = a[r, c]
    return np.maximum(out, 0)
R, K = 6371000, .13
h0 = float(dem(np.array([lon0]), np.array([lat0]))[0]) + 2
def layer(d0, d1, step=.5):
    az = np.arange(0, 360, step); dist = []; d = d0
    while d <= d1: dist.append(d); d += max(60, d * .01)
    AZ, D = np.meshgrid(np.radians(az), np.array(dist), indexing='ij')
    HH = dem(lon0 + np.sin(AZ) * D / kx, lat0 + np.cos(AZ) * D / ky)
    return np.maximum(np.degrees(np.arctan((HH - h0 - D ** 2 / (2 * R) * (1 - K)) / D)).max(1), 0)
far = layer(35000, 150000)
p = city + '/terrain.js'; js = open(p).read(); i = js.index('{', js.index('CITY_TERRAIN')); TJ = json.loads(js[i:].rstrip().rstrip(';'))
TJ['hz']['far'] = [int(round(v * 20)) for v in far]
open(p, 'w').write(js[:i] + json.dumps(TJ, separators=(',', ':')) + ';\n')
print('땅 높이', round(h0), '먼 산 최고', round(far.max(), 2), '도 @', far.argmax() * .5, '북쪽(330~30도) 평균', round(np.r_[far[660:], far[:60]].mean(), 2))
