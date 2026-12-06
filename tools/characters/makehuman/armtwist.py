# 아래팔 비틀림 뼈 (2026-12-04 사용자 선택: 손목 피부 꼬임 줄이기). 릴스용 고해상도 모델에만 쓴다(make_reel_hi.sh, bakefist.py보다 먼저).
# 원래 뼈대는 아래팔 뼈가 하나라 손등 방향을 돌리면 그 회전이 손목 2~3cm(또는 팔꿈치)에 몰려 피부가 사탕 포장지처럼 꼬인다.
# 아래팔 뼈와 같은 자리에 lowertwist1~3_l/r 뼈를 더하고, 아래팔 피부를 팔꿈치 → 손목 순서로 이 뼈들에 나눠 묶는다. fight.js가 손의 비틀림의 1/3, 2/3, 전부만큼 차례로 아래팔 축으로 돌린다.
# python3 armtwist.py 모델.json   환경 변수: T0=0.05 T1=0.85(아래팔 길이에서 비틀림이 시작·끝나는 자리)
import json, os, sys
import numpy as np
T0 = float(os.environ.get('T0', 0.05)); T1 = float(os.environ.get('T1', 0.85)); NT = 3   # 비틀림 뼈 수: 가드 때 비틀림이 110도를 넘어, 뼈 하나에 다 주면 가운데가 홀쭉해진다(두 회전을 섞으면 반지름이 cos(각/2)배). 셋으로 나눠 이웃끼리 40도 안쪽으로
p = sys.argv[1]; M = json.load(open(p)); names = [b['name'] for b in M['bones']]
if 'lowertwist1_l' in names: sys.exit('이미 넣은 모델')
H = {b['name']: b for b in M['bones']}
body = [m for m in M['meshes'] if m['name'] == 'body'][0]
X = np.array(body['pos']); SI = np.array(body['skinIndex']).reshape(-1, 4); SW = np.array(body['skinWeight']).reshape(-1, 4)
for s in 'lr':
    la = H['lowerarm_' + s]; li = names.index('lowerarm_' + s); node = [li]
    for k in range(1, NT + 1): M['bones'].append(dict(name='lowertwist%d_%s' % (k, s), parent='lowerarm_' + s, head=la['head'], tail=la['tail'])); node.append(len(M['bones']) - 1)
    a = np.array(la['head']); ax = np.array(la['tail']) - a; L = np.linalg.norm(ax); ax /= L; n = 0
    for v in np.where(((SI == li) & (SW > 0)).any(1))[0]:
        k = int((SI[v] == li).argmax()); w = SW[v, k]; f = float(np.clip((((X[v] - a) @ ax) / L - T0) / (T1 - T0), 0, 1)) * NT
        if f <= 0: continue
        i0 = min(int(f), NT - 1); fr = f - i0; SI[v, k] = node[i0]; SW[v, k] = w * (1 - fr)   # 이웃한 두 단계 사이를 섞는다
        if fr > 0:
            z = int(np.where(np.arange(4) != k, SW[v], 9).argmin())
            if SW[v, z] > 0.02: SW[v, k] = w; SI[v, k] = node[i0 + (fr > 0.5)]   # 묶인 뼈가 이미 넷(팔꿈치·손목 근처 일부): 가까운 단계 하나로
            else: SI[v, z] = node[i0 + 1]; SW[v, z] = w * fr
        n += 1
    print(s, 'twist verts', n)
SW /= SW.sum(1, keepdims=True)
body['skinIndex'] = SI.ravel().astype(int).tolist(); body['skinWeight'] = np.round(SW.ravel(), 5).tolist()
json.dump(M, open(p, 'w'), separators=(',', ':'))
