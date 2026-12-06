# 눈 색 바꾸기와 눈꺼풀 살짝 내리기 (2026-12-04 사용자: 눈 색을 에메랄드로, 살짝 감은 듯하게)
# python3 eyes.py 입력.json 출력.json   (환경 변수 CLOSE, HUE)
# 1) 게임용 모델에는 표정이 없어서, 원본의 '눈 감기' 표정(eye-left/right-closure)을 CLOSE만큼 모양에 굳혀 넣는다(몸, 눈썹, 속눈썹)
# 2) 눈 그림(eye.png)의 파란 홍채만 골라 색을 바꾼 그림을 출력 json 옆에 eye_emerald.png로 저장하고 eyes가 그것을 쓰게 한다
import json, os, sys
import numpy as np
from PIL import Image

SRC, DST = sys.argv[1], sys.argv[2]
CLOSE = float(os.environ.get('CLOSE', '0.3'))   # 0 = 그대로, 1 = 완전히 감음
HUE = float(os.environ.get('HUE', '150'))        # 홍채 색(도). 150 = 에메랄드 초록
SAT = float(os.environ.get('SAT', '1.15'))       # 채도 배율
M = json.load(open(SRC))
for m in M['meshes']:
    mo = m.get('morph') or {}
    for k in ('eye-left-closure', 'eye-right-closure'):
        if k not in mo or not CLOSE: continue
        P = np.array(m['pos'], float); d = np.array(mo[k]['d'], float).reshape(-1, 3)
        P[np.array(mo[k]['i'])] += CLOSE * d; m['pos'] = P.tolist()
    m.pop('n', None)
E = next(m for m in M['meshes'] if m['name'] == 'eyes')
src = os.path.join(os.path.dirname(SRC), E['tex'])
im = Image.open(src).convert('RGBA'); a = np.array(im)
hsv = np.array(im.convert('RGB').convert('HSV')).astype(float)
h, s = hsv[..., 0] * 360 / 255, hsv[..., 1] / 255
w = np.clip((s - 0.12) / 0.15, 0, 1) * ((h > 170) & (h < 260))   # 파란 홍채만(흰자·핏줄은 빼고)
hsv[..., 0] = np.where(w > 0, HUE * 255 / 360, hsv[..., 0])
hsv[..., 1] = np.clip(hsv[..., 1] * (1 + (SAT - 1) * w), 0, 255)
rgb = np.array(Image.fromarray(hsv.astype(np.uint8), 'HSV').convert('RGB')).astype(float)
out = a.copy(); out[..., :3] = (a[..., :3] * (1 - w[..., None]) + rgb * w[..., None]).astype(np.uint8)
Image.fromarray(out, 'RGBA').save(os.path.join(os.path.dirname(DST), 'eye_emerald.png'))
E['tex'] = 'eye_emerald.png'
json.dump(M, open(DST, 'w'), separators=(',', ':'))
print('close', CLOSE, 'hue', HUE)
