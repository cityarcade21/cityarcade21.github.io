# 롱폼 스틸에 자막 얹기(2026-12-13 단셀5): 그림 1920×880 + 아래 검은 칸 200 → 1920×1080. 영어 위·한국어 아래
# 자막은 그림 아래 검은 칸에만 써서 얼굴·가슴을 가리지 않는다(사용자 규칙)
# python3 lf_sub.py <그림 폴더 lf<판>> <자막 json(longform.py가 만든 <판>_sub.json)> <한국어 글꼴 ttf> <저장 폴더> <파일 이름 앞부분>
import json, sys, os, glob
from PIL import Image, ImageDraw, ImageFont
D, SJ, KF, OUT, PRE = sys.argv[1:6]
subs = json.load(open(SJ)); os.makedirs(OUT, exist_ok=True)
EF = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def fit(d, t, path, size, w=1800):
    f = ImageFont.truetype(path, size)
    while d.textlength(t, font=f) > w: f = ImageFont.truetype(path, f.size - 2)
    return f
for k, (en, ko) in enumerate(subs):
    p = '%s/s_%d.png' % (D, k)
    if not os.path.exists(p): continue
    pic = Image.open(p).convert('RGB').resize((1920, 880))
    im = Image.new('RGB', (1920, 1080), 'black'); im.paste(pic, (0, 0)); d = ImageDraw.Draw(im)
    d.text((960, 937), en, font=fit(d, en, EF, 46), fill='white', anchor='mm')
    d.text((960, 1017), ko, font=fit(d, ko, KF, 46), fill=(255, 236, 170), anchor='mm')
    im.save('%s/%s_%02d.jpg' % (OUT, PRE, k + 1), quality=92)
print('ok', len(subs))
