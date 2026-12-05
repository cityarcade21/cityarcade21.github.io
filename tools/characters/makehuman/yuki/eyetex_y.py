# 눈동자를 크고 짙게 (2026-12-05, 사용자가 보낸 눈 참고 사진: 검은빛 큰 눈동자)
# python3 eyetex_y.py 입력(eye_brown.png) 출력.png   IRIS=1.2(눈동자 크기 배율) DARK=0.3(밝기 배율, 작을수록 검게)
import os, sys
import numpy as np
from PIL import Image
E = lambda k, v: float(os.environ.get(k, v))
S_, DARK = E('IRIS', 1.2), E('DARK', 0.3)
im = Image.open(sys.argv[1]).convert('RGBA'); a = np.array(im).astype(float); H, W = a.shape[:2]; k = W / 1024
yy, xx = np.mgrid[0:H, 0:W].astype(float); o = a.copy()
for cx, cy in ((722 * k, 304 * k), (298 * k, 726 * k)):       # 두 눈동자 가운데(brown_eye.png 기준), 반지름 약 118
    R = 122 * k; dx, dy = xx - cx, yy - cy; r = np.hypot(dx, dy); m = r < R * S_ * 1.15
    sx = np.clip(cx + dx / S_, 0, W - 1).round().astype(int); sy = np.clip(cy + dy / S_, 0, H - 1).round().astype(int)
    big = a[sy, sx]                                           # 가운데에서 S_배 늘린 그림
    w = np.clip((R * S_ * 1.12 - r) / (R * S_ * 0.12), 0, 1)[..., None]   # 가장자리에서 원래 흰자와 섞기
    inner = np.clip((R * S_ * 1.0 - r) / (R * S_ * 0.1), 0, 1)[..., None]  # 눈동자 안쪽만 어둡게
    col = big.copy(); col[..., :3] = col[..., :3] * (1 - inner * (1 - DARK)) * (1 - inner * 0.0) ; col[..., :3] = col[..., :3] * (1 - inner * 0.35) + col[..., :3].mean(2, keepdims=True) * inner * 0.35   # 붉은 기 빼기
    o = np.where(m[..., None], o * (1 - w) + col * w, o)
Image.fromarray(o.clip(0, 255).astype(np.uint8), 'RGBA').save(sys.argv[2]); print('eyetex_y: iris x', S_, 'dark', DARK)
