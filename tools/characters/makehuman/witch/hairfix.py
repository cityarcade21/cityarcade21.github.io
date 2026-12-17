# 고른 머리(Q = comm/h2667 hair1) 다듬기: python3 hairfix.py <모델.json> <출력폴더>  (hairmix 뒤, gear 앞. 그 자리에서 고침)
# ① 면을 한 번 나누고 매끈하게 펴서 각진 면을 없앰 ② UV가 0~1 밖(타일)이라 그림이 번지던 것을, 그림을 타일로 이어 붙이고 UV를 0~1로 맞춤
import sys, json, numpy as np
from PIL import Image
d = json.load(open(sys.argv[1])); OD = sys.argv[2]
m = [x for x in d['meshes'] if x['name'] == 'hair'][0]
P = np.array(m['pos']); UV = np.array(m['uv']); I = np.array(m['idx']).reshape(-1, 3)
si = np.array(m['skinIndex']).reshape(-1, 4); sw = np.array(m['skinWeight']).reshape(-1, 4)
NB = len(d['bones']); W = np.zeros((len(P), NB)); np.add.at(W, (np.repeat(np.arange(len(P)), 4), si.ravel()), sw.ravel())
# UV 0~1로
u0, v0 = np.floor(UV.min(0)); u1, v1 = np.ceil(UV.max(0)); nu, nv = int(u1 - u0), int(v1 - v0)
if nu > 1 or nv > 1:
    t = Image.open(OD + '/' + m['tex']).convert('RGBA').resize((256, 512)); T = Image.new('RGBA', (256 * nu, 512 * nv))
    for a in range(nu):
        for b in range(nv): T.paste(t, (a * 256, b * 512))
    T.resize((1024, 1024), Image.LANCZOS).save(OD + '/' + m['tex']); UV = (UV - [u0, v0]) / [nu, nv]
def subdiv(P, UV, W, I):
    mid = {}; NP, NU, NW = list(P), list(UV), list(W); out = []
    def M(a, b):
        k = (min(a, b), max(a, b))
        if k not in mid: mid[k] = len(NP); NP.append((P[a] + P[b]) / 2); NU.append((UV[a] + UV[b]) / 2); NW.append((W[a] + W[b]) / 2)
        return mid[k]
    for a, b, c in I:
        ab, bc, ca = M(a, b), M(b, c), M(c, a); out += [(a, ab, ca), (ab, b, bc), (ca, bc, c), (ab, bc, ca)]
    return np.array(NP), np.array(NU), np.array(NW), np.array(out)
def smooth(P, I, it, lam):
    key = np.round(P, 3); _, inv = np.unique(key, axis=0, return_inverse=True); inv = inv.ravel(); n = inv.max() + 1
    Q = np.zeros((n, 3)); np.add.at(Q, inv, P); Q /= np.bincount(inv)[:, None]
    E = np.unique(np.sort(np.concatenate([inv[I[:, [0, 1]]], inv[I[:, [1, 2]]], inv[I[:, [0, 2]]]]), 1), axis=0)
    from collections import Counter
    ec = Counter(map(tuple, np.sort(np.concatenate([inv[I[:, [0, 1]]], inv[I[:, [1, 2]]], inv[I[:, [0, 2]]]]), 1)))
    bd = np.zeros(n, bool)
    for (a, b), c in ec.items():
        if c == 1: bd[a] = bd[b] = True
    for k in range(it * 2):
        S = np.zeros((n, 3)); C = np.zeros(n); np.add.at(S, E[:, 0], Q[E[:, 1]]); np.add.at(S, E[:, 1], Q[E[:, 0]]); np.add.at(C, E[:, 0], 1); np.add.at(C, E[:, 1], 1)
        A = S / np.maximum(C, 1)[:, None]; f = lam if k % 2 == 0 else -lam * 0.9       # 줄어들지 않게 번갈아(Taubin)
        Q = Q + (f * np.where(bd, 0.35, 1.0))[:, None] * (A - Q)
    return Q[inv]
for _ in range(2):
    P, UV, W, I = subdiv(P, UV, W, I); P = smooth(P, I, 2, 0.55)
# ③ 얼굴 옆 가닥이 볼을 파고들던 것: 눈썹 아래·앞쪽 가닥을 그 높이의 얼굴 폭 바깥으로 밀어냄
bm = [x for x in d['meshes'] if x['name'] == 'body'][0]; BP = np.array(bm['pos']); BP = BP[(BP[:, 1] > 7.3) & (BP[:, 2] > 0.0)]
for i in np.where((P[:, 2] > 0.25) & (P[:, 1] < 8.95) & (P[:, 1] > 7.4))[0]:
    k = (np.abs(BP[:, 1] - P[i, 1]) < 0.1) & (np.abs(BP[:, 2] - P[i, 2]) < 0.14)
    if k.any():
        fw = np.abs(BP[k, 0]).max() + 0.06
        if abs(P[i, 0]) < fw: P[i, 0] = np.sign(P[i, 0] or 1) * fw
top = np.argsort(-W, 1)[:, :4]; tw = np.take_along_axis(W, top, 1); tw /= tw.sum(1, keepdims=True)
m.update(pos=P.round(4).tolist(), uv=UV.round(4).tolist(), idx=I.ravel().tolist(), skinIndex=top.ravel().tolist(), skinWeight=tw.round(4).ravel().tolist())
json.dump(d, open(sys.argv[1], 'w')); print('hairfix verts', len(P), 'tris', len(I))
