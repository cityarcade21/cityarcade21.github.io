# 1화 깨어남 움직이는 영상 소리 합성(2026-12-13 극장3. 극장1 snd.py가 스크래치에서 사라져 다시 만듦)
# python3 snd_ep1.py <out.wav> [길이=14.5]  — numpy만: 방 울림 잡음, 55Hz 낮은 드론, 물방울, 깨어날 때 심장, 컷 넘김 바람, 무릎·발 디딤, 끝 낮은 쿵
import sys, numpy as np, soundfile as sf
sys.path.insert(0, __import__('os').path.dirname(__file__))
import importlib, os
_cm = importlib.import_module(os.environ.get('CUTMOD', 'motion_video')); CUTS = _cm.CUTS; SND = getattr(_cm, 'SND', {})   # CUTMOD=motion_sitvideo(극장4)
R = 48000; L = float(sys.argv[2]) if len(sys.argv) > 2 else 14.5; N = int(R * L); t = np.arange(N) / R
rng = np.random.default_rng(7)
def env(a, d, n): x = np.arange(n) / R; return np.minimum(1, x / max(a, 1e-4)) * np.exp(-x / d)
def put(out, s, at, g=1.0, pan=0.0):
    i = int(at * R); n = min(len(s), N - i)
    if n <= 0: return
    out[i:i + n, 0] += s[:n] * g * (1 - pan) ; out[i:i + n, 1] += s[:n] * g * (1 + pan)
def lp(x, k):   # 간단한 저역 통과(이동 평균 여러 번)
    for _ in range(3): x = np.convolve(x, np.ones(k) / k, 'same')
    return x
o = np.zeros((N, 2))
room = lp(rng.standard_normal(N), 60); room /= np.abs(room).max(); o += 0.035 * room[:, None]
o += (0.05 * np.sin(2 * np.pi * 55 * t) + 0.025 * np.sin(2 * np.pi * 82.5 * t + 1)) [:, None] * (0.6 + 0.4 * np.sin(2 * np.pi * 0.11 * t))[:, None]
def drip(f):
    n = int(0.25 * R); x = np.arange(n) / R; fr = f * (1 + 1.5 * np.exp(-x / 0.01))
    return np.sin(2 * np.pi * np.cumsum(fr) / R) * env(0.001, 0.04, n)
for at in SND.get('DRIPS', [0.7, 2.9, 5.2, 7.9, 9.3, 13.6]): put(o, drip(rng.uniform(1300, 2100)), at, 0.12, rng.uniform(-0.6, 0.6))
def beat():
    n = int(0.35 * R); x = np.arange(n) / R; return np.sin(2 * np.pi * 48 * x) * env(0.004, 0.07, n)
b, b1 = SND.get('BEAT', (2.0, 6.2)); b00 = b
while b < b1:   # 케이가 깨어나는 동안 심장 소리, 점점 빨라짐
    put(o, beat(), b, 0.5); put(o, beat(), b + 0.22, 0.32); b += 0.95 - 0.06 * (b - b00)
def whoosh(n=int(0.45 * R)):
    w = lp(rng.standard_normal(n), 12); w /= np.abs(w).max(); x = np.arange(n) / n; return w * np.sin(np.pi * x) ** 2
for c in CUTS[1:]: put(o, whoosh(), c[0] - 0.2, 0.07, rng.uniform(-0.4, 0.4))
def thud(f=70, d=0.12, n=int(0.5 * R)):
    x = np.arange(n) / R; return (np.sin(2 * np.pi * f * x * (1 - 0.3 * x)) + 0.3 * lp(rng.standard_normal(n), 30)) * env(0.002, d, n)
for at, g in SND.get('THUDS', [(3.4, 0.25), (5.0, 0.2), (6.6, 0.2), (11.2, 0.3), (11.3, 0.3), (11.5, 0.3), (12.3, 0.2), (12.4, 0.2), (12.6, 0.2)]): put(o, thud(), at, g)   # 엎드려 짚기·무릎 꿇기·일어서 디딤
put(o, thud(42, 0.5, int(1.5 * R)), SND.get('STAND', 12.7), 0.6)   # 셋 다 섬
fade = np.minimum(1, np.minimum(t / 0.6, (L - t) / 0.8))[:, None]; o *= fade
o /= max(1e-6, np.abs(o).max()) / 0.8
sf.write(sys.argv[1], o.astype(np.float32), R)
