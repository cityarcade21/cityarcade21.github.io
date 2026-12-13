# 1화 시작 영상(극장4, 사용자 "이 흐름으로 소리 넣은 영상"): motion_sit.py(앉아 졺 A → 깸 → prep → tuck → 한 무릎 → 섬) 키·시각표 그대로, 컷마다 넓은 카메라 하나
# 1) EXPO=1 python3 motion_sitvideo.py <makehuman> <S>/vs.json search  → group.js(VW 1080 VH 1920, 앞 키 버림) → 컷마다 최대 노출 0인 카메라(CAMS 앞 순서 우선)
# 2) python3 motion_sitvideo.py <makehuman> <S>/vr.json render <pick.json> [fps=24] → group.js → CUTMOD=motion_sitvideo python3 snd_ep1.py <S>/a.wav 10 → ffmpeg
import json, os, sys
G = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, G)
import motion_sit as MS
M = MS.M
T = 10.0
CUTS = [(0.0, 2.0, 'W'), (2.0, 3.6, 'W'), (3.6, 5.4, 'W'), (5.4, 5.9, 'W'), (5.9, 6.3, 'W'), (6.3, 7.2, 'W'), (7.2, 7.9, 'W'), (7.9, 8.6, 'W'), (8.6, T, 'W')]   # 졺·케이 깸 / 베스 깸 / 세리나 깸 / 무릎 세움·발뒤꿈치 / 한 무릎→섬 / 섬
CAMS = [117, 116, 118, 119, 0, 8, 15, 98, 1, 4, 22]
SND = dict(THUDS=[(6.85, 0.2), (7.05, 0.2), (7.15, 0.2), (7.25, 0.25), (7.35, 0.25), (7.55, 0.25), (8.3, 0.2), (8.4, 0.2), (8.6, 0.2)], STAND=8.75, BEAT=(1.6, 5.0), DRIPS=[0.7, 2.9, 5.2, 7.9, 9.3])
import math
HEAD = [[round(1.0 * math.sin(math.radians(a)), 2), 0.05, round(1.0 * math.cos(math.radians(a)), 2)] for a in range(0, 360, 45)]   # 얼굴·어깨 가까이(motion_video.py와 같음)
def vf(f): return round(2 * math.degrees(math.atan(math.tan(math.radians(f / 2)) * (405 / 525) / (1080 / 1920))), 1)
def cam(c, t, t0, t1):
    if c >= 1000: return M.aim((c - 1000) // 10, HEAD[c % 10], vf(30), 0, 'head')   # 1000+10×사람+방향: 얼굴 가까이
    cc, tg, fv = MS.WV[c]
    if t1 > 8.5 and t > 8.0: tg = [tg[0], 0.5 + 0.5 * min(1, (t - 8.0) / 0.6), tg[2]]   # 일어서면 목표를 올림
    u = (t - t0) / (t1 - t0); cc = [a + (b - a) * 0.05 * u for a, b in zip(cc, tg)]   # 천천히 다가감
    return M.wide(cc, tg, fv)
if __name__ == '__main__':
    MH, out, mode = sys.argv[1], sys.argv[2], sys.argv[3]
    fr, idx = [], []
    if mode == 'search':
        for n, (t0, t1, _) in enumerate(CUTS):
            k = max(3, int((t1 - t0) / float(os.environ.get('STEP', 0.167))))   # STEP=0.0417: 24fps 모두
            if os.environ.get('CUTS_ONLY') and n not in eval(os.environ['CUTS_ONLY']): continue
            for c in eval(os.environ.get('VCAMS', 'CAMS')):
                for j in range(k + 1):
                    t = min(t0 + (t1 - t0) * j / k, T - 0.01); fr.append(M.frame(t, cam(c, t, t0, t1))); idx.append([n, c, t])
    else:
        pk = json.load(open(sys.argv[4])); fps = int(sys.argv[5]) if len(sys.argv) > 5 else 24
        for f in range(int(T * fps)):
            t = f / fps; n = [k for k, c in enumerate(CUTS) if c[0] <= t][-1]; t0, t1, _ = CUTS[n]
            fr.append(M.frame(t, cam(pk[str(n)], t, t0, t1))); idx.append([n, pk[str(n)], t])
    json.dump(idx, open(out + '.idx.json', 'w')); print(*M.build(MH, out, fr))
