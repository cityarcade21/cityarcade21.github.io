# 손 피부 웨이트(피부가 뼈에 묶인 비율) 다시 칠하기 (2026-12-04, 주먹 다듬기 방법 2번)
# 손가락 뿌리 마디(MCP)와 엄지 뿌리 주변만, 이웃 점들과 평균을 내는 방식으로 웨이트를 매끄럽게 한다.
# 주먹을 쥘 때 마디 피부가 한쪽 뼈로 확 넘어가며 꺼지거나 홈이 생기는 것을 줄이려는 것. 한 점은 최대 4개 뼈까지.
# 피부 그림 조각 경계에서 둘로 나뉜 점(같은 위치)은 하나로 묶어 같이 계산한다(아니면 틈이 벌어짐).
# python3 reweight.py 모델.json   환경 변수: IT=30(반복 횟수) LAM=0.6(한 번에 섞는 정도) RAD=0.6(마디에서 이 거리 안만, 모델 단위 약 10cm → 6cm). 2026-12-04 비교: 4·10·20·30회 중 30회가 엄지 쪽 V자 홈을 가장 매끄럽게 메움, 편 손도 망가지지 않음
import json, os, sys
import numpy as np

IT = int(os.environ.get('IT', 30)); LAM = float(os.environ.get('LAM', 0.6)); RAD = float(os.environ.get('RAD', 0.6))
p = sys.argv[1]; M = json.load(open(p)); names = [b['name'] for b in M['bones']]; nb = len(names)
B = {b['name']: np.array(b['head']) for b in M['bones']}
body = [m for m in M['meshes'] if m['name'] == 'body'][0]
X = np.array(body['pos']); F = np.array(body['idx']).reshape(-1, 3)
SI = np.array(body['skinIndex']).reshape(-1, 4); SW = np.array(body['skinWeight']).reshape(-1, 4)

# 겹친 점 묶기
_, g = np.unique(np.round(X, 4), axis=0, return_inverse=True); g = g.ravel(); ng = g.max() + 1
# 묶음별 웨이트(뼈 전체 길이 벡터)
Wg = np.zeros((ng, nb)); cnt = np.zeros(ng)
for k in range(4): np.add.at(Wg, (g, SI[:, k]), SW[:, k])
np.add.at(cnt, g, 1); Wg /= cnt[:, None]
# 이웃(묶음 단위)
E = np.concatenate([F[:, [0, 1]], F[:, [1, 2]], F[:, [2, 0]]]); E = g[E]; E = E[E[:, 0] != E[:, 1]]
E = np.unique(np.sort(E, 1), axis=0)
Xg = np.zeros((ng, 3)); np.add.at(Xg, g, X); Xg /= cnt[:, None]
# 고칠 범위: 손가락 뿌리 마디와 엄지 뿌리·둘째 마디 근처
joints = [B[f + '_01_' + s] for s in 'lr' for f in ('index', 'middle', 'ring', 'pinky')] + [B[t + '_' + s] for s in 'lr' for t in ('thumb_01', 'thumb_02')]
dmin = np.min([np.linalg.norm(Xg - j, axis=1) for j in joints], 0)
w = np.clip(1 - dmin / RAD, 0, 1) ** 0.5                     # 가까울수록 많이 섞기(경계는 부드럽게)
print('fix', int((w > 0).sum()), 'groups of', ng)
for _ in range(IT):
    acc = np.zeros_like(Wg); deg = np.zeros(ng)
    np.add.at(acc, E[:, 0], Wg[E[:, 1]]); np.add.at(acc, E[:, 1], Wg[E[:, 0]]); np.add.at(deg, E[:, 0], 1); np.add.at(deg, E[:, 1], 1)
    avg = acc / np.maximum(deg, 1)[:, None]
    Wg = Wg + (LAM * w)[:, None] * (avg - Wg)
# 다시 점마다 4개 뼈로
Wv = Wg[g]; top = np.argsort(-Wv, 1)[:, :4]; tw = np.take_along_axis(Wv, top, 1); tw /= tw.sum(1, keepdims=True)
ch = (w[g] > 0)
SI[ch] = top[ch]; SW[ch] = tw[ch]
body['skinIndex'] = SI.ravel().astype(int).tolist(); body['skinWeight'] = np.round(SW.ravel(), 5).tolist()
json.dump(M, open(p, 'w'), separators=(',', ':')); print('reweight', int(ch.sum()), 'verts, IT', IT, 'LAM', LAM, 'RAD', RAD)
