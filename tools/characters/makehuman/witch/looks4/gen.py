# 가슴 5종(중세 드레스처럼 코르셋으로 모아 올린 가슴골). python3 looks4/gen.py → looks4/bustA~E.json. 바탕 witch.json
# c = 큰 컵 비율(지금 0.35), f = 단단함(모아 올린 모양은 높게), dist = 가운데로 모으기, up = 위로 올리기, vert = 윗가슴 부피
import json, os, copy
H = os.path.dirname(os.path.abspath(__file__)); base = json.load(open(H + '/../witch.json'))
V = {'A': (0.55, 0.7, 0.5, 0.6, 0.4), 'B': (0.7, 0.75, 0.65, 0.7, 0.55), 'C': (0.82, 0.8, 0.8, 0.8, 0.7),
     'D': (0.92, 0.85, 0.9, 0.9, 0.85), 'E': (1.0, 0.9, 1.0, 1.0, 1.0)}
# 코르셋 윗선은 가슴 꼭대기 바로 위(CTOP=5.0, make 때 환경변수로)
for k, (c, f, dist, up, vert) in V.items():
    d = copy.deepcopy(base); t = d['targets']
    for x in [x for x in t if x.startswith('breast/')]: t.pop(x)
    for w, ww in (('averageweight', 0.8), ('minweight', 0.2)):
        t[f'breast/female-young-averagemuscle-{w}-maxcup-averagefirmness'] = ww * c * (1 - f)
        t[f'breast/female-young-averagemuscle-{w}-maxcup-maxfirmness'] = ww * c * f
        t[f'breast/female-young-averagemuscle-{w}-averagecup-maxfirmness'] = ww * (1 - c) * f   # 남은 몫도 단단하게
    t['breast/breast-dist-decr'] = dist; t['breast/breast-trans-up'] = up; t['breast/breast-volume-vert-up'] = vert
    json.dump(d, open(f'{H}/bust{k}.json', 'w'), indent=1)
print(' '.join(V))
