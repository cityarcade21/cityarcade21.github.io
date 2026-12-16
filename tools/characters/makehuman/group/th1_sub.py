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
    L[n].append(len(a) / SR); L[n].append(a)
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
fb = '/usr/share/fonts/truetype/nanum/NanumGothicBold.ttf'; FE = ImageFont.truetype(fb, 54); FK = ImageFont.truetype(fb, 50)
# 자막은 릴스 글자 안전 영역 안(극장10 사용자 "릴스영역확인"): y 250~1550, 아래쪽 x 60~890 → 가운데 x 475, 폭 800, 아래 끝 1530. 두 줄이면 길이를 고르게
def wrap(d, txt, f, mw=800):
    ls, cur = [], ''
    for w in txt.split(' '):
        t = (cur + ' ' + w).strip()
        if d.textlength(t, font=f) <= mw or not cur: cur = t
        else: ls.append(cur); cur = w
    ls.append(cur)
    if len(ls) == 2:
        ws = txt.split(' '); k = min(range(1, len(ws)), key=lambda k: max(d.textlength(' '.join(ws[:k]), font=f), d.textlength(' '.join(ws[k:]), font=f))); ls = [' '.join(ws[:k]), ' '.join(ws[k:])]
    return ls
def subs(d, en, ko):
    le, lk = wrap(d, en, FE), wrap(d, ko, FK); y = 1530 - (len(le) * 62 + 22 + len(lk) * 58)
    for l, f, h in [(l, FE, 62) for l in le] + [(None, None, 22)] + [(l, FK, 58) for l in lk]:
        if l: d.text((475 - d.textlength(l, font=f) / 2, y), l, font=f, fill='white', stroke_width=5, stroke_fill='black')
        y += h
# 긴 자막은 두 장으로 나눔(극장12 사용자 "이렇게 긴 자막은 2개로 나눠서", 시안 확정): 나누는 시각 = 목소리에서 앞 문장이 끝난 쉼(가운데에 가장 가까운 조용한 틈)
SPLIT = {int(k): v for k, v in json.loads(os.environ.get('SPLIT', json.dumps({3: [["Because we laughed?", "우리가 웃어서?"], ["She knelt! It was funny!", "걔가 무릎 꿇었잖아! 웃겼다고!"]]}))).items()}
def gap(a, frac):
    w = int(0.02 * SR); e = np.array([np.abs(a[i:i + w]).mean() for i in range(0, len(a) - w, w)]); q = e < e.max() * 0.05
    best, bi = None, None
    i = 0
    while i < len(q):
        if q[i]:
            j = i
            while j < len(q) and q[j]: j += 1
            if j - i >= 5 and i > 0 and j < len(q):
                c = (i + j) / 2 * w / SR; d = abs(c / (len(a) / SR) - frac)
                if best is None or d < best: best, bi = d, c
            i = j
        else: i += 1
    return bi if bi is not None else frac * len(a) / SR
CARDS = []   # (시작, 끝, 영어, 한국어)
for n, (_, _, en, du, a) in enumerate(L):
    if n in SPLIT:
        p1, p2 = SPLIT[n]; g = gap(a, len(p1[0]) / (len(p1[0]) + len(p2[0]))); print('split', n, round(LS[n] + g, 2))
        CARDS += [(LS[n] - 0.1, LS[n] + g, p1[0], p1[1]), (LS[n] + g, LS[n] + du + 0.4, p2[0], p2[1])]
    else: CARDS.append((LS[n] - 0.1, LS[n] + du + 0.4, en, KO[n]))
fr = []
for j in range(4): fr += sorted(glob.glob(f'{D}/q{j}_*.png'), key=lambda p: int(p.rsplit('_', 1)[1][:-4]))
for k, p in enumerate(fr):
    tt = k / FPS; im = Image.open(p).convert('RGB'); d = ImageDraw.Draw(im)
    for s0, s1, en, ko in CARDS:
        if s0 <= tt < s1: subs(d, en, ko)
    im.save(f'{O}/f_{k:05d}.png')
print(len(fr), 'frames')
