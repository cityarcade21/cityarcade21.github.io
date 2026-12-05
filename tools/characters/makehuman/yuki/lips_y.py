# 입술 색을 차분한 장밋빛으로 (2026-12-05, 사용자가 보낸 입술 참고 사진: 도톰하고 윤곽이 부드러운 장밋빛 입술)
# python3 lips_y.py 피부.jpg 출력.jpg   (모양은 얼굴 값으로: 윗입술·아랫입술 도톰하게, 입술산 또렷하게. HANDOFF_YUKI.md 23차)
# 방법: 피부 그림의 입술 자리(1024 기준 x 895~965, y 495~565)에서 붉은 정도로 입술 칸을 고르고, 밝기 무늬는 남긴 채 색만 목표 색으로 옮긴다. 가장자리는 흐리게
import os, sys
import numpy as np
from PIL import Image, ImageFilter
E = lambda k, v: float(os.environ.get(k, v))
COL = [float(v) for v in os.environ.get('LIP_COL', '190,112,120').split(',')]   # 목표 입술 색
AMT, SOFT = E('LIP_AMT', 0.85), E('LIP_SOFT', 1.6)
im = Image.open(sys.argv[1]).convert('RGB'); W, H = im.size; k = W / 1024
box = tuple(int(v * k) for v in (895, 495, 965, 565)); c = im.crop(box); a = np.array(c).astype(float)
red = a[..., 0] - a[..., 1]; base = np.median(red[:4])                       # 가장자리 줄 = 맨살의 붉은 정도
m = np.clip((red - base - 10) / 22, 0, 1); m = m * m * (3 - 2 * m)
m = np.array(Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(SOFT * k))).astype(float) / 255
lum = a.mean(2, keepdims=True); ref = (lum * m[..., None]).sum() / max(m.sum(), 1e-6)
new = np.array(COL) * (0.55 + 0.45 * lum / ref)                               # 원래 밝기 무늬(입술 선, 주름)를 반쯤 남긴다
o = a + (new - a) * (m[..., None] * AMT)
im.paste(Image.fromarray(o.clip(0, 255).astype(np.uint8)), box); im.save(sys.argv[2], quality=93)
print('lips_y: lip texels', int((m > 0.5).sum()), 'colour', COL)
