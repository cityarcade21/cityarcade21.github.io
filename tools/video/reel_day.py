# 뉴욕 낮 거리 6초 릴스(2026-12-09 PO7, 2안 6번가·42번가 횡단보도). 한 컷 + 가운데 문구.
# 찍기: SIM=30 CROWD=45 CARS=24 DETAIL=1 NOSC=1 NOVIS=1 SHAKE=.02 SKY=<낮 하늘> FN=300 FF=2200 FOV=68
#   node tools/video/drone_frames.js <폴더> 180 16 "[96,1.6,705,96,1.6,705,140,5.5,698,140,6,702]" 1080 1920
# 쓰기: python3 tools/video/reel_day.py <폴더> <저장.mp4>
import sys, os, subprocess, wave
import numpy as np
from PIL import Image, ImageDraw
DIR, OUT = sys.argv[1], sys.argv[2]
sys.argv = ["x", DIR, "sheet", "x"]
exec(open(os.path.join(os.path.dirname(__file__), "reel_post.py")).read().split("if __name__")[0])
TOTAL = 6.0
CAP = ["One day, you'll be", "crossing here."]
FILES = sorted(f for f in os.listdir(DIR) if f.endswith(".jpg"))

def flag(d, cx, y, al):
    w, h = 96, 58; x = cx - w // 2
    for i in range(7):
        d.rectangle([x, y + i * h / 7, x + w, y + i * h / 7 + h / 14], fill=(200, 30, 45, al))
        d.rectangle([x, y + i * h / 7 + h / 14, x + w, y + (i + 1) * h / 7], fill=(250, 250, 250, al))
    d.rectangle([x, y, x + w * .42, y + h * .54], fill=(30, 50, 120, al))

def frame(i):
    a = np.asarray(Image.open(f"{DIR}/{FILES[min(i, len(FILES) - 1)]}").convert("RGB").resize((W, H)), np.float32) / 255
    im = Image.fromarray((grade(a, "photo", i) * 255).astype(np.uint8)).convert("RGBA")
    ov = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(ov)
    t = i / FPS; al = int(255 * min(1, t / .3) * min(1, (TOTAL - t) / .3))  # 처음부터 보이고 끝에 살짝 사라짐
    flag(d, W // 2, 770, al)
    for j, s in enumerate(CAP): text_c(d, 860 + j * 84, s, font(66), (255, 255, 255, al))
    im.alpha_composite(ov); return im.convert("RGB")

def sound(path):  # 낮 거리 소리(직접 만든 소리, 음악 없음)
    sr = 44100; n = int(sr * TOTAL); t = np.arange(n) / sr; rng = np.random.default_rng(11)
    def shaped(lo, hi, slope=0.0):
        X = np.fft.rfft(rng.normal(size=n)); f = np.fft.rfftfreq(n, 1 / sr)
        y = np.fft.irfft(X * ((f > lo) & (f < hi)) / np.maximum(f, 20) ** slope, n); return y / np.abs(y).max()
    out = shaped(50, 2000, .9) * .16                                   # 도시 웅웅
    out += shaped(400, 3500, .3) * (.05 + .02 * np.sin(t * 5.3)) * 1.2  # 사람 웅성
    for c0, dur in ((1.1, 1.6), (3.6, 1.4)):                            # 차 지나가는 소리
        k = np.clip(1 - np.abs(t - c0) / (dur / 2), 0, 1) ** 2; out += shaped(80, 1500, .6) * k * .22
    for h0, f1, f2 in ((2.3, 392, 466), (4.9, 440, 523)):               # 먼 택시 경적
        k = ((t > h0) & (t < h0 + .22)) * np.clip((t - h0) / .02, 0, 1)
        out += k * .035 * (np.sign(np.sin(2 * np.pi * f1 * t)) + np.sign(np.sin(2 * np.pi * f2 * t)))
    for s0 in np.arange(.2, 6, .52):                                    # 발소리(가까운 행인)
        k = np.exp(-np.maximum(t - s0, 0) * 60) * (t >= s0); out += shaped(150, 900, .4) * k * .10
    out *= np.clip(t / .15, 0, 1) * np.clip((TOTAL - t) / .3, 0, 1)
    out = np.tanh(out * 1.5) * .8; st = np.stack([out, np.roll(out, 120)], 1)
    with wave.open(path, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes((st * 32000).astype(np.int16).tobytes())

tmp, wav = OUT + ".tmp.mp4", OUT + ".wav"
p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                      "-c:v", "libx264", "-preset", "slow", "-crf", "22", "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
for i in range(int(TOTAL * FPS)): p.stdin.write(frame(i).tobytes())
p.stdin.close(); assert p.wait() == 0
sound(wav)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", tmp, "-i", wav, "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", OUT], check=True)
os.remove(tmp); os.remove(wav)
