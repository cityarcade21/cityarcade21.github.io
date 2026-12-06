# 도톰한 갈색 일자 눈썹 그림 만들기 (2026-12-06, 얼굴 8번). python3 browthick.py brow010.png 출력.png
# 원래 눈썹 그림의 불투명한 자리를 넓히고(MaxFilter 5 + 흐림 1.8) 갈색 한 가지로 칠한다. 예전 brow_y2.png는 아주 가는 선이라 거의 안 보였다
import sys
import numpy as np
from PIL import Image, ImageFilter
a = Image.open(sys.argv[1]).convert('RGBA'); al = a.split()[3].filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(1.8))
rgb = np.zeros((a.size[1], a.size[0], 3), 'uint8'); rgb[:] = (92, 68, 54)
Image.fromarray(np.dstack([rgb, np.asarray(al)]), 'RGBA').save(sys.argv[2])
