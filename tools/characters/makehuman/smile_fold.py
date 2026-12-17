"""웃을 때 팔자주름 줄이기(2026-12-14 케이표정개선1).
입꼬리 당김 같은 입 표정 morph가 볼살을 밀어 코 옆~입꼬리에 접힘(주름)을 만든다.
입술은 그대로 두고, 볼 띠 안에서만 morph 옮김을 이웃 점과 고르게 섞어(반복 평균) 접힘을 편다.
쓰는 법: python3 smile_fold.py <in.json> <out.json> <반복 횟수> [세기 0~1=0.5] [메시 이름=body] [입술 타원=1.0]
같은 자리 겹친 점(그림 이음선)은 하나로 묶어 같은 옮김을 받는다."""
import json, sys, numpy as np
src, dst, iters = sys.argv[1], sys.argv[2], int(sys.argv[3])
lam = float(sys.argv[4]) if len(sys.argv) > 4 else .5
names = sys.argv[5].split(',') if len(sys.argv) > 5 and sys.argv[5] else ['body']
lip = float(sys.argv[6]) if len(sys.argv) > 6 else 1.0   # 입술 타원 크기(1=입꼬리까지). 작을수록 입꼬리 가까이까지 편다
J = json.load(open(src))
sm = lambda x: np.clip(x, 0, 1) ** 2 * (3 - 2 * np.clip(x, 0, 1))
for m in J['meshes']:
    if m['name'] not in names or 'morph' not in m: continue
    P = np.array(m['pos'], float); n = len(P)
    key = {tuple(np.round(p * 2000).astype(int)): None for p in P}
    rep = {}; grp = np.zeros(n, int)
    for i, p in enumerate(P):
        k = tuple(np.round(p * 2000).astype(int)); grp[i] = rep.setdefault(k, len(rep))
    ng = len(rep); gp = np.zeros((ng, 3)); np.add.at(gp, grp, P); gp /= np.bincount(grp, minlength=ng)[:, None]
    idx = np.array(m['idx']).reshape(-1, 3); nb = [set() for _ in range(ng)]
    for a, b, c in grp[idx]:
        nb[a] |= {b, c}; nb[b] |= {a, c}; nb[c] |= {a, b}
    # 인물마다 입 높이·앞뒤가 달라서 입 다물기(mouth-compression) 옮김의 무게 중심으로 맞춘다(케이 원래 morph 기준 6.9939, 1.2574면 옮김 0)
    Mc = m['morph'].get('mouth-compression'); dy = dz = 0.
    if Mc:
        Ic = np.array(Mc['i']); w = np.linalg.norm(np.array(Mc['d']).reshape(-1, 3), axis=1); cc = (P[Ic] * w[:, None]).sum(0) / w.sum()
        dy, dz = cc[1] - 6.9939, cc[2] - 1.2574
    x, y, z = gp.T; y = y - dy; z = z - dz
    # 볼 띠: 코 옆~입꼬리 옆, 얼굴 앞쪽. 입술(입 가운데 타원)은 빼서 입 모양은 그대로
    r = np.sqrt((x / .27) ** 2 + ((y - 7.065) / .12) ** 2)
    band = sm((np.abs(x) - .08) / .1) * sm((.62 - np.abs(x)) / .1) * sm((y - 6.78) / .08) * sm((7.4 - y) / .08) * sm((z - .95) / .1)
    mask = band * sm((r - lip) / .35) * lam
    for k, M in m['morph'].items():
        if not k.startswith('mouth-'): continue
        D = np.zeros((ng, 3)); I = np.array(M['i']); d = np.array(M['d']).reshape(-1, 3)
        D[grp[I]] = d
        act = np.where(mask > 0)[0]
        for _ in range(iters):
            avg = np.array([D[list(nb[i])].mean(0) if nb[i] else D[i] for i in act])
            D[act] += mask[act, None] * (avg - D[act])
        full = D[grp]; keep = np.where(np.abs(full).max(1) > 1e-5)[0]
        M['i'] = keep.tolist(); M['d'] = np.round(full[keep], 5).ravel().tolist()
json.dump(J, open(dst, 'w'), separators=(',', ':'))
print('ok', dst)
