# 남자 옷 그림 바꾸기(2026-12-05 사용자: 검정 티 + 밀리터리 카고바지). male_casualsuit04 그림(위쪽 티셔츠, 아래쪽 청바지)을 검정 티·올리브 카고로 칠한다.
# python3 man/retex.py 원본_diffuse.png 출력.png   환경변수 CAMO=1이면 얼룩무늬
import sys, os, numpy as np
from PIL import Image, ImageDraw, ImageFilter
im = Image.open(sys.argv[1]).convert('RGB'); W, H = im.size; a = np.asarray(im).astype(float); lum = a.mean(2) / 255
out = a.copy(); cut = int(H * 0.40)
top = lum[:cut]; out[:cut] = (14 + 30 * np.clip(top / max(1e-6, np.percentile(top, 95)), 0, 1))[..., None] * np.array([1.0, 1.0, 1.03])   # 티셔츠: 주름 밝기만 조금 남긴 검정(로고·주황 띠도 덮음)
bot = lum[cut:]; k = np.clip(bot / np.percentile(bot, 90), 0.25, 1.15)[..., None]
col = np.array([92.0, 98, 60])
if os.environ.get('CAMO') == '1':
    r = np.random.default_rng(3); n = Image.fromarray((r.random((H // 24, W // 24)) * 255).astype('uint8')).resize((W, H - cut), Image.BICUBIC).filter(ImageFilter.GaussianBlur(6)); n = np.asarray(n) / 255.0
    pal = np.array([[60, 68, 44], [92, 98, 60], [70, 58, 40], [36, 40, 30]], float); col = pal[np.digitize(n, [0.38, 0.55, 0.68])]
out[cut:] = col * (0.55 + 0.5 * k)
o = Image.fromarray(np.clip(out, 0, 255).astype('uint8'))
# 주머니는 man/finish.py가 옷 점의 실제 위치로 그린다
o.save(sys.argv[2])
