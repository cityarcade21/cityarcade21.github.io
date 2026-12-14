# 롱폼 릴스 오프닝(2026-12-14 단셀10): 도시 사진 3장(tools/shots/city_air_shots.js로 찍은 tsq·cc·tower) 천천히 다가가기 + 합성 도시 소리(차 웅웅·지나가는 차·먼 경적). python3 tools/video/city_opening.py <사진폴더> <저장.mp4>
import sys, subprocess, numpy as np, soundfile as sf
from PIL import Image
D, OUT = sys.argv[1], sys.argv[2]; FPS = 24; SR = 44100
shots = [('tsq', 2.2, 1.0, 1.10), ('cc', 2.2, 1.0, 1.08), ('tower', 2.0, 1.0, 1.10)]
import os
if os.environ.get('SHOTS'): shots = [s_ for s_ in shots if s_[0] in os.environ['SHOTS'].split(',')]   # 예: SHOTS=cc,tower(단셀10 사용자: 타임스퀘어 뺌)
p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1080x1920', '-r', str(FPS), '-i', '-',
                      '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', OUT + '.v.mp4'], stdin=subprocess.PIPE)
for n, d, z0, z1 in shots:
    im = Image.open(f'{D}/{n}.png').convert('RGB').resize((2160, 3840), Image.LANCZOS); N = int(round(d * FPS))
    for f in range(N):
        u = f / max(1, N - 1); u = u * u * (3 - 2 * u); z = z0 + (z1 - z0) * u
        w, h = int(2160 / z), int(3840 / z); x, y = (2160 - w) // 2, (3840 - h) // 2
        p.stdin.write(im.crop((x, y, x + w, y + h)).resize((1080, 1920), Image.BILINEAR).tobytes())
p.stdin.close(); p.wait()
T = sum(s[1] for s in shots); n = int(T * SR); t = np.arange(n) / SR; rng = np.random.default_rng(3)
def lp(x, k):
    c = np.cumsum(np.concatenate([[0], x])); y = (c[k:] - c[:-k]) / k; return np.concatenate([y, np.full(len(x) - len(y), y[-1])])
rum = lp(lp(rng.standard_normal(n), 300), 300); rum /= np.abs(rum).max(); a = rum * 0.35   # 도시 웅웅
hiss = lp(rng.standard_normal(n), 6); hiss /= np.abs(hiss).max(); a += hiss * 0.04
for c0, dur, g in [(0.3, 2.0, 0.5), (2.1, 1.8, 0.4), (3.9, 2.2, 0.55)]:   # 지나가는 차(가까워졌다 멀어지는 바람 소리)
    i0, m = int(c0 * SR), int(dur * SR); m = min(m, n - i0); env = np.sin(np.linspace(0, np.pi, m)) ** 2
    nz = lp(rng.standard_normal(m), 25); nz /= np.abs(nz).max(); a[i0:i0 + m] += nz * env * g
for c0, dur, f1, f2, g in [(1.2, 0.45, 392, 466, 0.10), (4.6, 0.3, 349, 415, 0.07), (5.2, 0.5, 330, 392, 0.06)]:   # 먼 경적(두 음 네모파를 부드럽게)
    i0, m = int(c0 * SR), int(dur * SR); tt = np.arange(m) / SR
    s = np.sign(np.sin(2 * np.pi * f1 * tt)) + np.sign(np.sin(2 * np.pi * f2 * tt)); s = lp(s, 8)
    env = np.minimum(1, np.minimum(tt / 0.03, (dur - tt) / 0.08)); a[i0:i0 + m] += s * env * g
a[:int(0.4 * SR)] *= np.linspace(0, 1, int(0.4 * SR)); a[-int(0.5 * SR):] *= np.linspace(1, 0.35, int(0.5 * SR))
a = np.tanh(a * 1.2) * 0.5; sf.write(OUT + '.wav', np.stack([a, a], 1).astype(np.float32), SR)
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', OUT + '.v.mp4', '-i', OUT + '.wav', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', OUT], check=True)
print(OUT, T)
