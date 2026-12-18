# 베스 몸매 바꾸기(2026-12-16 베스몸매개선1, 사용자 "전부 다 하기" + "댄스게임에 쓰는 몸")
# 몸·옷·뼈를 같은 공간 변형으로 함께 옮겨서 옷이 몸에 그대로 맞게 한다(점 번호·삼각형·숨김은 그대로).
#   python3 -I tools/bess_body_warp.py <입력 폴더> <출력 폴더> [파일 이름 …]   (파일 이름이 없으면 게임 json 3개 + outfits/*.json 전부)
# 값(환경 변수, 단위는 몸 단위 ≈ 10cm. 좌표: x 옆, y 위, z 앞):
#   가슴  BTX 안쪽으로 모으기, BTY 위로, BTZ 앞으로, BROT 꼭지를 안쪽(앞)으로 돌리는 각도(도), BS 크기 배(1=그대로)
#   허리  WK 허리 가로 줄이기 비율(0.05 = 5%)
#   엉덩이 HL 엉덩이 올리기, HZ 엉덩이 뒤로 나온 정도 줄이기 비율
#   다리  LS 다리 길이 배(1.04 = 4% 길게, 발바닥은 그대로 두고 위를 올림)
import json, os, sys, glob, shutil, numpy as np
IN, OUT = sys.argv[1].rstrip('/'), sys.argv[2].rstrip('/'); FILES = sys.argv[3:]
E = lambda k, d: float(os.environ.get(k, d))
BTX, BTY, BTZ, BROT, BS = E('BTX', 0), E('BTY', 0), E('BTZ', 0), np.radians(E('BROT', 0)), E('BS', 1)
WK, HL, HZ, LS = E('WK', 0), E('HL', 0), E('HZ', 0), E('LS', 1)
YH = 0.9   # 다리 늘이기 경계(사타구니 위)
def sole(d):
    """발바닥 높이: 입력 폴더 게임 몸 중 가장 낮은 점(2026-12-18 몸채우기1: 숫자 -8.03을 적어 두지 않고 모델에서 읽음)"""
    ys = []
    for f in glob.glob(d + '/*_game.json'):
        for m in json.load(open(f))['meshes']:
            if m['name'] == 'body': ys.append(min(p[1] for p in m['pos']))
    return min(ys)
YF = sole(IN)   # 발바닥
sm = lambda t: np.clip(t, 0, 1) ** 2 * (3 - 2 * np.clip(t, 0, 1))

def warp(P):
    P = np.array(P, float); x, y, z = P[:, 0].copy(), P[:, 1].copy(), P[:, 2].copy(); sg = np.where(x >= 0, 1., -1.); ax = np.abs(x)
    # 가슴: 가슴 밑면 중심 둘레를 돌리고(꼭지 안쪽) 옮김. 가운데 선 가까이는 덜 움직여 넘지 않게
    w = np.exp(-((ax - .95) / .78) ** 2 - ((y - 4.2) / .8) ** 2) * sm((z - .25) / .7)
    cx, cy, cz = .95, 4.2, .75
    dx, dy, dz = ax - cx, y - cy, z - cz
    dx, dy, dz = dx * BS, dy * BS, (dz) * BS
    c, s = np.cos(BROT), np.sin(BROT)
    rx, rz = dx * c - dz * s, dx * s + dz * c
    nx = cx + rx - BTX; ny = cy + dy + BTY; nz = cz + rz + BTZ
    mid = sm(ax / .35)
    ax2 = ax + (nx - ax) * w * np.where(nx < ax, mid, 1); y2 = y + (ny - y) * w; z2 = z + (nz - z) * w
    ax2 = np.maximum(ax2, np.minimum(ax, .015))
    # 허리: 가로만 조임(팔은 빼고)
    wy = np.exp(-((y2 - 2.75) / .75) ** 2) * sm((2.0 - ax2) / .45)
    ax2 = ax2 * (1 - WK * wy); z2 = z2 - WK * .5 * wy * np.maximum(z2 + .2, 0) * sm((z2 + .2) / .6)
    # 엉덩이: 뒤쪽 살을 위로, 아래쪽을 더 올려 둥글게 + 뒤로 나온 정도 줄임
    hb = np.exp(-((ax2 - .75) / 1.0) ** 2 - ((y2 - 1.05) / .85) ** 2) * sm((-z2 - .1) / .55) * sm((2.1 - ax2) / .4)
    y2 = y2 + HL * hb * (1 + .6 * sm((1.1 - y2) / .9)); z2 = z2 + HZ * hb * np.maximum(-z2, 0)
    # 다리 길이
    y2 = np.where(y2 < YH, YF + (y2 - YF) * LS, y2 + (LS - 1) * (YH - YF))
    return np.stack([sg * ax2, y2, z2], 1)

def normals(P, N):
    N = np.array(N, float).reshape(-1, 3); e = 1e-3; J = np.zeros((len(P), 3, 3))
    for k in range(3):
        d = np.zeros(3); d[k] = e; J[:, :, k] = (warp(P + d) - warp(P - d)) / (2 * e)
    M = np.linalg.inv(J).transpose(0, 2, 1); N2 = np.einsum('nij,nj->ni', M, N)
    return (N2 / (np.linalg.norm(N2, axis=1, keepdims=True) + 1e-9)).round(3)

def do(f):
    M = json.load(open(IN + '/' + f))
    for m in M.get('meshes', []):
        flat = not isinstance(m['pos'][0], list); P = np.array(m['pos'], float).reshape(-1, 3)
        if m.get('n') and len(m['n']) == P.size: m['n'] = normals(P, m['n']).ravel().tolist()
        Q = np.round(warp(P), 4); m['pos'] = Q.ravel().tolist() if flat else Q.tolist()
    for b in M.get('bones', []):
        b['head'], b['tail'] = [np.round(warp([v])[0], 5).tolist() for v in (b['head'], b['tail'])]
    os.makedirs(os.path.dirname(OUT + '/' + f), exist_ok=True)
    json.dump(M, open(OUT + '/' + f, 'w'), separators=(',', ':'))

if __name__ == '__main__':
    if not FILES: FILES = ['hero_game.json', 'longtee_game.json', 'suit_game.json'] + ['outfits/' + os.path.basename(p) for p in sorted(glob.glob(IN + '/outfits/mh*.json'))]
    for f in FILES: do(f)
    print('warp', len(FILES), dict(BTX=BTX, BTY=BTY, BTZ=BTZ, BROT=np.degrees(BROT), BS=BS, WK=WK, HL=HL, HZ=HZ, LS=LS))
