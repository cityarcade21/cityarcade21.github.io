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
# 2026-12-13 단셀7(사용자: "전체적으로 너무 우울함, 중간에 안 나와도 됨, 춤은 신나는 걸로"): None = 반주 없음, 'dance' = 신나는 춤 음악
MOOD['10'] = ['light', None, 'soft', None, None, 'dance', 'light', 'light', 'warm', None, 'tense', None, 'eerie', 'tense', 'warm', 'warm', 'warm', 'warm', 'dance', 'soft', None]
SFX['10'] = [(1, 3, 0.55, 'snap'), (1, 3, 0.7, 'dust'), (1, 5, 0.0, 'boom'), (3, 3, 0.35, 'fire'), (3, 6, 0.25, 'fire'), (3, 6, 1.55, 'fire'),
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
    if t < m['title'] or os.environ.get('NOFADE') == '1': return 1.0   # NOFADE=1: 장면 사이 검은 페이드 끔(릴스 한 씬, 단셀10)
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
import subdraw   # 자막 규칙(스킬 subtitle-rules): 이름 빼기, 한 줄이면 안 나눔, 문장 끝·쉼표에서 나눠 목소리에 맞춤, 목소리 나올 때만
SUBS = subdraw.build(m['subs'], m['vox'], 40 if os.environ.get('REELS') else 55)   # 릴스는 폭이 좁아 40자에서 나눔(단셀10)
def subat(t):
    for (t0, t1, en, ko) in SUBS:
        if t0 <= t < t1: return en, ko
    return None
def title_img(t):
    rl = bool(os.environ.get('REELS')); W_, Y_ = (1080, 900) if rl else (1920, 470)   # 릴스면 세로 제목(2026-12-14 단셀10)
    im = Image.new('RGB', (1080, 1920) if rl else (1920, 1080), 'black'); d = ImageDraw.Draw(im)
    a = min(1, t / 0.8, (m['title'] - t) / 0.6); c = int(235 * max(0, a))
    d.text((W_ // 2, Y_), 'The Concrete Room', font=font(EF, 84 if rl else 92), fill=(c, c, c), anchor='mm')
    d.text((W_ // 2, Y_ + 110), '콘크리트 방', font=font(KF, 44), fill=(int(c * 0.85),) * 3, anchor='mm')
    return im
_f0 = sorted(glob.glob(f'{S}/mo{V}/fr/f_*.png'))
FH = Image.open(_f0[0]).size[1] if _f0 else 880   # 프레임 높이 880(아래 검은 칸) 또는 1080(전체 그림 + 반투명 자막)
def bezel(pic):
    bg = Image.new('RGB', (1920, FH), (14, 14, 18)); w, h = 1560, int(715 * FH / 880); x, y = (1920 - w) // 2, (FH - h) // 2
    d = ImageDraw.Draw(bg); d.rounded_rectangle((x - 26, y - 26, x + w + 26, y + h + 26), 46, fill=(30, 30, 34), outline=(70, 70, 76), width=3)
    bg.paste(pic.resize((w, h)), (x, y)); d.ellipse((x + w + 6, y + h // 2 - 7, x + w + 20, y + h // 2 + 7), fill=(12, 12, 14)); return bg
tmp = OUT + '.v.mp4'
REELS = os.environ.get('REELS')   # A 가로 그림 가운데+흐린 배경 | B 세로로 꽉 채워 자르기 | C 1.6배 키워 가운데+흐린 배경
def reels(pic, mode):
    from PIL import ImageFilter
    W_, H_ = 1080, 1920
    def fill(im):
        k = H_ / im.height; z = im.resize((int(im.width * k), H_)); x = (z.width - W_) // 2; return z.crop((x, 0, x + W_, H_))
    if mode == 'V' or pic.size == (W_, H_): return pic   # V: 처음부터 세로로 찍은 프레임(단셀10, REELK)
    if mode == 'B': return fill(pic)
    bg = fill(pic.resize((480, 270))).filter(ImageFilter.GaussianBlur(40)); bg = ImageEnhance.Brightness(bg).enhance(float(os.environ.get('REELBG', '0.3')))   # 흐린 배경 더 흐리고 어둡게(단셀10)
    if mode == 'A': fg = pic.resize((W_, W_ * pic.height // pic.width))
    else: z = pic.resize((int(pic.width * 1.6 * W_ / 1920), int(pic.height * 1.6 * W_ / 1920))); x = (z.width - W_) // 2; fg = z.crop((x, 0, x + W_, z.height))
    bg.paste(fg, (0, (H_ - fg.height) // 2 - 60)); return bg
_RY = {}
def reels_y(im, sb):   # 자막이 얼굴·가슴(살색) 위에 얹히지 않는 자리(CLAUDE.md 자막 규칙). 조각마다 처음 프레임에서 정해 끝까지 씀
    sb = tuple(sb); import subsafe; a = np.asarray(im); m = subsafe.skin(a); dd = ImageDraw.Draw(im)
    tw = max(dd.textlength(sb[0] or '', font=ImageFont.truetype(EF, 38)), dd.textlength(sb[1] or '', font=ImageFont.truetype(KF, 38))) + 80
    x1, x2 = max(0, int(540 - tw / 2)), min(1080, int(540 + tw / 2)); best = None
    if sb in _RY and m[_RY[sb] - 130:_RY[sb], x1:x2].mean() < 0.05: return _RY[sb]   # 컷이 바뀌어 살 위에 얹히면 다시 고름
    for bt in (1480, 1580, 1680, 1780, 1380, 520, 620, 420):
        v = m[bt - 130:bt, x1:x2].mean()
        if v < 0.02: best = bt; break
        if best is None or v < best[1]: best = (bt, v)
    _RY[sb] = best if isinstance(best, int) else best[0]; return _RY[sb]
p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1080x1920' if REELS else '1920x1080', '-r', str(FPS), '-i', '-',
                      '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', tmp], stdin=subprocess.PIPE)
last = None
CLIP = os.environ.get('CLIP')   # 구간만 영상으로(예: CLIP=117.05,136.4 초)
C0, C1 = (int(float(x) * FPS) for x in CLIP.split(',')) if CLIP else (0, NF)
AO = os.environ.get('AUDIOONLY') == '1'   # 소리만 mp3로(반주 미리 듣기)
for f in (range(0) if AO else range(C0, C1)):
    t = f / FPS
    if t < m['title']: p.stdin.write(title_img(t).tobytes()); continue
    fp = f'{S}/mo{V}/fr/f_%05d.png' % f
    if os.path.exists(fp): pic = Image.open(fp).convert('RGB'); last = pic
    else: pic = last if last is not None else Image.new('RGB', (1920, FH))
    if pic.size != (1920, FH) and REELS != 'V': pic = pic.resize((1920, FH))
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
    im = Image.new('RGB', (1920, 1080), 'black'); im.paste(pic, (0, 0)) if REELS != 'V' else None; d = ImageDraw.Draw(im)
    sb = subat(t)
    if REELS:   # 릴스 세로 1080×1920(2026-12-14 단셀8): 그림을 세로 화면에 놓고 자막은 아래 안전 영역 위에
        im = reels(pic, REELS)
        if sb and REELS == 'V' and os.environ.get('REELSUBY') != 'auto': subdraw.draw(im, sb[0], sb[1], EF, KF, sz=38, bottom=1530, cx=475, maxw=820)   # 릴스 글자 안전 영역 하단 고정(y≤1550, x 60~890, 2026-12-14 단셀10 사용자 선택)
        elif sb: subdraw.draw(im, sb[0], sb[1], EF, KF, sz=38, bottom=int(os.environ['REELSUBY']) if os.environ.get('REELSUBY', 'auto') != 'auto' else ({'top': 520, 'low': 1880}.get(s.get('subpos')) or (520 if s.get('aim') else 1560)) if REELS == 'V' else reels_y(im, sb))   # V: 가까운 컷은 머리 위, 넓은 컷은 바닥 위
        p.stdin.write(im.tobytes()); continue
    if sb and FH == 1080: subdraw.draw(im, sb[0], sb[1], EF, KF)   # 그림 위 반투명(50%) 상자
    elif sb:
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
import lf_music   # 반주(2026-12-13 단셀7: 장면마다 다른 진행·악기 층·잔향, 예전 4화음 되풀이를 바꿈)
mood = MOOD[V]
mus = lf_music.score(scenes, mood, m['title'], n, SR)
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
a = mus * (0.0 if os.environ.get('NOMUSIC') == '1' else 0.9) + vox + fx * 0.8   # NOMUSIC=1 배경음악 끔(단셀10)
for s in segs:
    if s['black']:
        i0, i1 = int(s['t0'] * SR), int(s['t1'] * SR); r = np.linspace(1, 0.15, i1 - i0); a[i0:i1] *= r
end = int(DUR * SR); a = a[:end]; a[-int(1.5 * SR):] *= np.linspace(1, 0, int(1.5 * SR))
if CLIP:   # 구간 소리만, 앞뒤 0.3초 페이드
    a = a[int(C0 / FPS * SR):int(C1 / FPS * SR)].copy(); k_ = int(0.3 * SR); a[:k_] *= np.linspace(0, 1, k_); a[-k_:] *= np.linspace(1, 0, k_)
vp = np.percentile(np.abs(vox[np.abs(vox) > 1e-4]), 99.5) if (np.abs(vox) > 1e-4).any() else 1.0
a = np.tanh(a / vp * 0.8) * 0.95   # 목소리 기준으로 맞추고 넘치는 효과음은 부드럽게 눌러 줌
sf.write(OUT + '.wav', a.astype(np.float32), SR)
if AO: subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', OUT + '.wav', '-b:a', '160k', OUT], check=True)
else: subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', tmp, '-i', OUT + '.wav', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', OUT], check=True)
if os.path.exists(tmp): os.remove(tmp)
os.remove(OUT + '.wav'); print(OUT, round(DUR, 2))
