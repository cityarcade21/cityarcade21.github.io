# 미도리 '모은 물방울' 가슴(2026-12-18 가슴 스킬 4, 사용자 "미도리 적용" → 1 시안).
# 베스 확정 방법(outfits/bess38/README '확정': upper.py → lift.py → gather.py)을 미도리 몸(body 한 메시)에 맞게 옮김.
# 베스 skin 기준 숫자를 그대로 쓰려고, 미도리 꼭지(UV)를 베스 꼭지 높이·앞으로 옮긴 좌표에서 계산한 뒤 되돌림(x는 그대로).
# python3 tools/midori_bust_drop.py 입력.json 출력.json 윗극세기 아랫극채움 올림 모음   (베스 확정 = 1.0 .03 .06 .25)
# 바뀐 점만 법선을 다시 계산함. 출력만 만듦(게임 파일에 쓸지는 사용자 선택 뒤).
import json, sys, numpy as np
src, dst = sys.argv[1], sys.argv[2]
S, FL, L, D = map(float, sys.argv[3:7]); MED = float(sys.argv[7]) if len(sys.argv) > 7 else 0
BESS = np.array([0.0, 4.334, 1.754])   # 베스 꼭지(높이·앞)
sm = lambda u: np.clip(u, 0, 1)**2*(3-2*np.clip(u, 0, 1))
NIP = (0.4341, 0.6979)

def ops(P):
    P = P.copy()
    # 1 윗극 곧게 + 아랫극 채움 (upper.py)
    B = P[(P[:, 0] > .3) & (P[:, 0] < 1.8) & (P[:, 1] > 3.2) & (P[:, 1] < 5.4)]; t = B[np.argmax(B[:, 2])]
    C = P[(np.abs(P[:, 0]-t[0]) < .12) & (P[:, 2] > 0)]; ys = np.arange(3.0, 5.8, .05)
    Z = np.array([C[np.abs(C[:, 1]-y) < .04][:, 2].max() if (np.abs(C[:, 1]-y) < .04).any() else np.nan for y in ys])
    ok = ~np.isnan(Z); Z = np.interp(ys, ys[ok], Z[ok]); zw = np.interp(ys, [ys[0], ys[-1]], [Z[0], Z[-1]])
    on = np.where(Z-zw > .08)[0]; top = ys[on.max()]; bot = ys[on.min()]
    ax = np.abs(P[:, 0]); y = P[:, 1]; z = P[:, 2]
    Zc = np.interp(y, ys, Z); Zw = np.interp(y, ys, zw); ex = Zc-Zw
    r = np.clip((z-Zw)/np.maximum(ex, 1e-3), 0, 1.2)
    lat = np.exp(-((ax-t[0])/.75)**2)*sm((z-Zw)/.15)
    Zs = np.interp(y, [t[1], top], [t[2], np.interp(top, ys, Z)])
    up = (y > t[1]) & (y < top); g = sm((y-t[1])/.3)*sm((top-y)/.5)
    zn = Zw+r*(Zs-Zw); z2 = np.where(up, z+(zn-z)*S*g*lat, z)
    if FL:
        lo = (y < t[1]) & (y > bot); u = (t[1]-y)/(t[1]-bot)
        z2 = np.where(lo, z2+np.sin(np.pi*np.clip(u, 0, 1))**1.5*FL*sm(r)*lat, z2)
    P[:, 2] = z2
    # 2 덩어리만 위로 (lift.py, 가운데 x는 꼭지 x)
    ax = np.abs(P[:, 0]); w = np.exp(-((ax-t[0])/.7)**2-((P[:, 1]-(t[1]-.18))/.7)**2)*sm((P[:, 2]-.5)/.6)
    P[:, 1] += L*w
    # 3 안쪽 경계만 가운데로 (gather.py, 꼭지 그대로)
    B = P[(P[:, 0] > .3) & (P[:, 0] < 1.8) & (P[:, 1] > 3.2) & (P[:, 1] < 5.4)]; t = B[np.argmax(B[:, 2])]
    ax = np.abs(P[:, 0]); sg = np.sign(P[:, 0])
    vy = np.exp(-((P[:, 1]-t[1])/.55)**2)*sm((P[:, 2]-.4)/.5)
    mv = D*sm((t[0]-ax)/t[0])*vy*sm(ax/.25)
    P[:, 0] = sg*(ax-mv)
    # 4 골 만들기(ideal.md 7·8: 안쪽 경계를 가운데선에서 1.5~2cm, 꼭지·봉우리는 그대로): 옆으로 밀지 않고,
    #   가운데선 가까운 안쪽 비탈만 가슴뼈 앞면 높이 쪽으로 낮춤 → 안쪽 경계가 바깥으로 물러나고 자연스러운 골이 생김
    if MED:
        mid = P[np.abs(P[:, 0]) < .05]; yb = np.arange(t[1]-1.2, t[1]+1.2, .04)
        zm = np.array([mid[(np.abs(mid[:, 1]-y) < .03)][:, 2].max() if (np.abs(mid[:, 1]-y) < .03).any() else np.nan for y in yb])
        ok = ~np.isnan(zm); Zm = np.polyval(np.polyfit(yb[ok], zm[ok], 3), np.clip(P[:, 1], yb[0], yb[-1]))   # 가슴뼈 앞면을 매끈한 곡선으로
        ax = np.abs(P[:, 0]); h = P[:, 2]-Zm
        f = sm(1-ax/(t[0]*.85))*np.exp(-((P[:, 1]-(t[1]-.1))/.45)**2)*sm(h/.1)
        P[:, 2] = np.where(h > 0, Zm+h*(1-MED*f), P[:, 2])
    return P

def normals(P, I):
    T = P[I]; fn = np.cross(T[:, 1]-T[:, 0], T[:, 2]-T[:, 0]); N = np.zeros_like(P)
    for k in range(3): np.add.at(N, I[:, k], fn)
    return N/np.maximum(np.linalg.norm(N, axis=1, keepdims=True), 1e-9)

M = json.load(open(src))
for m in M['meshes']:
    if m['name'] != 'body': continue
    P = np.array(m['pos'], float).reshape(-1, 3); UV = np.array(m['uv'], float).reshape(-1, 2)
    nip = P[np.argmin(((UV-NIP)**2).sum(1))]
    sh = BESS-nip; sh[0] = 0
    # 가슴 둘레 밖(머리·다리·팔)은 건드리지 않도록 몸통 가슴 높이만 계산에 넣음
    sel = (np.abs(P[:, 1]-nip[1]) < 2.2) & (np.abs(P[:, 0]) < 2.4)
    Q = P.copy(); Q[sel] = ops(P[sel]+sh)-sh
    mv = np.linalg.norm(Q-P, axis=1) > 1e-5
    print('옮긴 점', int(mv.sum()), '최대 cm', round(float(np.linalg.norm(Q-P, axis=1).max())*10, 2))
    I = np.array(m['idx']).reshape(-1, 3)
    if 'n' in m:
        # 원래 법선을 '모양이 돈 만큼'만 돌림(원래 법선 방식·좌우 방향을 그대로 지킴)
        N0 = np.array(m['n'], float).reshape(-1, 3); Na = normals(P, I); Nb = normals(Q, I); n = list(m['n'])
        for i in np.where(mv)[0]:
            a, b, v = Na[i], Nb[i], N0[i]; k = np.cross(a, b); sn = np.linalg.norm(k); c = float(np.dot(a, b))
            if sn > 1e-9:
                k = k/sn; v = v*c+np.cross(k, v)*sn+k*np.dot(k, v)*(1-c)
            n[i*3:i*3+3] = [round(float(x), 4) for x in v/np.linalg.norm(v)]
        m['n'] = n
    nest = isinstance(m['pos'][0], list); pos = m['pos'] if nest else [m['pos'][i*3:i*3+3] for i in range(len(P))]
    for i in np.where(mv)[0]: pos[i] = [round(float(v), 5) for v in Q[i]]   # 안 옮긴 점은 원래 값 그대로
    m['pos'] = pos if nest else [v for q in pos for v in q]
json.dump(M, open(dst, 'w'), separators=(',', ':'))
