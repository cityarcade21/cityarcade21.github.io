# 극장8 갇힌 방 영상 자막·소리(2026-12-13): 영어 위·한국어 아래 테두리 글씨 + 목소리 + 불꽃 소리(SPK 시각)
# python3 th1_sub.py <프레임 폴더(q0_*.png..q3_*.png, 4묶음)> <목소리 폴더> <출력 폴더>  → <출력>/f_00000.png…, audio.wav
import sys, os, glob, json
import numpy as np, soundfile as sf
from PIL import Image, ImageDraw, ImageFont
D, V, O = sys.argv[1:4]; os.makedirs(O, exist_ok=True)
FPS = 24; DUR = 34.0; SR = 24000; SPK = 17.35
LS = json.loads(os.environ.get('LS', '[3,6,9,11,15,19,21,24,27,30]'))
L = json.load(open(V + '/lines.json')); KO = json.load(open(V + '/ko.json'))
# 소리
mix = np.zeros(int(SR * DUR) + SR)
for n in range(len(L)):
    a, sr = sf.read(sorted(glob.glob(f'{V}/l{n:02d}_*.wav'))[0])
    if a.ndim > 1: a = a.mean(1)
    if sr != SR: a = np.interp(np.arange(int(len(a) * SR / sr)) * sr / SR, np.arange(len(a)), a)
    i = int(LS[n] * SR); mix[i:i + len(a)] += a * 0.9
    L[n].append(len(a) / SR)
rng = np.random.default_rng(3)
def noise(sec): return rng.standard_normal(int(sec * SR))
def lowpass(x, k): return np.convolve(x, np.ones(k) / k, 'same')
# 불꽃: 켜짐(작은 훅) → 지글 → 피식(쉬익 줄어듦)
t = np.arange(int(0.3 * SR)) / SR; on = lowpass(noise(0.3), 6) * np.exp(-t * 9) * 0.35 + np.sin(2 * np.pi * 90 * t) * np.exp(-t * 14) * 0.25
cr = noise(0.7) * (rng.random(int(0.7 * SR)) > 0.985) * 0.5 + lowpass(noise(0.7), 4) * 0.05
t2 = np.arange(int(0.45 * SR)) / SR; ps = (noise(0.45) - lowpass(noise(0.45), 3)) * np.exp(-t2 * 7) * 0.4
for s, x in ((SPK, on), (SPK + 0.25, cr), (SPK + 0.95, ps)):
    i = int(s * SR); mix[i:i + len(x)] += x
mix += lowpass(noise(len(mix) / SR), 60) * 0.02   # 방 울림(낮은 바람 소리)
mix = mix[:int(SR * DUR)]; mix *= 0.95 / max(1e-6, np.abs(mix).max())
fi = np.minimum(1, np.arange(len(mix)) / (0.3 * SR)); fo = np.minimum(1, (len(mix) - np.arange(len(mix))) / (0.6 * SR)); mix *= fi * fo
sf.write(O + '/audio.wav', mix, SR)
# 자막
fb = '/usr/share/fonts/truetype/nanum/NanumGothicBold.ttf'; FE = ImageFont.truetype(fb, 58); FK = ImageFont.truetype(fb, 54)
def cap(d, y, txt, f, down=False):   # 길면 두 줄: 영어는 위로, 한국어(down)는 아래로 늘림(극장10: 둘 다 두 줄이면 겹쳤음)
    w = d.textlength(txt, font=f)
    if w > 980:
        ws = txt.split(' '); h = len(ws) // 2; y0 = y if down else y - 64; cap(d, y0, ' '.join(ws[:h]), f); cap(d, y0 + 64, ' '.join(ws[h:]), f); return
    d.text(((1080 - w) / 2, y), txt, font=f, fill='white', stroke_width=5, stroke_fill='black')
fr = []
for j in range(4): fr += sorted(glob.glob(f'{D}/q{j}_*.png'), key=lambda p: int(p.rsplit('_', 1)[1][:-4]))
for k, p in enumerate(fr):
    tt = k / FPS; im = Image.open(p).convert('RGB'); d = ImageDraw.Draw(im)
    for n, (_, _, en, du) in enumerate(L):
        if LS[n] - 0.1 <= tt < LS[n] + du + 0.4: cap(d, 1540, en, FE); cap(d, 1630, KO[n], FK, True)
    im.save(f'{O}/f_{k:05d}.png')
print(len(fr), 'frames')
