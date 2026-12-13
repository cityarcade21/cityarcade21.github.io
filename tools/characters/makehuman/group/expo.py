# 노출 점검(2026-12-13): python3 expo.py <그림들...>  → 그림마다 순초록(EXPO 공) 픽셀 수. 0이면 가려짐
import sys
import numpy as np
from PIL import Image
for f in sys.argv[1:]:
    a = np.asarray(Image.open(f).convert('RGB')).astype(int)
    n = int(((a[..., 1] > 200) & (a[..., 0] < 60) & (a[..., 2] < 70)).sum())
    print(f.split('/')[-1], n, 'OK' if n == 0 else '노출')
