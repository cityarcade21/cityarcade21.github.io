# 셀카 릴스 움직이는 판 마무리(2026-12-13 단셀3): 글자(얼굴·가슴 피함) + 소리(직접 합성 반주 + 목소리) → mp4
# python3 selfie_motion_sub.py <S> <A|B|C> <저장.mp4>   (프레임 <S>/mo<R>/fr, 시간표 <S>/m<R>.json = selfie_motion.py meta)
import sys, os, json, subprocess, glob, numpy as np, soundfile as sf
os.environ['S'] = sys.argv[1]
sys.argv_ = sys.argv; G = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, G)
src = open(G + '/selfie_reel.py').read(); exec(src[:src.index('def render(')])
S, R, OUT = sys.argv_[1], sys.argv_[2], sys.argv_[3]
m = json.load(open(f'{S}/m{R}.json')); fs = sorted(glob.glob(f'{S}/mo{R}/fr/f_*.png')); dur = len(fs) / 24
tmp = OUT + '.v.mp4'
p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', '24', '-i', '-',
                      '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', tmp], stdin=subprocess.PIPE)
for k, f in enumerate(fs):
    t = k / 24; img = Image.open(f).convert('RGB')
    if img.size != (W, H): img = img.resize((W, H))
    sg = [s for s in m['segs'] if s[0] <= t + 1e-6][-1]; si = m['segs'].index(sg)
    if sg[4]: img = caption(img, sg[4], (R, si), sub=sg[5])
    p.stdin.write(img.tobytes())
p.stdin.close(); p.wait()
a = music(dur, 0.2 if R != 'C' else 0.08); vd = f'{S}/v{R}'
for (t0, t1, n, w) in m['vox']:
    v, sr = sf.read(sorted(glob.glob(f'{vd}/l{n:02d}_*.wav'))[0])
    if sr != SR: v = np.interp(np.arange(int(len(v) * SR / sr)) * sr / SR, np.arange(len(v)), v)
    s0 = int(t0 * SR); e = min(len(a), s0 + len(v)); a[s0:e] += v[:e - s0] / (np.abs(v).max() + 1e-9) * 0.85
a = np.clip(a, -1, 1); sf.write(OUT + '.wav', a, SR)
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', tmp, '-i', OUT + '.wav', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '160k', '-shortest', OUT])
os.remove(tmp); os.remove(OUT + '.wav'); print(OUT, round(dur, 2))
