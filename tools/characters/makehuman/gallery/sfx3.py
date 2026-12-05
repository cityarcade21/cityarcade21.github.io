# 복싱 효과음·배경음 3판 (2026-12-05, 사용자: 다른 소리로). 펀치 3종(영화풍 묵직 / 샌드백 퍽 / 아케이드 타격) × 음악 3종(로파이 / 긴장 저음 / 신스웨이브). numpy+scipy.
import os
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve
SR = 44100
def bp(x, lo, hi, o=2): return sosfilt(butter(o, [lo, hi], 'band', fs=SR, output='sos'), x)
def lp(x, f, o=2): return sosfilt(butter(o, f, 'low', fs=SR, output='sos'), x)
def hp(x, f, o=2): return sosfilt(butter(o, f, 'high', fs=SR, output='sos'), x)
def T(n): return np.arange(n) / SR
def rev(x, rt, wet, seed=1):
    r = np.random.default_rng(seed); n = int(SR * rt * 1.4); ir = r.standard_normal(n) * np.exp(-T(n) * 6.9 / rt); ir = lp(ir, 4500)
    ir[:int(SR * .01)] *= np.linspace(0, 1, int(SR * .01)); ir /= np.abs(ir).sum() ** .5 * 6
    return x * (1 - wet) + fftconvolve(x, ir)[:len(x)] * wet * 4
def delay(x, t, fb, mix):
    d = int(t * SR); y = x.copy()
    for k in range(1, 5):
        if k * d < len(x): y[k * d:] += x[:len(x) - k * d] * (fb ** k)
    return x * (1 - mix) + y * mix
def sweep(f0, f1, n, k):
    t = T(n); f = f1 + (f0 - f1) * np.exp(-t * k); return np.sin(2 * np.pi * np.cumsum(f) / SR)
def norm(x, a=.85): return x / max(1e-9, np.abs(x).max()) * a
def punch(style, kind='cross', seed=0, n=int(SR * .9), pre=int(SR * .2)):
    r = np.random.default_rng(seed); w = {'jab': .6, 'cross': .9, 'hook': .95, 'body': 1.0, 'big': 1.4}[kind]
    t = T(n)
    if style == 'cinema':   # 영화풍: 깊은 저음 쿵 + 둔한 살 소리 + 긴 잔향
        y = sweep(110, 34, n, 9) * np.exp(-t * 5) * 1.3 + lp(r.standard_normal(n), 900) * np.exp(-t * 28) * .9 + bp(r.standard_normal(n), 2000, 7000) * np.exp(-t * 90) * .25
        y = np.tanh(y * 1.6 * w); y = rev(y, .9, .3, seed + 1)
    elif style == 'bag':    # 샌드백 퍽: 마른 중저음 퍽 + 가죽 털썩, 잔향 거의 없음
        y = sweep(190, 70, n, 38) * np.exp(-t * 22) * 1.0 + bp(r.standard_normal(n), 250, 1400) * np.exp(-t * 34) * 1.1 + hp(r.standard_normal(n), 3000) * np.exp(-t * 160) * .3
        y = np.tanh(y * 1.5 * w); y = rev(y, .12, .1, seed + 2)
    elif style == 'smack':  # 살 맞는 소리(2026-12-05 사용자: 맞는 소리 추천): 짧고 선명한 '탁' + 얕은 저음 '툭', 잔향 거의 없음. 얼굴 타격용
        y = bp(r.standard_normal(n), 700, 3800) * np.exp(-t * 70) * 1.2 + sweep(170, 75, n, 45) * np.exp(-t * 30) * 0.9 + lp(r.standard_normal(n), 500) * np.exp(-t * 40) * .5
        y = np.tanh(y * 1.7 * w); y = rev(y, .1, .06, seed + 4)
    elif style == 'thud':   # 몸통 맞는 소리: 낮고 둔한 '퍽', 숨이 빠지는 듯한 짧은 중음
        y = sweep(120, 48, n, 30) * np.exp(-t * 16) * 1.3 + lp(r.standard_normal(n), 650) * np.exp(-t * 26) * 1.0 + bp(r.standard_normal(n), 900, 2200) * np.exp(-t * 60) * .25
        y = np.tanh(y * 1.6 * w); y = rev(y, .15, .08, seed + 5)
    else:                   # 아케이드: 딱 튀는 하이트 톤 + 노이즈 + 짧은 하강음 (게임 타격감)
        y = sweep(900, 140, n, 30) * np.exp(-t * 20) * .7 + np.sign(np.sin(2 * np.pi * 110 * t)) * np.exp(-t * 25) * .3 + bp(r.standard_normal(n), 800, 6000) * np.exp(-t * 55) * .8
        y = np.tanh(y * 1.8 * w); y = rev(y, .2, .08, seed + 3)
    air = bp(r.standard_normal(pre), 1200, 5500) * np.linspace(0, 1, pre) ** 2.5 * .3 * w    # 휘익 (임팩트 직전)
    if os.environ.get('NOAIR') == '1': air = air * 0   # 바람 소리 빼기(2026-12-05 사용자 요청)
    out = np.zeros(n + pre); out[pre:] += y; out[:pre] += air; return norm(out, .9)
def rhodes(f, dur, vel=1.0):
    n = int(SR * dur); t = T(n); y = (np.sin(2 * np.pi * f * t) + .35 * np.sin(4 * np.pi * f * t) * np.exp(-t * 7) + .12 * np.sin(6 * np.pi * f * t) * np.exp(-t * 11)) * np.exp(-t * 1.6)
    y *= (1 + .12 * np.sin(2 * np.pi * 5 * t)); y *= np.minimum(t / .006, 1); return y * vel
def music(style, dur=6.0, seed=4):
    r = np.random.default_rng(seed); n = int(SR * dur); y = np.zeros(n)
    def put(x, tm, g=1.0):
        i = int(tm * SR)
        if 0 <= i < n: j = min(n, i + len(x)); y[i:j] += x[:j - i] * g
    if style == 'lofi':     # 80BPM 로파이: 로즈 코드 + 부드러운 킥·스네어·하이햇
        beat = 60 / 80; ch = [[220, 261.63, 329.63, 392], [174.61, 220, 261.63, 329.63], [261.63, 329.63, 392, 493.88], [196, 246.94, 293.66, 329.63]]
        for i, c in enumerate(ch * 3):
            for f in c: put(rhodes(f, beat * 2.2), i * beat * 2 + r.uniform(0, .02), .16)
        for b in range(int(dur / beat) + 1):
            tm = b * beat
            if b % 2 == 0: put(sweep(120, 45, int(SR * .3), 14) * np.exp(-T(int(SR * .3)) * 9), tm, .55)
            else: put(bp(r.standard_normal(int(SR * .2)), 300, 4000) * np.exp(-T(int(SR * .2)) * 20), tm, .35)
            for h in (0, .5):
                put(hp(r.standard_normal(int(SR * .05)), 6000) * np.exp(-T(int(SR * .05)) * 90), tm + h * beat, .08)
        y = lp(y, 5000); y = rev(y, 1.0, .18, 7)
    elif style == 'tense':  # 긴장 저음: 낮은 드론 + 심장 박동 + 높은 떨림
        t = T(n); y += (np.sin(2 * np.pi * 55 * t) + .5 * np.sin(2 * np.pi * 82.4 * t) + .25 * np.sin(2 * np.pi * 110 * t + 1)) * (.5 + .1 * np.sin(2 * np.pi * .3 * t)) * .5
        for b in np.arange(0, dur, .9):
            for o, g in ((0, 1.0), (.2, .7)):
                x = sweep(95, 42, int(SR * .22), 20) * np.exp(-T(int(SR * .22)) * 14); put(x, b + o, .55 * g)
        y += (np.sin(2 * np.pi * 880 * t) + np.sin(2 * np.pi * 1318 * t) * .6) * .015 * (1 + np.sin(2 * np.pi * 6 * t)) * np.minimum(t / 2, 1)
        y = rev(lp(y, 3000), 1.4, .2, 8)
    else:                   # 신스웨이브: 100BPM 16분 아르페지오 + 에코 + 저음
        beat = 60 / 100; ch = [[220, 261.63, 329.63], [174.61, 220, 261.63], [261.63, 329.63, 392], [196, 246.94, 293.66]]
        for i in range(int(dur / (beat / 4)) + 1):
            c = ch[(i // 16) % 4]; f = c[[0, 1, 2, 1][i % 4]] * 2; tm = i * beat / 4; nn = int(SR * .14); tt = T(nn)
            x = np.sign(np.sin(2 * np.pi * f * tt)) * np.exp(-tt * 14) * np.minimum(tt / .003, 1); put(lp(x, 3200), tm, .12)
        for i in range(int(dur / beat) + 1):
            f = ch[(i // 4) % 4][0] / 2; nn = int(SR * beat * .9); tt = T(nn); put(np.sin(2 * np.pi * f * tt) * np.exp(-tt * 3) * np.minimum(tt / .01, 1), i * beat, .35)
        y = delay(y, beat * .75, .5, .35); y = rev(y, .8, .15, 9)
    y[:int(SR * .3)] *= np.linspace(0, 1, int(SR * .3)); y[-int(SR * 1.0):] *= np.linspace(1, 0, int(SR * 1.0)); return norm(y, .8)
def mix6(hits, style_p, style_m, dur=6.0):
    import os; n = int(SR * dur); m = music(style_m, dur) * .55; kinds = os.environ.get('KINDS', 'jab,cross,hook,body,jab,cross,big').split(',')   # KINDS·DUR: 6초가 아닌 장면용(2026-12-05)
    for k, ((hf, amp), kd) in enumerate(zip(hits, kinds)):
        sp_ = style_p if style_p != 'real' else ('thud' if kd == 'body' else 'smack')   # real: 얼굴은 smack, 몸통은 thud
        s = punch(sp_, kd, seed=k); i = int(((hf + 2) / 30 - .2) * SR); j = min(n, i + len(s)); m[i:j] += s[:j - i] * (.5 + .45 * min(amp, 10) / 10 * 1.2)
    return norm(np.tanh(m * 1.1), .92)
if __name__ == '__main__':
    import sys, wave, os
    def save(p, y):
        w = wave.open(p, 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(y, -1, 1) * 32767).astype('<i2').tobytes()); w.close()
    hits = [(int(l.split('\t')[0]), float(l.split('\t')[2])) for l in open(sys.argv[1]) if l.strip()]
    for name, sp, sm in (('A_cinema_tense', 'cinema', 'tense'), ('B_bag_lofi', 'bag', 'lofi'), ('C_arcade_synth', 'arcade', 'synth'), ('D_real_tense', 'real', 'tense')):
        save(f'{sys.argv[2]}/mix_{name}.wav', mix6(hits, sp, sm, float(os.environ.get('DUR', '6'))))
    print('ok')
