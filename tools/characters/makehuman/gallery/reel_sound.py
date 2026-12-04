# 복싱 릴스 소리 만들기 (2026-12-04): hits.txt의 임팩트 시점에 타격음, 직전에 바람 소리, 바닥에 약한 박자. numpy+wave만 쓴다.
# python3 reel_sound.py hits.txt 출력.wav [길이초=3]
import sys, wave, numpy as np
SR = 44100; hits = [(float(l.split('\t')[1][:-1]), float(l.split('\t')[2])) for l in open(sys.argv[1]) if l.strip()]
dur = float(sys.argv[3]) if len(sys.argv) > 3 else 3.0
rng = np.random.default_rng(7); n = int(SR * dur); y = np.zeros(n)
def add(t, s):
    i = int(t * SR)
    if i < 0: s = s[-i:]; i = 0
    j = min(n, i + len(s)); y[i:j] += s[:j - i]
def lp(x, a):
    o = np.zeros_like(x); p = 0
    for k, v in enumerate(x): p += a * (v - p); o[k] = p
    return o
t = np.arange(int(SR * .4)) / SR
for ht, amp in hits:
    # 바람: 점점 커졌다 끊기는 소음 (임팩트 0.18초 전부터)
    w = int(SR * .18); tt = np.arange(w) / w
    add(ht - .18, lp(rng.standard_normal(w), 0.25) * tt ** 2 * 0.5)
    # 타격: 낮은 쿵(120→50Hz) + 짧은 살 소리
    f = 50 + 70 * np.exp(-t * 25); th = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 14)
    sl = lp(rng.standard_normal(len(t)), 0.5) * np.exp(-t * 60) * 0.7
    add(ht, (th + sl) * (0.8 + 0.05 * amp))
# 바닥 박자: 120BPM 킥(0.5초마다 약하게), 8분 하이햇
for b in np.arange(0, dur, .5):
    add(b, np.sin(2 * np.pi * np.cumsum(45 + 60 * np.exp(-t[:int(SR * .2)] * 40)) / SR) * np.exp(-t[:int(SR * .2)] * 18) * 0.25)
for b in np.arange(.25, dur, .5):
    h = rng.standard_normal(int(SR * .05)); h = h - lp(h, 0.3); add(b, h * np.exp(-np.arange(len(h)) / SR * 70) * 0.12)
y[-int(SR * .15):] *= np.linspace(1, 0, int(SR * .15)); y = y / max(1e-9, np.abs(y).max()) * 0.9
w = wave.open(sys.argv[2], 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((y * 32767).astype('<i2').tobytes()); w.close()
