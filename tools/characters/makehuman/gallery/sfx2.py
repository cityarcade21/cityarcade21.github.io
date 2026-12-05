# 복싱 효과음·배경음 2판 (2026-12-05). 합성이지만 층을 쌓고 잔향을 넣음. numpy+scipy.
# python3 sfx2.py 출력폴더  → punch_jab/cross/hook/body.wav, music_calm.wav, mix_demo.wav
import sys, wave, numpy as np
from scipy.signal import butter, sosfilt, fftconvolve
SR = 44100; rng = np.random.default_rng(3)
def bp(x, lo, hi, o=2): return sosfilt(butter(o, [lo, hi], 'band', fs=SR, output='sos'), x)
def lpf(x, f, o=2): return sosfilt(butter(o, f, 'low', fs=SR, output='sos'), x)
def hpf(x, f, o=2): return sosfilt(butter(o, f, 'high', fs=SR, output='sos'), x)
def env(n, a, d): t = np.arange(n) / SR; return np.minimum(t / a, 1) * np.exp(-t / d)
def reverb(x, rt=0.6, wet=0.2, seed=5):
    r = np.random.default_rng(seed); n = int(SR * rt * 1.5); t = np.arange(n) / SR
    ir = r.standard_normal(n) * np.exp(-t * 6.9 / rt); ir = lpf(ir, 5000)
    ir[:int(SR * .012)] *= np.linspace(0, 1, int(SR * .012)); ir /= np.abs(ir).sum() ** .5 * 6
    y = fftconvolve(x, ir)[:len(x)]; return x * (1 - wet) + y * wet * 4
def punch(kind='cross', n=int(SR * .7)):
    # 층: 가죽 장갑 닿는 소리(짧은 딱) + 몸통 울림(저음 쿵) + 살 퍽(중저음 잡음) + 공기 소리
    p = {'jab': (95, .55, .9), 'cross': (70, .85, 1.0), 'hook': (78, .8, 1.0), 'body': (60, .9, 1.1), 'upper': (72, .8, 1.0)}[kind]
    f0, amp, ln = p; t = np.arange(n) / SR
    f = f0 * (1 + 1.3 * np.exp(-t * 40)); body = np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, .002, .09 * ln)
    flesh = bp(rng.standard_normal(n), 180, 900) * env(n, .001, .045 * ln) * 1.6
    click = hpf(rng.standard_normal(n), 2500) * env(n, .0003, .008) * .55
    leather = bp(rng.standard_normal(n), 900, 3200) * env(n, .0005, .03) * .8
    y = (body * 1.1 + flesh + click + leather) * amp
    air = int(SR * .22); a = bp(rng.standard_normal(air), 1500, 6000) * np.linspace(0, 1, air) ** 2.5 * .25 * amp  # 휘익 (임팩트 직전)
    out = np.zeros(n + air); out[air:] += y; out[:air] += a
    out = np.tanh(out * 1.3) / 1.3; out = reverb(out, .35, .12); return out / np.abs(out).max() * .85
def pad(freqs, dur, vol=1.0):
    n = int(SR * dur); t = np.arange(n) / SR; y = np.zeros(n)
    for f in freqs:
        for d in (-0.15, 0, 0.15):  # 살짝 어긋난 소리로 풍성하게
            ph = rng.uniform(0, 6.28); y += (np.sin(2 * np.pi * (f + d) * t + ph) + .25 * np.sin(4 * np.pi * (f + d) * t + ph)) * vol
    a = min(1.6, dur / 3); e = np.minimum(t / a, 1) * np.minimum((dur - t) / a, 1); return y * e / len(freqs) / 3
def pluck(f, dur=1.6):
    n = int(SR * dur); t = np.arange(n) / SR
    y = (np.sin(2 * np.pi * f * t) + .3 * np.sin(4 * np.pi * f * t) * np.exp(-t * 6) + .1 * np.sin(6 * np.pi * f * t) * np.exp(-t * 9)) * np.exp(-t * 2.2)
    y *= np.minimum(t / .004, 1); return y
def music(dur=24, bpm=68):
    n = int(SR * (dur + 3)); y = np.zeros(n); bar = 4 * 60 / bpm
    ch = [([220.0, 261.63, 329.63], 110.0), ([174.61, 220.0, 261.63], 87.31), ([261.63, 329.63, 392.0], 130.81), ([196.0, 246.94, 293.66], 98.0)]  # Am F C G
    for i in range(int(dur / bar) + 1):
        fr, bs = ch[i % 4]; s = int(i * bar * SR); seg = pad(fr + [bs], bar + 1.2, 1.0)
        y[s:s + len(seg)] += seg[:n - s] * .8
    notes = [[329.63, 392, 440, 392], [349.23, 440, 523.25, 440], [392, 523.25, 659.25, 523.25], [293.66, 392, 493.88, 392]]
    for i in range(int(dur / bar) + 1):
        for k, f in enumerate(notes[i % 4]):
            s = int((i * bar + k * bar / 4 + (0.02 if k % 2 else 0)) * SR)
            if s < n - SR * 2: pl = pluck(f * (2 if k == 3 else 1) / 1.0 / 2 * 2 / 2 if False else f); y[s:s + len(pl)] += pl * (.16 if k == 0 else .1)
    y = lpf(y, 3800); y = reverb(y, 1.8, .35, 9); y = y[:int(SR * dur)]; y[-int(SR * 2.5):] *= np.linspace(1, 0, int(SR * 2.5)); y[:int(SR * .8)] *= np.linspace(0, 1, int(SR * .8))
    return y / np.abs(y).max() * .7
def save(path, y):
    w = wave.open(path, 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(y, -1, 1) * 32767).astype('<i2').tobytes()); w.close()
if __name__ == '__main__':
    o = sys.argv[1]
    for k in ('jab', 'cross', 'hook', 'body'): save(f'{o}/punch_{k}.wav', punch(k))
    m = music(24); save(f'{o}/music_calm.wav', m)
    # 시연 믹스: 음악 위에 잽·크로스·훅·바디 순서로 (음악 -9dB, 타격 앞)
    mix = m * .45; 
    for t0, k in ((2.0, 'jab'), (2.45, 'cross'), (4.5, 'hook'), (5.0, 'jab'), (5.35, 'cross'), (7.0, 'body'), (7.5, 'hook')):
        s = punch(k); i = int((t0 - .22) * SR); mix[i:i + len(s)] += s * .85
    save(f'{o}/mix_demo.wav', mix[:int(SR * 12)] / max(1, np.abs(mix[:int(SR*12)]).max()) * .95)
