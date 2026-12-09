# 승무원 유니폼 게임(카지노·운전게임)용 마무리(2026-12-08 K 의상 16): game_outfit.py 출력을 그림 한 장(1024 jpg)으로 합친 uv, heel·noBase, 색 3벌 그림
# python3 game_kal.py game_outfit출력.json room1009/outfits chars/kay/outfits [NOHEEL=1: 하이힐 빼고 게임 몸 운동화(운전게임용)]
#  그림 자리: 왼위 재킷 · 오른위 셔츠 · 왼아래 치마 · 오른아래 4칸(위왼 스카프, 위오른 하이힐, 아래왼 핀, 아래오른 배지)
import json, sys, os
from PIL import Image
src, R, G = sys.argv[1:4]; NOHEEL = os.environ.get('NOHEEL') == '1'
O = json.load(open(src))
q = {'jacket': (0, .5, .5), 'sshirt': (.5, .5, .5), 'skirt': (0, 0, .5), 'scarf': (.5, .25, .25), 'pin': (.5, 0, .25), 'badge': (.75, 0, .25)}   # 하이힐은 따로 그림(kal_heels*.jpg, 색 무작위 — list.json heels)
O['meshes'] = [m for m in O['meshes'] if not (NOHEEL and m['name'] == 'heels')]
for m in O['meshes']:
    n = m['name']
    if n in q:
        ox, oy, s = q[n]; e = 2 / 1024   # 칸 가장자리 번짐 막기
        m['uv'] = [[round(min(max(u, e / s), 1 - e / s) * s + ox, 4), round(min(max(v, e / s), 1 - e / s) * s + oy, 4)] for u, v in m['uv']]
    m.pop('tex', None)
    if n == 'heels': m['tex'] = 'kal_heels.jpg'   # 하이힐 조각만 자기 그림(게임이 list.json heels 중 하나로 바꿈)
if not NOHEEL: O['heel'] = {'foot': 40, 'lift': 0.083}; O['noBase'] = ['shoes']
out = os.environ.get('OUT', 'kal.json')
json.dump(O, open(G + '/' + out, 'w'), separators=(',', ':'))
V = [('01', 'kal_scarf.jpg', 'kal_heels.jpg'), ('02', 'kal_scarf_02.jpg', 'kal_heels_black.jpg'), ('03', 'kal_scarf_03.jpg', 'kal_heels_nude.jpg')]
for i, sc, hl in V:
    A = Image.new('RGB', (1024, 1024), (40, 40, 40)); L = lambda f, s: Image.open(R + '/' + f).convert('RGB').resize((s, s), Image.LANCZOS)
    jk = L('kal_jacket_%s.jpg' % i, 512)
    if i == '01': jk = Image.eval(jk, lambda c: int(c * float(os.environ.get('JK01', 0.8))))   # 청자: 게임 조명이 밝아 하늘색처럼 보여 진하게(2026-12-08 사용자 4번)
    A.paste(jk, (0, 0)); A.paste(L('sshirt_01.jpg', 512), (512, 0)); A.paste(L('kal_skirt_%s.jpg' % i, 512), (0, 512))
    A.paste(L(sc, 256), (512, 512)); A.paste(L(hl, 256), (768, 512)); A.paste(L('kal_pin.jpg', 256), (512, 768)); A.paste(L('kal_badge.jpg', 256), (768, 768))
    A.save(G + '/kal_%s.jpg' % i, quality=88)
print('ok', out, round(os.path.getsize(G + '/' + out) / 1e6, 2), 'MB')
