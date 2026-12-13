# 1화 시작 영상(극장4, 사용자 "이 흐름으로 소리 넣은 영상"): motion_sit.py(앉아 졺 A → 깸 → prep → tuck → 한 무릎 → 섬) 키·시각표 그대로, 컷마다 넓은 카메라 하나
# 1) EXPO=1 python3 motion_sitvideo.py <makehuman> <S>/vs.json search  → group.js(VW 1080 VH 1920, 앞 키 버림) → 컷마다 최대 노출 0인 카메라(CAMS 앞 순서 우선)
# 2) python3 motion_sitvideo.py <makehuman> <S>/vr.json render <pick.json> [fps=24] → group.js → CUTMOD=motion_sitvideo python3 snd_ep1.py <S>/a.wav 10 → ffmpeg
import json, os, sys
G = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, G)
import motion_sit as MS
M = MS.M
T = 10.0
CUTS0 = [(0.0, 2.0, 'W'), (2.0, 3.6, 'W'), (3.6, 5.4, 'W'), (5.4, 5.9, 'W'), (5.9, 6.3, 'W'), (6.3, 7.2, 'W'), (7.2, 7.9, 'W'), (7.9, 8.6, 'W'), (8.6, T, 'W')]   # 졺·케이 깸 / 베스 깸 / 세리나 깸 / 무릎 세움·발뒤꿈치 / 한 무릎→섬 / 섬
CAMS = [117, 116, 118, 119, 0, 8, 15, 98, 1, 4, 22]
SND0 = dict(THUDS=[(6.85, 0.2), (7.05, 0.2), (7.15, 0.2), (7.25, 0.25), (7.35, 0.25), (7.55, 0.25), (8.3, 0.2), (8.4, 0.2), (8.6, 0.2)], STAND=8.75, BEAT=(1.6, 5.0), DRIPS=[0.7, 2.9, 5.2, 7.9, 9.3])
# 극장5(사용자 "천천히 일어나는데 일어나기 시작할 때쯤 상체샷·근접샷으로 바꿨다가 다 일어나면 다시 풀샷"): 5.4초 뒤 시각을 SLOW배로 늘림
SLOW = float(os.environ.get('SLOW', 1.8)); RS = 5.4
def st(t): return t if t <= RS else round(RS + (t - RS) * SLOW, 3)
if SLOW != 1:
    M.SEG = {i: [(st(a), st(b), ka, kb, ld) for (a, b, ka, kb, ld) in sg] for i, sg in M.SEG.items()}
    SE = max(sg[-1][1] for sg in M.SEG.values())   # 셋 다 다 일어선 시각
    T = round(SE + 1.9, 2)
    # 상체 컷(2000+100×사람+10×방향+거리): 케이 → 베스 → 세리나 → 케이, 다 서면 풀샷
    CUTS = [(0.0, 2.0, 'W'), (2.0, 3.6, 'W'), (3.6, 5.4, 'W'), (5.4, 7.0, 'U'), (7.0, 8.4, 'U'), (8.4, 9.8, 'U'), (9.8, round(SE + 0.15, 2), 'U'), (round(SE + 0.15, 2), T, 'W')]
    SND = dict(THUDS=[(st(a), g) for a, g in SND0['THUDS']], STAND=st(SND0['STAND']), BEAT=SND0['BEAT'], DRIPS=[0.7, 2.9, 5.2, 7.9, 9.3, 11.6])
else: CUTS, SND = CUTS0, SND0
UCAMS = {3: 2000, 4: 2100, 5: 2200, 6: 2000}   # 상체 컷 사람
UB = [(0, 0), (30, 0), (-30, 0), (50, 0), (-50, 0)]   # 몸 방향 기준 각도
UD = [1.0, 1.25]
import math
HEAD = [[round(1.0 * math.sin(math.radians(a)), 2), 0.05, round(1.0 * math.cos(math.radians(a)), 2)] for a in range(0, 360, 45)]   # 얼굴·어깨 가까이(motion_video.py와 같음)
def vf(f): return round(2 * math.degrees(math.atan(math.tan(math.radians(f / 2)) * (405 / 525) / (1080 / 1920))), 1)
def cam(c, t, t0, t1):
    if c >= 2000:   # 상체: 가슴(spine_03)을 따라감 → 일어서는 동안 몸을 따라 올라감
        p, d, r = (c - 2000) // 100, (c // 10) % 10, c % 10; a = math.radians(UB[d][0])
        return M.aim(p, [round(UD[r] * math.sin(a), 2), 0.15, round(UD[r] * math.cos(a), 2)], vf(40), -0.05, 'spine_03')
    if c >= 1000: return M.aim((c - 1000) // 10, HEAD[c % 10], vf(30), 0, 'head')   # 1000+10×사람+방향: 얼굴 가까이
    cc, tg, fv = MS.WV[c]
    if SLOW != 1 and t0 > RS: tg = [tg[0], 1.0, tg[2]]   # 다 선 풀샷
    elif SLOW == 1 and t1 > 8.5 and t > 8.0: tg = [tg[0], 0.5 + 0.5 * min(1, (t - 8.0) / 0.6), tg[2]]   # 일어서면 목표를 올림
    u = (t - t0) / (t1 - t0); cc = [a + (b - a) * 0.05 * u for a, b in zip(cc, tg)]   # 천천히 다가감
    return M.wide(cc, tg, fv)
if __name__ == '__main__':
    MH, out, mode = sys.argv[1], sys.argv[2], sys.argv[3]
    fr, idx = [], []
    if mode == 'search':
        for n, (t0, t1, _) in enumerate(CUTS):
            k = max(3, int((t1 - t0) / float(os.environ.get('STEP', 0.167))))   # STEP=0.0417: 24fps 모두
            if os.environ.get('CUTS_ONLY') and n not in eval(os.environ['CUTS_ONLY']): continue
            cs = [UCAMS[n] + 10 * d + r for d in range(len(UB)) for r in range(len(UD))] + [1000 + (UCAMS[n] - 2000) // 10 + d for d in (0, 1, 7)] if CUTS[n][2] == 'U' else (CAMS if SLOW == 1 or n < 3 else [0, 128, 129, 130, 131, 132, 133, 134, 135, 117])
            for c in eval(os.environ['VCAMS']) if os.environ.get('VCAMS') else cs:
                for j in range(k + 1):
                    t = min(t0 + (t1 - t0) * j / k, T - 0.01); fr.append(M.frame(t, cam(c, t, t0, t1))); idx.append([n, c, t])
    else:
        pk = json.load(open(sys.argv[4])); fps = int(sys.argv[5]) if len(sys.argv) > 5 else 24
        for f in range(int(T * fps)):
            t = f / fps; n = [k for k, c in enumerate(CUTS) if c[0] <= t][-1]; t0, t1, _ = CUTS[n]
            fr.append(M.frame(t, cam(pk[str(n)], t, t0, t1))); idx.append([n, pk[str(n)], t])
    json.dump(idx, open(out + '.idx.json', 'w')); print(*M.build(MH, out, fr))
