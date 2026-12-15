# 극장판 끝 화면(극장9 사용자 요청): 마지막 장면이 0.6초 동안 검게 어두워진 뒤 CITY ARCADE · To be continued... · cityarcade21.com 이 차례로 떠오름
# python3 endcard.py <출력 폴더(f_00000.png…, audio.wav)> [초=3.5]   → 같은 폴더 뒤에 프레임을 붙이고 audio.wav에 무음을 더함
import sys, glob, numpy as np, soundfile as sf
from PIL import Image, ImageDraw, ImageFont
O = sys.argv[1]; SEC = float(sys.argv[2]) if len(sys.argv) > 2 else 3.5; FPS = 24
fr = sorted(glob.glob(O + '/f_*.png')); last = Image.open(fr[-1]).convert('RGB'); W, H = last.size; n0 = len(fr)
fb = '/usr/share/fonts/truetype/nanum/NanumGothicBold.ttf'; FT = ImageFont.truetype(fb, 120); FM = ImageFont.truetype(fb, 64); FS = ImageFont.truetype(fb, 52)
def sm(x): x = min(max(x, 0), 1); return x * x * (3 - 2 * x)
def line(d, y, txt, f, a, col):   # 투명도로 그림(예전엔 색에 a를 곱해 a=0이면 검은 글씨가 어두워지기 전 장면 위에 보였음)
    if a <= 0: return
    w = d.textlength(txt, font=f); d.text(((W - w) / 2, y), txt, font=f, fill=tuple(col) + (int(255 * a),))
for k in range(int(SEC * FPS)):
    t = k / FPS; dark = sm(t / 0.6)
    im = Image.blend(last, Image.new('RGB', (W, H), 'black'), dark); ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    line(d, H * 0.40, 'CITY ARCADE', FT, sm((t - 0.6) / 0.6), (255, 200, 90))
    line(d, H * 0.40 + 170, 'To be continued...', FM, sm((t - 1.2) / 0.6), (235, 235, 235))
    line(d, H * 0.40 + 290, 'cityarcade21.com', FS, sm((t - 1.7) / 0.6), (160, 200, 255))
    im = Image.alpha_composite(im.convert('RGBA'), ov).convert('RGB'); im.save(f'{O}/f_{n0 + k:05d}.png')
a, sr = sf.read(O + '/audio.wav'); z = np.zeros((int(SEC * sr),) + a.shape[1:]); sf.write(O + '/audio.wav', np.concatenate([a, z]), sr)
print('endcard', n0, '+', int(SEC * FPS))
