# 덩치 큰 남자 설정(build.py용). python3 man_cfg.py A|B|C 옷이름
import json, sys
V, SUIT = sys.argv[1], sys.argv[2]
M = 'macrodetails/'
BODY = {'A': {'maxmuscle-averageweight': 0.6, 'maxmuscle-maxweight': 0.4},     # 근육질
        'B': {'maxmuscle-maxweight': 0.75, 'averagemuscle-maxweight': 0.25},   # 근육 + 살집(레슬러형)
        'C': {'averagemuscle-maxweight': 0.7, 'maxmuscle-maxweight': 0.3}}[V]  # 살집 많은 거구
t = {M + 'universal-male-young-' + k: w for k, w in BODY.items()}
t[M + 'caucasian-male-young'] = 1.0
k0 = max(BODY, key=BODY.get)
t[M + 'height/male-young-' + ('maxmuscle-maxweight' if 'maxweight' in k0 and 'maxmuscle' in k0 else 'maxmuscle-averageweight') + '-maxheight'] = 0.6
t.update({'head/head-square': 0.5, 'chin/chin-width-incr': 0.4, 'chin/chin-prominent-incr': 0.3, 'neck/measure-neck-circ-incr': 0.5})
parts = [dict(name='eyes', dir='eyes/high-poly', tex='eye_m.png', alpha=True, order=1), dict(name='brows', dir='eyebrows/eyebrow001', tex='brow_m.png', alpha=True, order=2),
         dict(name='tee', dir='clothes/' + SUIT, tex='suit_m.png', no_delete=True), dict(name='shoes', dir='clothes/shoes03', tex='shoes_m.png'),
         dict(name='hair', dir='hair/short02', tex='hair_m.png', alpha=True, order=3), dict(name='teeth', dir='teeth/teeth_base', tex='teeth.jpg', order=0), dict(name='tongue', dir='tongue/tongue01', tex='tongue.jpg', order=0)]
print(json.dumps(dict(targets=t, parts=parts)))
