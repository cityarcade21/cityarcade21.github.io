# 체형 4x3 묶기: python3 grid_sheet.py <사진폴더/> <저장.jpg>   (g01~g12_0001~0003.png = 비스듬히·옆·뒤, 가로 가슴 B1~4 · 세로 엉덩이 H1~3)
import sys, json, os
from PIL import Image, ImageDraw, ImageFont
S, OUT = sys.argv[1], sys.argv[2]; C = json.load(open(os.path.dirname(os.path.abspath(__file__)) + '/bodies/grid.json'))
f1 = ImageFont.load_default(size=46); f2 = ImageFont.load_default(size=28); cells = []
for i, (b, h) in enumerate(C, 1):
    im = [Image.open(f'{S}g{i:02d}_000{k}.png').crop((220, 110, 500, 1000)) for k in (1, 2, 3)]
    c = Image.new('RGB', (280 * 3, 890)); [c.paste(m, (280 * k, 0)) for k, m in enumerate(im)]
    d = ImageDraw.Draw(c); d.ellipse((10, 10, 86, 86), fill=(255, 79, 163)); d.text((48, 48), str(i), fill='white', font=f1, anchor='mm')
    d.text((98, 34), f'B{b}  H{h}', fill=(40, 30, 70), font=f2); cells.append(c)
W, H = cells[0].size; sh = Image.new('RGB', ((W + 8) * 4, (H + 8) * 3), (0, 0, 0))
for k, c in enumerate(cells): sh.paste(c, ((k % 4) * (W + 8), (k // 4) * (H + 8)))
sh.save(OUT, quality=85); print(sh.size)
