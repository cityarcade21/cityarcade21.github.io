# 야구 모자 그림(2026-12-08 K 의상 18, bb_cap.py uv): 남색 + 6쪽 이음선 + 꼭대기 단추 + 앞 흰 K(빨강 테두리)
# 사용: python3 tex_bbcap.py 출력.jpg [NAVY=#24315c RED=#b8323a]
import sys, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
OPT = dict(a.split('=', 1) for a in sys.argv[2:]); hx = lambda h: tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))
NAVY, RED = hx(OPT.get('NAVY', '#24315c')), hx(OPT.get('RED', '#b8323a')); S = 512
im = Image.new('RGB', (S, S), NAVY); d = ImageDraw.Draw(im)
vy = lambda v: (1 - v) * S
for k in range(6): d.line([(k * S / 6 + S / 12, vy(0.02)), (k * S / 6 + S / 12, vy(0.68))], fill=tuple(int(c * 0.7) for c in NAVY), width=2)
d.rectangle([0, vy(0.72), S, vy(0.68)], fill=tuple(int(c * 0.8) for c in NAVY))
d.rectangle([0, vy(0.06), S, vy(0.02)], fill=tuple(int(c * 0.75) for c in NAVY))      # 아랫단 띠
f = ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationSerif-BoldItalic.ttf', 150)
cx, cy = S * 0.5, vy(0.33)
for dx in range(-4, 5, 2):
    for dy in range(-4, 5, 2): d.text((cx + dx, cy + dy), 'K', font=f, fill=RED, anchor='mm')
d.text((cx, cy), 'K', font=f, fill=(246, 245, 240), anchor='mm')
a = np.array(im, float); rng = np.random.default_rng(3)
a *= (1 + 0.03 * rng.normal(0, 1, (S, S)))[:, :, None]
Image.fromarray(a.clip(0, 255).astype(np.uint8)).save(sys.argv[1], quality=90); print('baked', sys.argv[1])
