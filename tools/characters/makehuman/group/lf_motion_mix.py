# 롱폼 모션 영상 마무리(2026-12-13 단셀6): 프레임(1920×880) + 아래 검은 칸 200에 자막(영어 위·한국어 아래) + 제목 + 암전·섬광·사진 테두리
# + 소리(목소리 + 직접 합성한 반주(장면 분위기별) + 효과음) → mp4 1920×1080
# python3 lf_motion_mix.py <S> <5|10> <한국어 글꼴 ttf> <저장.mp4>   (프레임 <S>/mo<판>/fr, 시간표 <S>/m<판>.json, 목소리 <S>/v<판>)
import sys, os, json, glob, subprocess, math
import numpy as np, soundfile as sf
from PIL import Image, ImageDraw, ImageFont, ImageEnhance
S, V, KF, OUT = sys.argv[1:5]
m = json.load(open(f'{S}/m{V}.json')); FPS = 24; NF = m['nf']; DUR = NF / FPS; SR = 48000
EF = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
# 판마다 장면 분위기(반주)와 효과음(장면, 박자, 박자 안 초, 종류)
MOOD = {'5': ['night', 'tense', 'eerie', 'tense', 'light', 'soft', 'soft', 'soft', 'tense', 'warm', 'warm', 'warm', 'warm', 'light', 'soft', 'eerie']}
SFX = {'5': [(1, 1, 0.55, 'snap'), (1, 1, 0.7, 'dust'), (1, 3, 0.0, 'boom'), (3, 1, 0.35, 'fire'), (4, 6, 0.25, 'jump'), (8, 0, 0.0, 'rumble'),
             (11, 1, 0.0, 'shimmer'), (11, 4, 0.0, 'chime'), (11, 5, 0.0, 'door'), (13, 4, 0.0, 'shutter'), (15, 0, 0.0, 'ember')]}
MOOD['10'] = ['night', 'tense', 'eerie', 'tense', 'soft', 'light', 'soft', 'soft', 'soft', 'soft', 'tense', 'tense', 'eerie', 'tense', 'warm', 'warm', 'warm', 'warm', 'light', 'soft', 'eerie']
SFX['10'] = [(1, 3, 0.55, 'snap'), (1, 3, 0.7, 'dust'), (1, 5, 0.0, 'boom'), (3, 3, 0.35, 'fire'), (3, 6, 0.25, 'fire'), (3, 6, 1.55, 'fire'), (5, 6, 0.25, 'jump'),
             (10, 0, 0.0, 'rumble'), (12, 1, 0.0, 'boom'), (12, 1, 0.0, 'ember'), (16, 1, 0.0, 'shimmer'), (16, 8, 0.0, 'chime'), (16, 9, 0.0, 'door'), (18, 6, 0.0, 'shutter'),
             (20, 0, 0.0, 'shimmer'), (20, 1, 0.0, 'ember')]
if os.environ.get('LFTAB'): exec(open(os.environ['LFTAB']).read())   # 10분 판 등은 표를 파일로 덧붙일 수 있음
segs = m['segs']; seg = {(s['scene'], s['beat']): s for s in segs}
scenes = m['scenes']
def segat(t):
    r = None
    for s in segs:
        if s['t0'] <= t + 1e-9: r = s
    return r
# ---------- 밝기(장면 사이 짧은 암전, 암전 박자, 섬광) ----------
def bright(t):
    if t < m['title']: return 1.0
    s = segat(t); k = 1.0
    for (ti, t0, d) in scenes:
        k = min(k, min(1, (t - t0) / 0.3) if t >= t0 else 1, min(1, (t0 + d - t) / 0.25) if t < t0 + d else 1)
    if s['black']: k = min(k, max(0, 1 - (t - s['t0']) / 0.5))
    return max(0.0, k)
def flash(t):
    s = segat(t); return max(0, 1 - (t - s['t0']) / 0.3) if s and s['flash'] else 0
# ---------- 글자 ----------
fcache = {}
def font(p, sz):
    if (p, sz) not in fcache: fcache[(p, sz)] = ImageFont.truetype(p, sz)
    return fcache[(p, sz)]
def fit(d, t, p, sz, w=1820):
    while sz > 20 and d.textlength(t, font=font(p, sz)) > w: sz -= 2
    return font(p, sz)
def subat(t):
    for (t0, t1, en, ko) in m['subs']:
        if t0 <= t < t1: return en, ko
    return None
def title_img(t):
    im = Image.new('RGB', (1920, 1080), 'black'); d = ImageDraw.Draw(im)
    a = min(1, t / 0.8, (m['title'] - t) / 0.6); c = int(235 * max(0, a))
    d.text((960, 470), 'The Concrete Room', font=font(EF, 92), fill=(c, c, c), anchor='mm')
    d.text((960, 580), '콘크리트 방', font=font(KF, 44), fill=(int(c * 0.85),) * 3, anchor='mm')
    return im
def bezel(pic):
    bg = Image.new('RGB', (1920, 880), (14, 14, 18)); w, h = 1560, 715; x, y = (1920 - w) // 2, (880 - h) // 2
    d = ImageDraw.Draw(bg); d.rounded_rectangle((x - 26, y - 26, x + w + 26, y + h + 26), 46, fill=(30, 30, 34), outline=(70, 70, 76), width=3)
    bg.paste(pic.resize((w, h)), (x, y)); d.ellipse((x + w + 6, y + h // 2 - 7, x + w + 20, y + h // 2 + 7), fill=(12, 12, 14)); return bg
tmp = OUT + '.v.mp4'
p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1920x1080', '-r', str(FPS), '-i', '-',
                      '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', tmp], stdin=subprocess.PIPE)
last = None
for f in range(NF):
    t = f / FPS
    if t < m['title']: p.stdin.write(title_img(t).tobytes()); continue
    fp = f'{S}/mo{V}/fr/f_%05d.png' % f
    if os.path.exists(fp): pic = Image.open(fp).convert('RGB'); last = pic
    else: pic = last if last is not None else Image.new('RGB', (1920, 880))
    if pic.size != (1920, 880): pic = pic.resize((1920, 880))
    s = segat(t)
    if s['photo']: pic = bezel(pic)
    k = bright(t)
    if k < 0.999: pic = ImageEnhance.Brightness(pic).enhance(k)
    if s.get('memory'):   # 기억 번쩍임: 주황 불빛이 일렁이고 처음에 하얗게 번쩍
        u = t - s['t0']; al = 0.32 + 0.18 * math.sin(u * 31) * math.sin(u * 7)
        pic = Image.blend(pic, Image.new('RGB', pic.size, (255, 110, 30)), max(0.0, min(0.6, al)))
        if u < 0.18 or 0.9 < u < 1.0: pic = Image.blend(pic, Image.new('RGB', pic.size, 'white'), 0.7)
    fl = flash(t)
    if fl > 0: pic = Image.blend(pic, Image.new('RGB', pic.size, 'white'), fl)
    im = Image.new('RGB', (1920, 1080), 'black'); im.paste(pic, (0, 0)); d = ImageDraw.Draw(im)
    sb = subat(t)
    if sb:
        en, ko = sb; d.text((960, 935), en, font=fit(d, en, EF, 42), fill='white', anchor='mm')
        d.text((960, 1015), ko, font=fit(d, ko, KF, 42), fill=(255, 236, 170), anchor='mm')
    p.stdin.write(im.tobytes())
p.stdin.close(); p.wait()
# ---------- 소리 ----------
n = int(DUR * SR) + SR; tt = np.arange(n) / SR; rng = np.random.default_rng(7)
def env_ad(N, a, d): e = np.ones(N); ka = int(a * SR); kd = int(d * SR); e[:ka] = np.linspace(0, 1, ka) if ka else 1; e[-kd:] = np.minimum(e[-kd:], np.linspace(1, 0, kd)) if kd else e[-kd:]; return e
def _ma(x, k):
    c = np.cumsum(np.concatenate([[0.0], x])); y = (c[k:] - c[:-k]) / k; pad_ = len(x) - len(y); return np.concatenate([np.full(pad_ // 2, y[0]), y, np.full(pad_ - pad_ // 2, y[-1])])
def lpf(x, k=64):   # 빠른 저역(이동 평균 두 번, 누적합)
    k = max(1, int(k)); return _ma(_ma(x, k), k)
NOTE = lambda s: 440 * 2 ** (s / 12)
CH = {'night': [[-21, -14, -9, -5], [-23, -16, -11, -7], [-26, -19, -14, -9], [-24, -17, -12, -9]],      # 가단조 계열, 어둡고 넓게
      'tense': [[-24, -23, -12, -11], [-22, -21, -10, -9]], 'eerie': [[-21, -15, -9, -3], [-20, -14, -8, -2]],
      'light': [[-9, -5, -2, 3], [-14, -10, -7, -2], [-11, -7, -4, 1], [-16, -12, -9, -4]],             # 다장조 계열
      'soft': [[-16, -9, -5, -2], [-19, -12, -7, -4], [-14, -7, -4, 0], [-21, -14, -9, -5]],
      'warm': [[-16, -12, -9, -4], [-11, -7, -4, 1], [-18, -14, -11, -6], [-13, -9, -6, -1]]}
def pad(t0, t1, mood):
    out = np.zeros(int((t1 - t0) * SR)); cl = 4.0 if mood not in ('tense',) else 2.5; tl = np.arange(len(out)) / SR
    for ci in range(int((t1 - t0) / cl) + 1):
        a = int(ci * cl * SR); b = min(len(out), int((ci + 1) * cl * SR + 1.0 * SR))
        if a >= len(out): break
        x = tl[a:b] - ci * cl; e = np.minimum(1, x / 1.2) * np.minimum(1, np.maximum(0, (cl + 1.0 - x) / 1.2))
        for s in CH[mood][ci % len(CH[mood])]:
            fq = NOTE(s)
            for dt in (-0.12, 0.12): out[a:b] += 0.035 * e * (np.sin(2 * np.pi * fq * (1 + dt / 100) * x) + 0.3 * np.sin(4 * np.pi * fq * x))
    if mood == 'tense': out *= 0.7 + 0.3 * np.sin(2 * np.pi * 3.0 * tl); out += 0.05 * np.sin(2 * np.pi * NOTE(-36) * tl)
    if mood == 'eerie': out += 0.02 * np.sin(2 * np.pi * NOTE(15) * tl) * (0.5 + 0.5 * np.sin(2 * np.pi * 0.25 * tl))
    if mood in ('light', 'warm', 'soft'):   # 피아노 같은 짧은 음(아르페지오)
        step = 0.3 if mood == 'light' else 0.6
        for k in range(int((t1 - t0) / step)):
            ch = CH[mood][int(k * step / cl) % len(CH[mood])]; s = ch[k % 4] + 12; a = int(k * step * SR); N = min(int(1.4 * SR), len(out) - a)
            if N <= 0: break
            x = np.arange(N) / SR; out[a:a + N] += (0.05 if mood == 'light' else 0.035) * np.sin(2 * np.pi * NOTE(s) * x) * np.exp(-x * 3.2)
    return out
mus = np.zeros(n); tot = m['title']
mood = MOOD[V]
mus[:int(tot * SR)] += pad(0, tot, 'night')[:int(tot * SR)] * np.linspace(0, 1, int(tot * SR))
for si, (ti, t0, d) in enumerate(scenes):
    a = int(t0 * SR); x = pad(t0, t0 + d + 1.0, mood[si]); e = env_ad(len(x), 0.8, 1.0); b = min(n, a + len(x)); mus[a:b] += (x * e)[:b - a]
# 목소리
vox = np.zeros(n)
for (t0, t1, k, w) in m['vox']:
    v, sr = sf.read(sorted(glob.glob(f'{S}/v{V}/l{k:02d}_*.wav'))[0])
    if v.ndim > 1: v = v.mean(1)
    v = np.interp(np.arange(int(len(v) * SR / sr)) * sr / SR, np.arange(len(v)), v)
    a = int(t0 * SR); b = min(n, a + len(v)); vox[a:b] += v[:b - a] / (np.abs(v).max() + 1e-9) * 0.8
# 말할 때 반주 낮추기
spk = np.zeros(n)
for (t0, t1, k, w) in m['vox']: spk[int(t0 * SR):int(t1 * SR)] = 1
spk = np.clip(lpf(spk, 4800) * 1.4, 0, 1); mus *= 1 - 0.45 * spk
# 효과음
fx = np.zeros(n)
def put(t, x, g=1.0):
    a = int(t * SR); b = min(n, a + len(x)); fx[a:b] += g * x[:b - a]
def noise(d): return rng.standard_normal(int(d * SR))
for (sc, bi, off, kind) in SFX[V]:
    s = seg.get((sc, bi))
    if not s: continue
    t0 = s['t0'] + off; x = None
    if kind == 'snap': N = int(0.05 * SR); x = noise(0.05) * np.exp(-np.arange(N) / SR * 90) * 0.6
    elif kind == 'dust': N = int(1.6 * SR); x = (lpf(noise(1.6), 8) - lpf(noise(1.6), 60)) * np.sin(np.linspace(0, np.pi, N)) * 0.5
    elif kind == 'boom': N = int(1.4 * SR); xx = np.arange(N) / SR; x = 0.7 * np.sin(2 * np.pi * (40 + 30 * np.exp(-xx * 6)) * xx) * np.exp(-xx * 2.5)
    elif kind == 'fire': N = int(1.8 * SR); xx = np.arange(N) / SR; x = lpf(noise(1.8), 20) * np.minimum(1, xx / 0.15) * np.exp(-np.maximum(0, xx - 0.9) * 4) * 1.6
    elif kind == 'jump': N = int(0.25 * SR); xx = np.arange(N) / SR; x = 0.5 * np.sin(2 * np.pi * 70 * xx) * np.exp(-xx * 18); put(t0 + 0.68, x); x = None
    elif kind == 'rumble':
        d = s['t1'] - s['t0']; dd = [q for q in scenes if q[1] <= s['t0'] + 1e-6][-1][2]; N = int(dd * SR); xx = np.arange(N) / SR
        x = lpf(noise(dd), 400) * 1.6 * (0.6 + 0.4 * np.sin(2 * np.pi * 0.35 * xx)) * np.minimum(1, xx / 1.0) * np.minimum(1, (dd - xx) / 1.0)
    elif kind == 'shimmer':
        N = int(5.0 * SR); xx = np.arange(N) / SR; x = sum(np.sin(2 * np.pi * NOTE(s_) * xx) for s_ in (15, 19, 22, 27)) * 0.02 * np.minimum(1, xx / 2) * np.minimum(1, (5 - xx) / 1)
    elif kind == 'chime':
        N = int(3.0 * SR); xx = np.arange(N) / SR; x = np.zeros(N)
        for j, s_ in enumerate((12, 16, 19, 24, 28)):
            a = int(j * 0.35 * SR); x[a:] += 0.07 * np.sin(2 * np.pi * NOTE(s_) * xx[:N - a]) * np.exp(-xx[:N - a] * 1.5)
    elif kind == 'door': N = int(1.2 * SR); xx = np.arange(N) / SR; x = 0.15 * np.sin(2 * np.pi * (180 + 60 * np.sin(xx * 9)) * xx) * np.exp(-xx * 2) + lpf(noise(1.2), 30) * 0.4 * np.exp(-xx * 3)
    elif kind == 'shutter':
        N = int(0.12 * SR); x = noise(0.12) * np.exp(-np.arange(N) / SR * 60) * 0.5; x[int(0.06 * SR):] += noise(0.06) * np.exp(-np.arange(N - int(0.06 * SR)) / SR * 70) * 0.4
    elif kind == 'ember': N = int(4.0 * SR); xx = np.arange(N) / SR; x = lpf(noise(4.0), 6) * 0.25 * np.minimum(1, xx / 1) * np.minimum(1, (4 - xx) / 1)
    if x is not None: put(t0, x)
a = mus * 0.9 + vox + fx * 0.8
for s in segs:
    if s['black']:
        i0, i1 = int(s['t0'] * SR), int(s['t1'] * SR); r = np.linspace(1, 0.15, i1 - i0); a[i0:i1] *= r
end = int(DUR * SR); a = a[:end]; a[-int(1.5 * SR):] *= np.linspace(1, 0, int(1.5 * SR))
vp = np.percentile(np.abs(vox[np.abs(vox) > 1e-4]), 99.5) if (np.abs(vox) > 1e-4).any() else 1.0
a = np.tanh(a / vp * 0.8) * 0.95   # 목소리 기준으로 맞추고 넘치는 효과음은 부드럽게 눌러 줌
sf.write(OUT + '.wav', a.astype(np.float32), SR)
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', tmp, '-i', OUT + '.wav', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', OUT], check=True)
os.remove(tmp); os.remove(OUT + '.wav'); print(OUT, round(DUR, 2))
