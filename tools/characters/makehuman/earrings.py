# 커다란 금색 링 귀걸이 달기 (2026-12-04 사용자 요청)
# python3 earrings.py 폴더/hero_game.json   → 같은 파일에 'earrings' 그물을 더하고, 같은 폴더에 hoop.jpg(금색 그림)를 쓴다
# 게임용 모델(줄인 뒤)에 마지막으로 더한다. 머리뼈(head)에 100% 붙여서 고개를 돌리면 같이 움직인다(흔들림은 없음)
# 귓불 아래 끝(재어 둔 값 ±0.79, 7.13, 0.40) 바로 밑에 고리 윗부분이 걸리게, 얼굴 옆면과 나란한 세로 고리로 만든다
import json, os, sys
import numpy as np
from PIL import Image

DST = sys.argv[1]
R = float(os.environ.get('HOOP_R', '0.25'))     # 고리 반지름(0.1m 단위, 0.25 = 지름 5cm)
TUBE = float(os.environ.get('HOOP_T', '0.018'))  # 고리 굵기(반지름)
LOBE = np.array(json.loads(os.environ['HOOP_LOBE']) if os.environ.get('HOOP_LOBE') else [0.80, 7.12, 0.40])   # 다른 몸은 귓불 자리를 넘김(2026-12-16 메이파커)
DX = float(os.environ.get('HOOP_DX', '0.0'))  # 귓불에서 바깥(+)/안(-)으로. 안으로 넣어 머리카락 속에 살짝 묻히게(2026-12-04 사용자)
DZ = float(os.environ.get('HOOP_DZ', '0'))      # 앞(+)/뒤(-)
TILT = np.radians(float(os.environ.get('HOOP_TILT', '12')))  # 얼굴 옆면을 따라 앞쪽이 살짝 안으로
NU, NV = 48, 10
M = json.load(open(DST)); M['meshes'] = [m for m in M['meshes'] if m['name'] != 'earrings']
head = [b['name'] for b in M['bones']].index('head')
pos, uv, idx = [], [], []
for side in (1, -1):
    base = len(pos)
    c = LOBE * [side, 1, 1] + [DX * side, -R + TUBE, DZ]
    e1 = np.array([0, 1, 0.0]); e2 = np.array([-side * np.sin(TILT), 0, np.cos(TILT)])  # 고리 면(세로, 앞뒤)
    nrm = np.cross(e1, e2)
    for i in range(NU + 1):
        a = 2 * np.pi * i / NU; ring = np.cos(a) * e1 + np.sin(a) * e2
        for j in range(NV + 1):
            b = 2 * np.pi * j / NV
            pos.append((c + R * ring + TUBE * (np.cos(b) * ring + np.sin(b) * nrm)).tolist()); uv.append([i / NU, j / NV])
    for i in range(NU):
        for j in range(NV):
            q = lambda a, b: base + a * (NV + 1) + b
            idx += [q(i, j), q(i + 1, j), q(i + 1, j + 1), q(i, j), q(i + 1, j + 1), q(i, j + 1)]
n = len(pos)
M['meshes'].append({'name': 'earrings', 'pos': pos, 'uv': uv, 'idx': idx, 'tex': 'hoop.jpg', 'order': 2,
                    'skinIndex': [head, 0, 0, 0] * n, 'skinWeight': [1.0, 0, 0, 0] * n})
json.dump(M, open(DST, 'w'), separators=(',', ':'))
# 금색 그림: 굵기 방향(v)으로 밝은 띠(반사)와 어두운 띠를 그려 금속처럼 보이게
v = np.linspace(0, 1, 64)[:, None]; sh = 0.55 + 0.45 * np.cos(2 * np.pi * (v - 0.2)) ** 3
gold = np.array([212, 165, 62]) / 255; img = np.clip(gold * (0.45 + 0.75 * sh) + 0.25 * np.clip(sh - 0.85, 0, 1) * 4, 0, 1)
Image.fromarray((np.repeat(img[:, None, :], 64, 1) * 255).astype(np.uint8)).save(os.path.join(os.path.dirname(DST), 'hoop.jpg'), quality=90)
print('earrings', n, 'verts, R', R)
