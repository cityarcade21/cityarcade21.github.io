# 메이 간호사복 nC·딜러복 dB 셔츠(sshirt) 앞판 새로 만들기(2026-12-21 룸1009호18, 사용자 "간호사복 nC 목깃 들쭉날쭉 고치기")
# 예전 sshirt 조각은 뾰족한 파편·길게 늘어난 깃 면으로 부서져 있어 V넥 안과 목깃이 들쭉날쭉했다.
# 옷이 덮어 숨긴 메이 맨몸(maybare_pony_game.json body) 면 중 앞가슴(V넥 자리)을 OFF만큼 바깥으로 띄워 셔츠 앞판으로 씀.
# 뼈 무게는 몸 그대로, 그림 자리(uv)·색(col)은 가장 가까운 예전 셔츠 점 것을 받음. 바깥은 조끼(vest)가 덮음.
#   python3 tools/mayparker_shirt_panel.py   (원본 셔츠는 git: 이 도구 커밋 이전의 uni_nC.json·uni_dB.json)
import json, numpy as np
OFF, XW, Y0 = .012, .75, 3.6
J = json.load(open('chars/mayparker/maybare_pony_game.json')); b = next(m for m in J['meshes'] if m['name'] == 'body')
BP = np.array(b['pos'], float); BF = np.array(b['idx']).reshape(-1, 3); BI = np.array(b['skinIndex']).reshape(-1, 4); BW = np.array(b['skinWeight'], float).reshape(-1, 4)
fn_ = np.cross(BP[BF[:, 1]] - BP[BF[:, 0]], BP[BF[:, 2]] - BP[BF[:, 0]]); VN = np.zeros_like(BP)
for k in range(3): np.add.at(VN, BF[:, k], fn_)
_, inv = np.unique(np.round(BP, 4), axis=0, return_inverse=True); inv = inv.ravel(); G = np.zeros((inv.max() + 1, 3)); np.add.at(G, inv, VN); VN = G[inv]
VN /= np.linalg.norm(VN, axis=1, keepdims=True) + 1e-9
for fit in ('uni_nC', 'uni_dB'):
    path = 'chars/mayparker/outfits/%s.json' % fit; O = json.load(open(path))
    hid = np.zeros(len(BF), bool); h = O['hide']
    for i in range(0, len(h), 2): hid[h[i]:h[i] + h[i + 1]] = True
    c = BP[BF].mean(1); sel = (hid | (c[:, 1] < 5.2)) & (c[:, 2] > .2) & (np.abs(c[:, 0]) < XW) & (c[:, 1] > Y0)
    F = BF[sel]; used = np.unique(F); re = -np.ones(len(BP), int); re[used] = np.arange(len(used))
    k = next(i for i, m in enumerate(O['meshes']) if m['name'] == 'sshirt'); old = O['meshes'][k]
    OP = np.array(old['pos'], float); OU = np.array(old['uv'], float); OC = np.array(old['col'], float)
    P = BP[used] + VN[used] * OFF
    near = np.array([np.argmin(((OP - p) ** 2).sum(1)) for p in P])
    new = dict(old); new.update(pos=[[round(float(x), 4) for x in p] for p in P], uv=[[float(x) for x in OU[j]] for j in near], col=[float(OC[j]) for j in near],
                               idx=[int(x) for x in re[F].ravel()], skinIndex=[int(x) for x in BI[used].ravel()], skinWeight=[float(x) for x in BW[used].ravel()],
                               n=[round(float(x), 4) for x in VN[used].ravel()])
    O['meshes'][k] = new; json.dump(O, open(path, 'w'), separators=(',', ':'))
    print(path, '셔츠 점', len(P), '면', len(F))
