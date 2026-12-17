# 시안 묶기: python3 sheet.py <사진 접두어 폴더/> <저장.jpg> v1 v2 v3 v4   (접두어 s_<이름>_0001~0005.png)
import sys
from PIL import Image, ImageDraw, ImageFont
S, OUT, V = sys.argv[1], sys.argv[2], sys.argv[3:]
font = ImageFont.load_default(size=56); rows = []
for k, v in enumerate(V):
    im = [Image.open(f'{S}s_{v}_000{i}.png') for i in range(1, 6)]
    full = [i.crop((150, 90, 570, 1000)) for i in im[:3]]; face = [i.crop((60, 170, 660, 790)).resize((440, 455)) for i in im[3:]]
    row = Image.new('RGB', (420 * 3 + 440, 910), (28, 20, 50)); x = 0
    for f in full: row.paste(f, (x, 0)); x += 420
    row.paste(face[0], (x, 0)); row.paste(face[1], (x, 455))
    d = ImageDraw.Draw(row); d.ellipse((14, 14, 94, 94), fill=(255, 79, 163)); d.text((54, 54), str(k + 1), fill=(255, 255, 255), font=font, anchor='mm'); rows.append(row)
W = rows[0].width; sh = Image.new('RGB', (W * 2 + 12, rows[0].height * ((len(rows) + 1) // 2) + 12), (0, 0, 0))
for k, r in enumerate(rows): sh.paste(r, ((k % 2) * (W + 12), (k // 2) * (r.height + 12)))
sh.save(OUT, quality=86); print(sh.size)
