# 뉴욕 장면 릴스 합성(2026-12-09 PO7). drone_frames.js로 찍은 장면 폴더(s1~s5)를 1080x1920 30fps로 키워
# 색보정·빛 번짐·가장자리 어둡게·필름 알갱이·젖은 바닥 반사(비 장면)·제목·끝 문구를 입힌다.
# 쓰기: python3 tools/video/reel_post.py <장면폴더 위치> sheet <저장.jpg>   (장면 미리보기, 안전 영역 표시)
# 2026-12-09 v2 값: 4번 강은 DETAIL 없이 실루엣, 5번 드론은 DETAIL=1 WIN=.3 WINC=#ffc98a. 장면별 카메라 값은 docs/HANDOFF.md PO7 절
#       python3 tools/video/reel_post.py <장면폴더 위치> video <저장.mp4>   (소리 포함 영상)
# 스샷과 영상이 같도록 render_frame(t) 하나로 둘 다 만든다(쇼츠·릴스 스킬 E3).
import sys, os, json, subprocess, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 30
SRC = sys.argv[1]
FB = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
def font(sz): return ImageFont.truetype(FB, sz, index=1)

# 장면: (폴더, 시작초, 길이초, 색보정 종류). 컷은 1초 박자 단위
SCENES = [("s1", 0, 2, "neon"), ("s2", 2, 1, "day"), ("s3", 3, 1, "dusk"), ("s4", 4, 1, "rain"), ("s5", 5, 3, "night")]
TOTAL = 8.0
GRADE = {  # 그림자 색, 밝은 곳 색, 채도, 대비
    "neon": ((0.02, 0.05, 0.10), (1.06, 1.0, 0.95), 1.18, 1.12),
    "day": ((0.03, 0.05, 0.07), (1.06, 1.02, 0.94), 1.10, 1.08),
    "dusk": ((0.05, 0.03, 0.09), (1.10, 1.0, 0.90), 1.15, 1.10),
    "rain": ((0.00, 0.05, 0.09), (1.04, 1.0, 0.96), 1.10, 1.12),
    "night": ((0.01, 0.03, 0.10), (1.08, 1.0, 0.92), 1.15, 1.10),
    "photo": ((0.01, 0.015, 0.02), (1.04, 1.01, 0.97), 0.92, 1.04),  # 휴대폰 사진처럼: 채도 낮춤, 대비 약하게
}
_cache = {}
def scene_at(t):
    for name, s, d, g in SCENES:
        if s <= t < s + d or (name == "s5" and t >= s): return name, t - s, d, g
def src_frame(name, lt, d):
    files = sorted(f for f in os.listdir(f"{SRC}/{name}") if f.endswith(".jpg"))
    i = min(len(files) - 1, int(round(lt * FPS)))
    k = (name, i)
    if k not in _cache:
        if len(_cache) > 8: _cache.clear()
        _cache[k] = (np.asarray(Image.open(f"{SRC}/{name}/{files[i]}").convert("RGB").resize((W, H), Image.LANCZOS), np.float32) / 255,
                     json.load(open(f"{SRC}/{name}/hz.json"))[i] if os.path.exists(f"{SRC}/{name}/hz.json") else 0.5)
    return _cache[k]

def blur(a, r):  # 작게 줄여 흐리고 다시 키워 빠르게
    h, w = a.shape[:2]; s = 4
    im = Image.fromarray(np.clip(a * 255, 0, 255).astype(np.uint8)).resize((w // s, h // s), Image.BILINEAR)
    im = im.filter(ImageFilter.GaussianBlur(r / s)).resize((w, h), Image.BILINEAR)
    return np.asarray(im, np.float32) / 255

YY, XX = np.mgrid[0:H, 0:W].astype(np.float32)
VIG = 1 - 0.38 * np.clip(((XX - W / 2) / (W * .62)) ** 2 + ((YY - H / 2) / (H * .62)) ** 2, 0, 1.4) ** 1.4

def wet(a, hz):  # 비 장면: 지평선 아래 바닥에 위쪽 불빛을 거꾸로 비춘다
    hy = int(hz * H); out = a.copy()
    if hy >= H - 2: return out
    ys = np.arange(hy, H); src = np.clip(2 * hy - ys, 0, H - 1)
    refl = a[src]
    bright = np.clip((refl.max(axis=2, keepdims=True) - .35) / .65, 0, 1) ** 1.2 * refl
    bright = np.asarray(Image.fromarray((np.clip(bright, 0, 1) * 255).astype(np.uint8)).filter(ImageFilter.BoxBlur(3)).resize((W, 1 + (H - hy) // 10)).resize((W, H - hy), Image.BICUBIC), np.float32) / 255  # 세로로 늘어진 번짐
    dst = out[hy:]
    lum = dst.mean(axis=2, keepdims=True)
    k = (.4 + .6 * (1 - np.clip(lum * 1.8, 0, 1)) ** 2) * np.linspace(1.0, .5, H - hy)[:, None, None]
    out[hy:] = 1 - (1 - dst) * (1 - bright * k)
    return out

def grade(a, g, fi):
    sh, hi, sat, con = GRADE[g]
    lum = a.mean(axis=2, keepdims=True)
    a = a + np.array(sh) * (1 - lum) ** 2 * 1.2           # 그림자에 색
    a = a * (1 + (np.array(hi) - 1) * lum)                 # 밝은 곳에 색
    a = (a - .5) * con + .5                                # 대비
    a = lum + (a - lum) * sat                              # 채도
    ph = g == "photo"
    b = blur(np.clip((a - .62) / .38, 0, 1) ** 1.5 * a, 46) # 빛 번짐
    a = 1 - (1 - np.clip(a, 0, 1)) * (1 - b * (.3 if ph else .75))
    a = a * (1 - (1 - VIG[..., None]) * (.35 if ph else 1))
    rng = np.random.default_rng(fi)
    a = a + rng.normal(0, .012 if ph else .028, (H // 2, W // 2, 1)).repeat(2, 0).repeat(2, 1)  # 필름 알갱이
    return np.clip(a, 0, 1)

def text_c(d, y, s, f, fill=(255, 255, 255, 255), shadow=True, sp=0):
    w = d.textlength(s, font=f) + sp * (len(s) - 1); x = W / 2 - w / 2
    for ch in s:
        if shadow: d.text((x + 4, y + 5), ch, font=f, fill=(0, 0, 0, int(fill[3] * .6)))
        d.text((x, y), ch, font=f, fill=fill); x += d.textlength(ch, font=f) + sp

def ease(x): x = min(1, max(0, x)); return 1 - (1 - x) ** 3

def render_frame(t):
    fi = int(round(t * FPS))
    name, lt, d, g = scene_at(t)
    a, hz = src_frame(name, lt, d)
    if g == "rain": a = wet(a, hz)
    a = grade(a, g, fi)
    if t >= 6.0: a = a * (1 - .45 * ease((t - 6) / .5))  # 끝 문구 뒤 어둡게
    im = Image.fromarray((a * 255).astype(np.uint8)).convert("RGBA")
    ov = Image.new("RGBA", (W, H)); dd = ImageDraw.Draw(ov)
    if t < 1.6:  # 제목: 0~1.6초(타임스스퀘어 위)
        k = ease(t / .35); al = int(255 * k * (1 if t < 1.3 else max(0, (1.6 - t) / .3)))
        f = font(int(118 - 18 * k)); text_c(dd, 820 + (1 - k) * 40, "NEW YORK", f, (255, 255, 255, al), sp=6)
        text_c(dd, 960 + (1 - k) * 40, "CITY", font(int(150 - 22 * k)), (255, 214, 64, al), sp=14)
    if t >= 6.0:  # 끝 문구
        k1, k2 = ease((t - 6.05) / .4), ease((t - 6.5) / .4)
        text_c(dd, 700 + (1 - k1) * 50, "이 거리를", font(104), (255, 255, 255, int(255 * k1)))
        text_c(dd, 830 + (1 - k1) * 50, "직접 달려 보세요", font(104), (255, 255, 255, int(255 * k1)))
        if k2 > 0:
            f = font(52); s = "cityarcade21.github.io"; w = dd.textlength(s, font=f)
            y = 1035 + (1 - k2) * 30
            dd.rounded_rectangle([W / 2 - w / 2 - 34, y - 14, W / 2 + w / 2 + 34, y + 76], 44, fill=(255, 205, 40, int(240 * k2)))
            text_c(dd, y - 2, s, f, (20, 18, 30, int(255 * k2)), shadow=False)
    im.alpha_composite(ov)
    return im.convert("RGB")

def guide(im):  # 안전 영역 표시(미리보기 전용, 영상에는 안 넣음)
    o = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(o)
    d.rectangle([0, 0, W, 340], fill=(230, 40, 40, 90)); d.rectangle([0, 1550, W, H], fill=(230, 40, 40, 90))
    d.rectangle([890, 1000, W, 1550], fill=(240, 150, 40, 90)); d.rectangle([0, 340, 60, 1550], fill=(240, 150, 40, 60))
    d.line([(60, 340), (1020, 340), (1020, 1000), (890, 1000), (890, 1550), (60, 1550), (60, 340)], fill=(40, 230, 120, 255), width=5)
    r = im.convert("RGBA"); r.alpha_composite(o); return r.convert("RGB")

def sheet(out):
    picks = [(0.55, "0.5초 타임스스퀘어+제목"), (1.7, "1.7초 타임스스퀘어"), (2.5, "2초 낮 고층(올려다봄)"), (3.5, "3초 이스트강 노을"),
             (4.5, "4초 비 오는 렉싱턴가"), (5.5, "5초 드론 밤"), (6.3, "6.3초 끝 문구 등장"), (7.9, "8초 끝(첫 장면으로)")]
    tw, th = 360, 640; c = Image.new("RGB", (tw * 4 + 50, (th + 70) * 2 + 20), (18, 18, 24)); d = ImageDraw.Draw(c)
    for i, (t, lab) in enumerate(picks):
        x, y = 10 + (i % 4) * (tw + 10), 10 + (i // 4) * (th + 70)
        c.paste(guide(render_frame(t)).resize((tw, th), Image.LANCZOS), (x, y))
        d.text((x + 4, y + th + 10), f"{i + 1}  {lab}", font=font(26), fill=(235, 235, 240))
    c.save(out, quality=88)

def audio(path):  # 숫자로 직접 만든 소리(음악 없음, 음악은 앱에서)
    sr = 44100; n = int(sr * TOTAL); t = np.arange(n) / sr; rng = np.random.default_rng(7)
    def shaped(lo, hi, slope=0.0):
        x = rng.normal(size=n); X = np.fft.rfft(x); f = np.fft.rfftfreq(n, 1 / sr)
        m = ((f > lo) & (f < hi)) / np.maximum(f, 20) ** slope; y = np.fft.irfft(X * m, n); return y / np.abs(y).max()
    def env(a, b, fade=.08):
        e = np.clip((t - a) / fade, 0, 1) * np.clip((b - t) / fade, 0, 1); return e
    city = shaped(60, 2500, .8); crowd = shaped(300, 3000, .3); wind = shaped(30, 400, 1.0); rain = shaped(2000, 12000, 0)
    out = city * .10
    out += crowd * (.07 + .03 * np.sin(t * 7)) * env(0, 2)
    for h0 in (0.55, 1.25):  # 택시 경적 두 번
        k = (t > h0) & (t < h0 + .17); out += k * .09 * np.sign(np.sin(2 * np.pi * 415 * t)) * .5 + k * .09 * np.sign(np.sin(2 * np.pi * 523 * t)) * .5
    out += wind * .10 * env(3, 4) + wind * (.06 + .10 * np.clip((t - 5) / 3, 0, 1)) * env(5, 8.2)
    out += rain * .16 * env(4, 5, .03)
    out += shaped(25, 120, 1.2) * .25 * env(4.2, 5, .3)  # 먼 천둥
    for c in (2, 3, 4, 5):  # 컷마다 휙
        k = np.clip(1 - np.abs(t - c + .06) / .16, 0, 1) ** 2; out += shaped(500, 6000, .2) * k * .14
    for fq, a0 in ((880, .07), (1320, .05)):  # 끝 문구 종소리
        k = t > 6.0; out += k * a0 * np.sin(2 * np.pi * fq * t) * np.exp(-np.maximum(t - 6.0, 0) * 2.2)
    out *= np.clip(t / .05, 0, 1) * np.clip((TOTAL - t) / .25, 0, 1)
    out = np.tanh(out * 1.6) * .8
    st = np.stack([out, np.roll(out, 90)], 1)
    with wave.open(path, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes((st * 32000).astype(np.int16).tobytes())

def video(out):
    tmp = out + ".tmp.mp4"; wav = out + ".wav"
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
    for i in range(int(TOTAL * FPS)): p.stdin.write(render_frame(i / FPS).tobytes())
    p.stdin.close(); assert p.wait() == 0
    audio(wav)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", tmp, "-i", wav, "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", out], check=True)
    os.remove(tmp); os.remove(wav)

if __name__ == "__main__":
    {"sheet": sheet, "video": video}[sys.argv[2]](sys.argv[3])
