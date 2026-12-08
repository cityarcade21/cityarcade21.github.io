# 지금 옷(티·반바지) 색 바꾸기(2026-12-06): python3 recolor_tee.py tee.jpg shorts.jpg 출력머리 '#티색' '#바지색'
# 티 그림은 흰 바탕 명암, 반바지 그림은 분홍(채도 높은 곳)만 바지 → 밝기 비율을 지키며 새 색을 곱한다
import sys
import numpy as np
from PIL import Image
hx = lambda h: np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], float)
tee, sh, out, ct, cs = sys.argv[1:6]
a = np.array(Image.open(tee).convert('RGB'), float); L = a.mean(2, keepdims=True); ref = np.median(L)
Image.fromarray(np.clip(L / ref * hx(ct), 0, 255).astype(np.uint8)).save(out + '_tee.jpg', quality=88)
b = np.array(Image.open(sh).convert('RGB'), float); Lb = b.mean(2, keepdims=True)
sat = (b.max(2) - b.min(2))[:, :, None]; m = np.clip((sat - 25) / 30, 0, 1)
refb = np.median(Lb[m[:, :, 0] > 0.5]) if (m > 0.5).any() else ref
nb = np.clip(Lb / refb * hx(cs), 0, 255)
Image.fromarray((b * (1 - m) + nb * m).astype(np.uint8)).save(out + '_shorts.jpg', quality=88)
print(out)
