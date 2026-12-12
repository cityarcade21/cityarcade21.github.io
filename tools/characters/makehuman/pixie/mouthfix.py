# 입 둘레 하얀 자국 고침(2026-12-12 픽시17, 사용자 "입 주변이 하얀 거 묻은 느낌").
# 까닭: 게임용으로 면을 줄이면서(decimate) ① 입 안쪽 면의 법선이 위를 보게 되어 입꼬리가 하얗게 빛나고
# ② 아랫입술 밑 턱 가운데 법선이 어긋나 네모난 밝은 띠가 생김. 피부 그림(body.jpg)은 정상.
# 고침: 입 안 면은 법선을 아래·뒤로 돌려 그늘지게, 입 둘레 바깥 면은 같은 자리 정점을 묶어 이웃과 법선을 고르게 편다.
# 입술(TEX 그림에서 붉은 곳)은 펴지 않아 입체감을 지킴. 입 안 UV를 어두운 칸으로 옮기는 방법은 입술 사이 삼각형이 그림을 가로질러 오히려 하얘져서 버림.
# 쓰기: TEX=body.jpg python3 -I mouthfix.py <game.json> [<결과.json>]   (같은 파일에 덮어써도 됨, TEX 경로는 json 폴더 기준)
import json, sys, numpy as np
src = sys.argv[1]; dst = sys.argv[2] if len(sys.argv) > 2 else src
D = json.load(open(src)); m = next(x for x in D['meshes'] if x['name'] == 'body')
P = np.array(m['pos'], float); N = np.array(m['n'], float).reshape(-1, 3); I = np.array(m['idx']).reshape(-1, 3)
# 입 자리: 머리 앞쪽 가장 튀어나온 점(코끝)에서 아래로
nose = P[(P[:, 1] > P[:, 1].max() - 2.5)][:, 2].argmax(); nose = P[(P[:, 1] > P[:, 1].max() - 2.5)][nose]
ny, nz = nose[1], nose[2]
box = (np.abs(P[:, 0]) < 0.32) & (P[:, 1] > ny - float(__import__("os").environ.get("LOW", "0.75"))) & (P[:, 1] < ny - 0.12) & (P[:, 2] > nz - 0.40)
inner = box & (np.abs(P[:, 0]) < 0.21) & (P[:, 1] > ny - 0.36) & (P[:, 1] < ny - 0.14) & (N[:, 2] < 0.1)
import os
from PIL import Image
base = os.path.dirname(os.path.abspath(src)); texs = [t for t in os.environ.get('TEX', '').split(',') if t]
UV = np.array(m['uv'], float)
if texs:
    im = np.asarray(Image.open(os.path.join(base, texs[0])).convert('RGB')).astype(int); H, W = im.shape[:2]
    c = im[np.clip(((1 - UV[:, 1]) * H).astype(int), 0, H - 1), np.clip((UV[:, 0] * W).astype(int), 0, W - 1)]
    lip = (c[:, 0] - c[:, 1]) > 35
else: lip = np.zeros(len(P), bool)
outer = box & ~inner & ~lip
N[inner] = np.array([0, -0.6, -0.8])
# 같은 자리 정점 묶기
key = {tuple(np.round(p, 4)): [] for p in P}
for i, p in enumerate(P): key[tuple(np.round(p, 4))].append(i)
grp = np.zeros(len(P), int); G = list(key.values())
for gi, g in enumerate(G): grp[g] = gi
nb = [set() for _ in G]
for a, b, c in I:
    for u, v in ((a, b), (b, c), (c, a)):
        if outer[u] and outer[v]: nb[grp[u]].add(grp[v]); nb[grp[v]].add(grp[u])
gn = np.zeros((len(G), 3)); go = np.zeros(len(G), bool)
for gi, g in enumerate(G):
    o = [i for i in g if outer[i]]
    if o: gn[gi] = N[o].mean(0); go[gi] = True
for _ in range(int(__import__('os').environ.get('IT', '4'))):
    new = gn.copy()
    for gi in np.where(go)[0]:
        s = gn[gi] * 2 + sum(gn[j] for j in nb[gi])
        new[gi] = s / (np.linalg.norm(s) + 1e-9)
    gn = new
for i in np.where(outer)[0]: N[i] = gn[grp[i]]
m['n'] = [round(float(v), 2) for v in N.reshape(-1)]
json.dump(D, open(dst, 'w'), separators=(',', ':'))
print('입 안', int(inner.sum()), '입술', int((box & lip).sum()), '입 둘레', int(outer.sum()), '→', dst)
