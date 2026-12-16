# 미도리 가슴 = 원복(맨 처음, MakeHuman 그대로)과 '모으기·올림'(gather .2 두 번 + bust_lift .12) 사이 T 비율 (2026-12-17 미도리7, 사용자 선택 60%)
# 원복 = fin2(make_face.sh·make_hair.sh에 gather 없음, README '확정 모델 새 순서'), 모으기·올림 = 예전 게임 모델 가슴(미도리3이 넣은 것)
#  모델:  python3 bust_mix.py model <fin2폴더> <출력폴더> [T=0.6]
#         → <출력>/base.json (그림 등은 fin2에서 복사). <출력>/full.json 에 '모으기·올림' 몸도 남김(game 모드 재료)
#  게임:  python3 bust_mix.py game <fin2/base.json> <full.json> <지금 가슴 비율> <새 비율> 파일.json …
#         게임 모델·옷 파일(chars/midori/*.json, outfits/*.json)의 가슴 자리를 그 자리에서 옮김.
#         같은 좌표(decimate는 점을 고르기만 함)라 가까운 원본 점의 이동량을 쓰고, 팔 뼈 무게만큼은 안 옮김. 저장된 빛 방향(n)은 바뀐 점만 다시 계산
import json, os, sys, shutil, subprocess
import numpy as np
from scipy.spatial import cKDTree
S = os.path.dirname(os.path.abspath(__file__))
SKIP = ('hair', 'eyes', 'brows', 'lashes', 'earrings', 'shoes', 'heels')
ARM = ('upperarm', 'lowerarm', 'hand', 'index', 'middle', 'pinky', 'ring', 'thumb')
def body(M): return np.array([m for m in M['meshes'] if m['name'] == 'body'][0]['pos'], float)
if sys.argv[1] == 'model':
    src, out = sys.argv[2], sys.argv[3]; T = float(sys.argv[4]) if len(sys.argv) > 4 else 0.6
    shutil.rmtree(out, True); shutil.copytree(src, out)
    full = os.path.join(out, 'full.json'); shutil.copy(os.path.join(src, 'base.json'), full)
    for _ in range(2): subprocess.run(['python3', '-I', os.path.join(S, '..', 'pixie', 'gather.py'), full, full, '0.2'], check=True, stdout=subprocess.DEVNULL)
    subprocess.run(['python3', os.path.join(S, 'bust_lift.py'), full, full, '0.12'], check=True, stdout=subprocess.DEVNULL)
    A = json.load(open(os.path.join(src, 'base.json'))); B = json.load(open(full))
    for a, b in zip(A['meshes'], B['meshes']):
        pa, pb = np.array(a['pos']), np.array(b['pos']); a['pos'] = np.round(pa + T * (pb - pa), 5).tolist()
    json.dump(A, open(os.path.join(out, 'base.json'), 'w'), separators=(',', ':')); print('가슴', T, '->', out); sys.exit()
# game
pa = body(json.load(open(sys.argv[2]))); pb = body(json.load(open(sys.argv[3])))
T0, T1 = float(sys.argv[4]), float(sys.argv[5]); D = pb - pa
moved = np.linalg.norm(D, axis=1) > 1e-6
cur = pa + T0 * D; tree = cKDTree(cur[moved]); Dm = D[moved]
def welded_normals(P, idx):
    key = np.round(P, 5); _, inv = np.unique(key, axis=0, return_inverse=True); inv = inv.ravel()
    F = np.array(idx).reshape(-1, 3); fn = np.cross(P[F[:, 1]] - P[F[:, 0]], P[F[:, 2]] - P[F[:, 0]])
    acc = np.zeros((inv.max() + 1, 3))
    for k in range(3): np.add.at(acc, inv[F[:, k]], fn)
    N = acc[inv]; return N / np.maximum(np.linalg.norm(N, axis=1, keepdims=True), 1e-12)
# 움직인 점 가까이 있으면서 안 움직인 점(가장자리)도 0으로 섞이게, 전체 점 나무도 둠
tall = cKDTree(cur); RAD = 0.35
for f in [a for a in sys.argv[6:] if not a.endswith("dance_list.json")]:
    M = json.load(open(f)); bones = M.get('bones') or json.load(open(os.path.join(os.path.dirname(os.path.abspath(f)), '..' if 'outfits' in f else '.', 'midori_game.json')))['bones']
    arm = [i for i, b in enumerate(bones) if b['name'].startswith(ARM)]
    for m in M['meshes']:
        if m['name'] in SKIP or m['name'].startswith('heel') or 'pos' not in m: continue
        P = np.array(m['pos'], float)
        dist, j = tall.query(P, k=6); w = 1 / np.maximum(dist, 1e-4); w /= w.sum(1, keepdims=True)
        Dfull = np.zeros_like(cur); Dfull[moved] = Dm
        v = (Dfull[j] * w[..., None]).sum(1) * np.clip(1 - (dist[:, 0] - 0.12) / (RAD - 0.12), 0, 1)[:, None]
        if 'skinIndex' in m:
            SI = np.array(m['skinIndex']).reshape(len(P), -1); SW = np.array(m['skinWeight']).reshape(len(P), -1)
            v *= (1 - np.clip(sum(SW[:, k] * np.isin(SI[:, k], arm) for k in range(SI.shape[1])), 0, 1))[:, None]
        ch = np.linalg.norm(v, axis=1) > 1e-6
        if not ch.any(): continue
        P = P + (T1 - T0) * v; m['pos'] = np.round(P, 5).tolist()
        if 'n' in m:
            N = np.array(m['n'], float).reshape(-1, 3); N[ch] = welded_normals(P, m['idx'])[ch]
            m['n'] = np.round(N, 4).ravel().tolist()
        print(os.path.basename(f), m['name'], int(ch.sum()))
    json.dump(M, open(f, 'w'), separators=(',', ':'))
