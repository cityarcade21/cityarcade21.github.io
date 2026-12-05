# 실제 녹음(CC0) 타격음으로 믹스 (2026-12-05 사용자: 실제 녹음 찾기, 바람 소리 없음). 음악은 sfx3.py의 합성 음악을 그대로 쓴다.
# python3 sfx4.py 폴더/hits.txt 출력.wav   환경변수 KINDS(펀치 종류, 쉼표), DUR(초), MUSIC(tense/lofi/synth/none), OFFS(장 번호:늦춤 장 수, 쉼표)
import os, sys, wave, subprocess, numpy as np
import sfx3
SR = sfx3.SR; D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sfx_cc0')
SET = dict(light=['hit14', 'hit18', 'hit23', 'hit30'], heavy=['hit31', 'hit13', 'qubodupPunch01', 'hit16', 'qubodupPunch05'], body=['hit22', 'hit28', 'qubodupPunch04', 'hit29', 'hit26'], big=['hit19'], bigl=['hit20'])
def load(n):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', os.path.join(D, n + '.flac'), '-f', 's16le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True).stdout
    x = np.frombuffer(raw, '<i2').astype(float) / 32768; a = np.abs(x); on = int(np.argmax(a > 0.1 * a.max())); x = x[max(0, on - int(SR * .004)):]   # 앞의 무음 자르기(타격 순간을 맨 앞으로)
    x = x / np.abs(x).max(); n2 = min(len(x), int(SR * .7)); x = x[:n2].copy(); x[-int(SR * .05):] *= np.linspace(1, 0, int(SR * .05)); return x
def mix(hits, kinds, dur, music):
    n = int(SR * dur); m = sfx3.music(music, dur) * .5 if music != 'none' else np.zeros(n); cnt = {}
    for (hf, amp), kd in zip(hits, kinds):
        g = 'big' if kd == 'big' else 'body' if kd == 'body' else 'light' if kd == 'jab' else 'heavy'
        k = cnt.get(g, 0); cnt[g] = k + 1; s = load(SET[g][k % len(SET[g])]) * (.55 + .4 * min(amp, 10) / 10)
        if g == 'big': l = load(SET['bigl'][0]); s = s[:min(len(s), len(l))] + .8 * l[:min(len(s), len(l))]
        i = int((hf + 2) / 30 * SR); j = min(n, i + len(s)); m[i:j] += s[:j - i]
    return sfx3.norm(np.tanh(m * 1.05), .92)
if __name__ == '__main__':
    hits = [(float(l.split('\t')[0]), float(l.split('\t')[2])) for l in open(sys.argv[1]) if l.strip()]
    y = mix(hits, os.environ['KINDS'].split(','), float(os.environ.get('DUR', '6')), os.environ.get('MUSIC', 'tense'))
    w = wave.open(sys.argv[2], 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(y, -1, 1) * 32767).astype('<i2').tobytes()); w.close(); print('ok')
