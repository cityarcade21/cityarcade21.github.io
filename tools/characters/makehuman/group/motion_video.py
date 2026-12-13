# 1화 깨어남 움직이는 영상(2026-12-13 극장3, 사용자 선택: 케이 B·베스 C·세리나 A·일어서기 A). motion_ep1.py 키·시각표(SEG)를 그대로 쓰고 컷마다 카메라를 고른다
# 1) EXPO=1 python3 motion_video.py <makehuman> <S>/vs.json search   → group.js(VW 270 VH 480, 앞 8장 키 버림) 로그 → 컷마다 노출·얼굴 표(<out>.idx.json 순서)
# 2) python3 motion_video.py <makehuman> <S>/vr.json render <pick.json> [fps=24]   → group.js(VW 1080 VH 1920) → ffmpeg + snd_ep1.py 소리
# 노출 점검: 2)를 EXPO=1, VW 540 VH 960으로 한 번 더 찍어 모든 프레임 expo.py
import json, os, sys, math
G = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, G)
import motion_ep1 as M
T = 14.5
# 컷: (시작, 끝, 사람 또는 'W'(넓게), 카메라 후보)
WV = [([0.1, 1.9, 3.6], [0.05, 0.7, -0.2], 50), ([0.1, 2.6, 3.2], [0.05, 0.5, -0.3], 50), ([-1.9, 1.6, 2.9], [0.0, 0.7, -0.2], 50), ([1.9, 1.6, 2.9], [0.0, 0.7, -0.2], 50), ([0.1, 1.3, 3.8], [0.05, 0.8, -0.2], 48)]
CUTS = [(0.0, 2.0, 'W'), (2.0, 3.0, 0), (3.0, 4.0, 0), (4.0, 4.8, 1), (4.8, 5.5, 1), (5.5, 6.1, 0), (6.1, 6.6, 2), (6.6, 7.6, 1), (7.6, 8.6, 2), (8.6, 9.5, 'W'), (9.5, 10.5, 2), (10.5, 11.3, 0), (11.3, 12.0, 1), (12.0, 12.7, 0), (12.7, T, 'W')]
def vf(f): return round(2 * math.degrees(math.atan(math.tan(math.radians(f / 2)) * (405 / 525) / (1080 / 1920))), 1)   # 확인 사진 화각 → 세로 9:16
HEAD = [[round(1.0 * math.sin(math.radians(a)), 2), 0.05, round(1.0 * math.cos(math.radians(a)), 2)] for a in range(0, 360, 45)]   # 얼굴·어깨 가까이(몸 아래는 화면 밖)
def cams(c):   # 넓게(WV) + 세 사람 얼굴 가까이 / 그 사람 둘레(CAMO) + 얼굴 가까이
    hd = lambda i: [M.aim(i, o, vf(30), 0, 'head') for o in HEAD]
    return ([M.wide(*w[:2], vf(w[2])) for w in WV] + hd(0) + hd(1) + hd(2)) if c == 'W' else ([M.aim(c, off, vf(46)) for off in M.CAMO[c]] + hd(c))
def samples(t0, t1): n = max(3, int((t1 - t0) / 0.167)); return [t0 + (t1 - t0) * k / n for k in range(n + 1) if t0 + (t1 - t0) * k / n < T]
def pick(tab):   # tab: {"컷": [[카메라, 최대 노출, 평균 점수], ..]}
    out = {}
    for k, v in tab.items():
        w = CUTS[int(k)][2]; nb = len(WV) if w == 'W' else len(M.CAMO[w])   # 앞 nb개는 몸 전체가 보이는 카메라(얼굴 가까이보다 +0.3)
        mn = min(x[1] for x in v); ok = [x for x in v if x[1] <= mn]; out[k] = max(ok, key=lambda x: x[2] + (0.3 if x[0] < nb else 0) - 0.001 * x[0])[0]
    return out
def score(x): return x[3] + 0.6 * x[5] - 0.8 * max(0, x[4] - 0.45) - (0.6 if x[2] < 0.3 else 0)   # [카메라, 노출, blk, face, 높이각, 머리끝] (motion_ep1.pick과 같은 셈)
if __name__ == '__main__':
    MH, out, mode = sys.argv[1], sys.argv[2], sys.argv[3]
    fr, idx = [], []
    if mode == 'search':
        for n, (t0, t1, who) in enumerate(CUTS):
            for c, cj in enumerate(cams(who)):
                for t in samples(t0, t1): fr.append(M.frame(t, cj)); idx.append([n, c, t])
    else:
        pk = json.load(open(sys.argv[4])); fps = int(sys.argv[5]) if len(sys.argv) > 5 else 24
        for f in range(int(T * fps)):
            t = f / fps; n = [k for k, c in enumerate(CUTS) if c[0] <= t][-1]; t0, t1, who = CUTS[n]
            if who == 'W' and pk[str(n)] < len(WV):
                c, tg, fv = WV[pk[str(n)]]; u = (t - t0) / (t1 - t0); c = [a + (b - a) * 0.06 * u for a, b in zip(c, tg)]
                cj = M.wide(c, tg, vf(fv))
            else: cj = cams(who)[pk[str(n)]]
            fr.append(M.frame(t, cj)); idx.append([n, pk[str(n)], t])
    json.dump(idx, open(out + '.idx.json', 'w'))
    print(*M.build(MH, out, fr))
