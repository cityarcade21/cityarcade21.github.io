# 노출 점검(2026-12-13): python3 expo.py <그림들...>  → 그림마다 순초록(EXPO 공) 픽셀 수. 0이면 가려짐
import sys
import numpy as np
from PIL import Image
for f in sys.argv[1:]:
    a = np.asarray(Image.open(f).convert('RGB')).astype(int)
    n = int(((a[..., 1] > 200) & (a[..., 0] < 60) & (a[..., 2] < 165)).sum())   # 파랑 0·30·55는 sRGB로 0·96·130쯤(2026-12-13 극장2: 전에는 b<70이라 베스·세리나 점을 못 셌음)
    print(f.split('/')[-1], n, 'OK' if n == 0 else '노출')
