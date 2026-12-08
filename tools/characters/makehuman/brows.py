# 눈썹을 연하게 (2026-12-04 사용자: 눈썹이 좀 더 연하게)
# python3 brows.py 폴더   → 폴더/brows.png를 고쳐 쓴다(게임용 그림을 만든 뒤에, 한 번만)
# BROW_A: 불투명도 배율(작을수록 옅게), BROW_TINT: 색을 밝은 갈색(머리색 쪽)으로 섞는 비율
import os, sys
import numpy as np
from PIL import Image

D = sys.argv[1]
A = float(os.environ.get('BROW_A', '0.65')); TINT = float(os.environ.get('BROW_TINT', '0.3'))
p = os.path.join(D, 'brows.png'); a = np.array(Image.open(p).convert('RGBA')).astype(float)
a[..., :3] = a[..., :3] * (1 - TINT) + np.array([160, 128, 90]) * TINT
a[..., 3] *= A
Image.fromarray(a.round().astype(np.uint8), 'RGBA').save(p)
print('brows alpha', A, 'tint', TINT)
