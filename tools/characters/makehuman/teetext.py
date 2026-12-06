# 티셔츠 가슴에 글씨 쓰기 (2026-12-04 사용자: 티셔츠 가슴에 Cake 필기체로 휘갈겨서)
# python3 teetext.py 폴더 글꼴.ttf   → 폴더/tee.jpg를 TEX_N 크기로 키우고 가슴 앞에 글씨를 그린다(게임용 그림을 만든 뒤, 한 번만)
# 티셔츠 그림은 옆으로 누워 있어서(u = 몸 위아래, v = 몸 좌우) 앞가슴 점들로 몸 좌표(x, y) → 그림 좌표 관계를 맞춰 글씨를 그대로 옮긴다
import json, os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont

D, FONT = sys.argv[1], sys.argv[2]
TEXT = os.environ.get('TEE_TEXT', 'Cake')
X0 = float(os.environ.get('TEE_X', '0')); Y0 = float(os.environ.get('TEE_Y', '4.75'))  # 글씨 가운데(0.1m 단위)
WID = float(os.environ.get('TEE_W', '2.0'))       # 글씨 폭(0.2m)
TILT = float(os.environ.get('TEE_TILT', '8'))     # 오른쪽이 올라가게 기울이기(도)
COL = tuple(int(c) for c in os.environ.get('TEE_COL', '25,22,24').split(','))
N = int(os.environ.get('TEX_N', '2048'))
M = json.load(open(os.path.join(D, 'hero_game.json'))); t = next(m for m in M['meshes'] if m['name'] == 'tee')
P = np.array(t['pos']); U = np.array(t['uv'])
s = (np.abs(P[:, 0]) < 1.0) & (P[:, 2] > 1.0) & (P[:, 1] > 3.8) & (P[:, 1] < 5.4)
A = np.c_[np.ones(s.sum()), P[s, 0], P[s, 1]]
cu = np.linalg.lstsq(A, U[s, 0], rcond=None)[0]; cv = np.linalg.lstsq(A, U[s, 1], rcond=None)[0]
# 글씨 그림(위로 똑바로) 만들기
S = 200  # 글씨 그림에서 몸 0.1m가 몇 픽셀인지
f = ImageFont.truetype(FONT, 400); bb = ImageDraw.Draw(Image.new('L', (1, 1))).textbbox((0, 0), TEXT, font=f)
f = ImageFont.truetype(FONT, int(400 * WID * S / (bb[2] - bb[0])))
bb = ImageDraw.Draw(Image.new('L', (1, 1))).textbbox((0, 0), TEXT, font=f)
tw, th = bb[2] - bb[0] + 80, bb[3] - bb[1] + 80
T = Image.new('L', (tw, th)); ImageDraw.Draw(T).text((40 - bb[0], 40 - bb[1]), TEXT, font=f, fill=255)
T = T.rotate(TILT, resample=Image.BICUBIC, expand=True); tw, th = T.size
# 그림 픽셀(col,row) → (u,v) → 몸(x,y) → 글씨 그림(tx,ty): 모두 1차식이라 한 번의 affine으로 묶는다
L = np.array([[cu[1], cu[2]], [cv[1], cv[2]]]); Li = np.linalg.inv(L); o = np.array([cu[0], cv[0]])
def to_t(col, row):
    uv = np.array([col / N, 1 - row / N]); x, y = Li @ (uv - o)
    return tw / 2 + (x - X0) * S, th / 2 - (y - Y0) * S
p0 = np.array(to_t(0, 0)); px = np.array(to_t(1, 0)) - p0; py = np.array(to_t(0, 1)) - p0
mask = T.transform((N, N), Image.AFFINE, (px[0], py[0], p0[0], px[1], py[1], p0[1]), resample=Image.BICUBIC)
im = Image.open(os.path.join(D, 'tee.jpg')).convert('RGB').resize((N, N), Image.LANCZOS)
im.paste(Image.new('RGB', (N, N), COL), (0, 0), mask)
im.save(os.path.join(D, 'tee.jpg'), quality=88)
print('tee text', TEXT, os.path.basename(FONT), 'center', X0, Y0, 'width', WID, 'tex', N, os.path.getsize(os.path.join(D, 'tee.jpg')) // 1024, 'KB')
