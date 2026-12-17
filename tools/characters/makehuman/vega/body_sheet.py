# 체형 10종 묶기: python3 body_sheet.py <사진폴더/> <저장.jpg>   (b01~b10_0001~0003.png = 비스듬히·옆·뒤)
import sys, json, os
from PIL import Image, ImageDraw, ImageFont
S, OUT = sys.argv[1], sys.argv[2]; C = json.load(open(os.path.dirname(os.path.abspath(__file__)) + '/bodies/combos.json'))
f1 = ImageFont.load_default(size=52); f2 = ImageFont.load_default(size=30); cells = []
for i, (b, h) in enumerate(C, 1):
    im = [Image.open(f'{S}b{i:02d}_000{k}.png').crop((170, 110, 550, 1000)) for k in (1, 2, 3)]
    c = Image.new('RGB', (380 * 3, 890)); [c.paste(m, (380 * k, 0)) for k, m in enumerate(im)]
    d = ImageDraw.Draw(c); d.ellipse((12, 12, 96, 96), fill=(255, 79, 163)); d.text((54, 54), str(i), fill='white', font=f1, anchor='mm')
    d.text((110, 40), f'B{b}  H{h}', fill=(40, 30, 70), font=f2); cells.append(c)
W, H = cells[0].size; sh = Image.new('RGB', (W * 2 + 10, (H + 10) * 5), (0, 0, 0))
for k, c in enumerate(cells): sh.paste(c, ((k % 2) * (W + 10), (k // 2) * (H + 10)))
sh.save(OUT, quality=85); print(sh.size)
