# 무릎 붉은 얼룩 지우기(2026-12-13 신체오류수정2): MakeHuman 피부 그림의 무릎 자리에 붉고 어두운 칠이 있어 앉으면 멍처럼 보임
# python3 knee_tone.py <피부 그림 in> <out> [세기 0~1, 기본 KT 환경 변수 또는 0.95]
# 무릎 자리(기본 UV, 그림 크기 비율)를 둘레 살색(크게 흐린 그림)에 섞는다. 둥근 가림막으로 가장자리 티 안 나게
import sys, os
import numpy as np
from PIL import Image, ImageFilter
src, dst = sys.argv[1], sys.argv[2]
K = float(sys.argv[3]) if len(sys.argv) > 3 else float(os.environ.get('KT', 0.95))
im = Image.open(src); mode = im.mode; rgb = im.convert('RGB')
W, H = rgb.size
a = np.asarray(rgb).astype(float)
R = 0.045 * W   # 얼룩 반지름(1024에서 약 46px)
# 둘레 살색: 무릎 둘레 고리(R~2R) 평균색에 그림의 밝기 결을 조금 살림
blur = np.asarray(rgb.filter(ImageFilter.GaussianBlur(max(2, W / 400)))).astype(float)
yy, xx = np.mgrid[0:H, 0:W]
out = a.copy()
for u, v in [(0.244, 0.708), (0.513, 0.713)]:
    cx, cy = u * W, v * H
    d = np.hypot(xx - cx, yy - cy)
    ring = (d > R * 1.3) & (d < R * 2.0)
    ref = a[ring].mean(0)
    m = np.clip(1 - (d / R - 0.55) / 0.75, 0, 1); m = m * m * (3 - 2 * m) * K   # 가운데 1, R*1.3에서 0
    # 고운 결(모공 등)은 남기고 색·밝기만 둘레에 맞춤
    fine = a - blur
    tgt = ref + fine * 0.8
    out = out * (1 - m[..., None]) + tgt * m[..., None]
img = Image.fromarray(np.clip(out, 0, 255).astype('uint8'))
if mode == 'RGBA':
    img = img.convert('RGBA'); img.putalpha(im.getchannel('A'))
img.save(dst, quality=95) if dst.lower().endswith(('.jpg', '.jpeg')) else img.save(dst)
print(dst)
