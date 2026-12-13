#!/usr/bin/env python3
# 셀카 사진으로 릴스 3편(A 글자형, B 픽시 시점, C 대사형) 만들기
import sys, os, subprocess, numpy as np, soundfile as sf
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, '/home/user/cityarcade21.github.io/tools/characters/makehuman/group')
from subsafe import skin
S = os.environ.get('S', '.'); T0 = os.environ.get('T0', '')  # S=스크래치, T0=reels_<T0> 폴더 시각
PH = lambda n: f'{S}/reels_{T0}/selfie_{n:03d}_{T0}.png'
FONT = '/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc'
W, H, FPS, SR = 1080, 1920, 30, 24000
_cache = {}
def load(n):
    if n not in _cache: _cache[n] = Image.open(PH(n)).convert('RGB')
    return _cache[n]

def kb(n, u, z0=1.0, z1=1.06):  # 천천히 줌인
    im = load(n); z = z0 + (z1 - z0) * u
    w, h = int(W / z), int(H / z); x, y = (W - w) // 2, int((H - h) * 0.45)
    return im.crop((x, y, x + w, y + h)).resize((W, H), Image.BILINEAR)

def wrap(d, txt, f, maxw):
    lines, cur = [], ''
    for ch in txt:
        if d.textlength(cur + ch, font=f) > maxw and cur:
            sp = cur.rfind(' ')
            if sp > 0: lines.append(cur[:sp]); cur = cur[sp + 1:] + ch
            else: lines.append(cur); cur = ch
        else: cur += ch
    if cur: lines.append(cur)
    return lines

_ypos = {}
def place(img, key, bh):  # 글자 안전 영역(y 340~1550) 안에서 살색이 가장 적은 자리
    if key in _ypos: return _ypos[key]
    m = skin(np.asarray(img))
    best = None
    for yc in list(range(400, 1500, 30)):
        y1, y2 = yc - bh // 2, yc + bh // 2
        if y1 < 340 or y2 > 1550: continue
        s = m[y1:y2, 60:890].mean()
        if best is None or s < best[0] - 1e-3: best = (s, yc)
    _ypos[key] = best[1] if best[0] < 0.02 else -1; return _ypos[key]

def caption(img, txt, key, size=64, sub=None):
    d = ImageDraw.Draw(img, 'RGBA'); f = ImageFont.truetype(FONT, size)
    lines = wrap(d, txt, f, 800); fs = ImageFont.truetype(FONT, int(size * .62))
    sl = wrap(d, sub, fs, 800) if sub else []
    lh, slh = int(size * 1.25), int(size * .62 * 1.3)
    bh = lh * len(lines) + slh * len(sl) + 40
    yc = place(img, key, bh)
    if yc < 0:  # 빈 자리 없음 → 그림 아래를 검은 칸으로 덮고 그 안에 자막(얼굴·가슴 위에 얹지 않음)
        d.rectangle([0, 1550 - bh - 30, W, H], fill=(0, 0, 0, 255)); yc = 1550 - bh // 2 - 15
    y = yc - bh // 2
    tw = max([d.textlength(l, font=f) for l in lines] + [d.textlength(l, font=fs) for l in sl])
    x0 = 475 - tw / 2 - 28
    d.rounded_rectangle([x0, y, 475 + tw / 2 + 28, y + bh], 22, fill=(0, 0, 0, 150))
    yy = y + 20
    for l in lines:
        d.text((475, yy), l, font=f, fill='white', anchor='ma', stroke_width=3, stroke_fill='black'); yy += lh
    for l in sl:
        d.text((475, yy), l, font=fs, fill=(255, 230, 120), anchor='ma', stroke_width=2, stroke_fill='black'); yy += slh
    return img

def music(dur, vol=0.22):  # 직접 합성한 경쾌한 반주(4박, 120bpm)
    t = np.arange(int(dur * SR)) / SR; out = np.zeros_like(t); beat = 0.5
    chords = [[261.6, 329.6, 392.0], [220.0, 261.6, 329.6], [174.6, 220.0, 261.6], [196.0, 246.9, 392.0]]
    for i in range(int(dur / beat) + 1):
        s = int(i * beat * SR); n = min(len(t) - s, int(beat * SR))
        if n <= 0: break
        tt = np.arange(n) / SR
        out[s:s + n] += 0.6 * np.sin(2 * np.pi * (50 + 80 * np.exp(-tt * 30)) * tt) * np.exp(-tt * 9)  # 킥
        if i % 2: out[s:s + n] += 0.12 * np.random.randn(n) * np.exp(-tt * 40)  # 박수 소리
        ch = chords[(i // 4) % 4]
        for k, fq in enumerate(ch):
            st = int(k * beat / 3 * SR)
            if st < n: out[s + st:s + n] += 0.12 * np.sin(2 * np.pi * fq * 2 * tt[:n - st]) * np.exp(-tt[:n - st] * 6)
        out[s:s + n] += 0.15 * np.sin(2 * np.pi * ch[0] / 2 * tt) * np.exp(-tt * 3)  # 베이스
    out = out / (np.abs(out).max() + 1e-9) * vol
    fade = int(0.6 * SR); out[-fade:] *= np.linspace(1, 0, fade)
    return out

def render(name, segs, audio):
    dur = sum(s[1] for s in segs); out = f'{S}/{name}.mp4'; tmp = out + '.v.mp4'
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', tmp], stdin=subprocess.PIPE)
    for si, (n, d, txt, sub) in enumerate(segs):
        nf = max(1, round(d * FPS))
        for k in range(nf):
            img = kb(n, k / nf)
            if txt: img = caption(img, txt, (name, si), sub=sub)
            p.stdin.write(img.tobytes())
    p.stdin.close(); p.wait()
    a = audio[:int(dur * SR)]
    if len(a) < int(dur * SR): a = np.pad(a, (0, int(dur * SR) - len(a)))
    sf.write(out + '.wav', a, SR)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', tmp, '-i', out + '.wav', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '160k', '-shortest', out])
    os.remove(tmp); os.remove(out + '.wav'); print(name, round(dur, 2), 's')
    return out

def A():
    segs = [(80, 1.5, '픽시가 우리를 가뒀다', None), (5, 1.5, '탈출 계획: 없음', None),
            (1, .5, '그래서 셀카를 찍었다', None), (20, .5, '그래서 셀카를 찍었다', None), (3, .5, '그래서 셀카를 찍었다', None),
            (14, 1.5, '베스: 공주는 조명이 생명', None), (7, 1.5, 'K: …이게 최선이야?', None),
            (13, .9, '세리나: 마법으로 문 열어 볼게', None), (12, .6, '(실패)', None)]
    segs += [(n, .375, None, None) for n in (64, 66, 67, 69, 72, 73, 75, 76)]
    segs += [(18, 1.5, '픽시한테 보내자', None), (96, 1.5, '다음은 너야', None)]
    return render('A', segs, music(sum(s[1] for s in segs)))

def B():
    segs = [(91, 2, '벌 주려고 가뒀는데', None),
            (1, .67, '왜 셀카를 찍고 있어?', None), (22, .67, '왜 셀카를 찍고 있어?', None), (40, .66, '왜 셀카를 찍고 있어?', None)]
    segs += [(n, 2 / 7, '포즈까지 맞춰서?', None) for n in range(64, 71)]
    segs += [(92, 1, '…나만 빼고?', None), (93, 1, '…나만 빼고?', None), (95, 1, '…나만 빼고?', None)]
    segs += [(n, .375, '(다 같이 V)', None) for n in range(83, 91)]
    segs += [(100, 3, '베스: "Let us out, Pixie."', '픽시, 꺼내 줘')]
    return render('B', segs, music(sum(s[1] for s in segs), .2))

def C():
    from kokoro_onnx import Kokoro
    kk = Kokoro(f'{S}/kk/kokoro-v1.0.onnx', f'{S}/kk/voices-v1.0.bin')
    bess = 0.5 * kk.get_voice_style('bf_isabella') + 0.5 * kk.get_voice_style('af_nicole')
    V = {'se': ('af_sarah', 1.0, '세리나'), 'K': ('af_bella', .95, 'K'), 'be': (bess, .88, '베스')}
    L = [('se', "Okay. Door's gone.", '문이 없어졌어', [80]),
         ('K', "Great. Pixie's still mad.", '픽시 아직 화났네', [7]),
         ('be', "Then we document it. Phone!", '그럼 기록해. 폰!', [14]),
         ('K', "Seriously?", '진심이야?', [1, 20]),
         ('be', "Pose. Pose. Pose.", '포즈, 포즈, 포즈', [64, 67, 69, 72, 73, 76]),
         ('se', "Send it to her. She'll want in.", '픽시한테 보내. 끼고 싶어질걸', [18, 96])]
    segs, voice = [], []
    for who, en, ko, pics in L:
        v, sp, nm = V[who]
        a, sr = kk.create(en, voice=v, speed=sp, lang='en-us' if who != 'be' else 'en-gb')
        if sr != SR: a = np.interp(np.arange(int(len(a) * SR / sr)) * sr / SR, np.arange(len(a)), a)
        gap = 0.25; d = len(a) / SR + gap
        voice.append(np.concatenate([a, np.zeros(int(gap * SR))]))
        for n in pics: segs.append((n, d / len(pics), f'{nm}: {en}', ko))
    segs[-1] = (segs[-1][0], segs[-1][1] + .8, segs[-1][2], segs[-1][3])
    vo = np.concatenate(voice); dur = sum(s[1] for s in segs)
    vo = np.pad(vo, (0, int(dur * SR) - len(vo) + 10))[:int(dur * SR)]
    mix = vo / (np.abs(vo).max() + 1e-9) * .9 + music(dur, .08)
    return render('C', segs, mix)

for w in sys.argv[1:]: {'A': A, 'B': B, 'C': C}[w]()
