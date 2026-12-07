# 바니걸 게임(카지노)용 마무리(2026-12-07 K 의상 14): game_outfit.py 출력을 받아 그림 한 장(1024 RGBA png)으로 합친 uv, heel·noBase 넣기, 그림 2장 만들기
# python3 game_bunny.py game_outfit출력.json room1009/outfits chars/kay/outfits
#  그림 자리: 왼쪽 위 = 레오타드·귀 바깥(bunny_0N) · 오른쪽 위 = 망사(알파) · 왼쪽 아래 = 구두 · 오른쪽 아래 위 반 = 귀 안 분홍, 아래 반 = 커프스 흰색
import json, sys
from PIL import Image
src, R, G = sys.argv[1:4]
O = json.load(open(src))
q = {'bunny': (0, .5), 'ears': (0, .5), 'net': (.5, .5), 'heels': (0, 0)}
for m in O['meshes']:
    n = m['name']
    if n in q: o = q[n]; m['uv'] = [[round(u * .5 + o[0], 4), round(v * .5 + o[1], 4)] for u, v in m['uv']]
    elif n == 'earin': m['uv'] = [[0.75, 0.375]] * len(m['uv'])
    elif n == 'cuffs': m['uv'] = [[0.75, 0.125]] * len(m['uv'])
    if n != 'skin': m['tex'] = 'bunny_01.png'
O['heel'] = json.load(open(R + '/bunny.json')).get('heel'); O['noBase'] = ['shoes']   # 게임 몸 운동화 뺌(casino/kay.js noBase)
json.dump(O, open(G + '/bunny.json', 'w'), separators=(',', ':'))
import numpy as np   # 망사: 게임은 512칸이라 줄을 굵게 다시 그림(얇으면 멀리서 알파가 흐려져 점만 남음). 칸 수는 Room1009와 같게(nu 36 nv 52)
S = 512; u = (np.arange(S) + .5) / S; U, V = np.meshgrid(u, 1 - u); w = float(__import__('os').environ.get('NETW', 0.3))
a_ = (((U * 36 + V * 52) % 1) < w) | (((U * 36 - V * 52) % 1) < w)
na = np.zeros((S, S, 4), np.uint8); na[..., :3] = 22; na[..., 3] = np.where(a_, 255, 0); net = Image.fromarray(na)
for i in (1, 2):
    A = Image.new('RGBA', (1024, 1024), (0, 0, 0, 255))
    A.paste(Image.open(R + '/bunny_%02d.jpg' % i).convert('RGBA').resize((512, 512)), (0, 0)); A.paste(net, (512, 0))
    A.paste(Image.open(R + '/bunny_heels.jpg').convert('RGBA').resize((512, 512)), (0, 512))
    A.paste((236, 170, 180, 255), (512, 512, 1024, 768)); A.paste((240, 238, 234, 255), (512, 768, 1024, 1024))
    A.save(G + '/bunny_%02d.png' % i, optimize=True)
print('ok')
