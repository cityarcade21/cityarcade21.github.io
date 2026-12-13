# stand_talk 영상 자막(극장6, 사용자 "자막은 영어 아래 한국어로"): 그림마다 영어(위)·한국어(아래) 테두리 글씨
# python3 stand_talk_sub.py <그림 폴더(q{i%4}_{i//4+NK}.png)> <NK> <목소리 폴더> <출력 폴더>  → <출력>/f0000.png…
import sys, os, glob, json
import soundfile as sf
from PIL import Image, ImageDraw, ImageFont
D, NK, V, O = sys.argv[1], int(sys.argv[2]), sys.argv[3], sys.argv[4]; os.makedirs(O, exist_ok=True)
LS = json.loads(os.environ.get('LS', '[2.0, 5.0, 8.0, 11.0]')); FPS = 24; N = 360
KO = ['어떻게 된 거야?', '픽시의 장난이군.', '어떡하지?', '잭이 어떻게든 하겠지.']
L = json.load(open(V + '/lines.json'))
if os.path.exists(V + '/ko.json'): KO = json.load(open(V + '/ko.json'))   # 극장7: 대사 판마다 한국어
SUB = []
for n, (_, _, en) in enumerate(L):
    a, sr = sf.read(sorted(glob.glob(f'{V}/l{n:02d}_*.wav'))[0]); SUB.append((LS[n] - 0.1, LS[n] + len(a) / sr + 0.4, en, KO[n]))
FE = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 60)
FK = ImageFont.truetype('/usr/share/fonts/truetype/nanum/NanumGothicBold.ttf', 60)
for i in range(N):
    t = i / FPS; im = Image.open(f'{D}/q{i % 4}_{i // 4 + NK}.png').convert('RGB'); d = ImageDraw.Draw(im)
    for a, b, en, ko in SUB:
        if a <= t < b:
            d.text((540, 1560), en, font=FE, fill='white', anchor='mm', stroke_width=5, stroke_fill='black')
            d.text((540, 1645), ko, font=FK, fill='white', anchor='mm', stroke_width=5, stroke_fill='black')
    im.save(f'{O}/f{i:04d}.png')
