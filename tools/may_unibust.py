# 메이 딜러복·간호사복 가슴을 한 덩어리로(2026-12-18 메이9 → 페이블 세션, 사용자 "가슴이 두 덩어리처럼 말고 한 덩어리로 보이게").
# python3 -I tools/may_unibust.py [옷 이름…]   (없으면 uni_dA~dD·uni_nA~nD 전부, chars/mayparker/outfits/ 제자리에서 고침)   환경값 GEO(모양 옮기는 비율 .8) NRM(법선 섞는 비율 1) SX(.32) SY(.16)
# 원인(잰 것): 조끼 앞 단면은 이미 가운데와 양옆 z가 거의 같은데(메이8 bridge), 법선이 엉망이었음 — 가운데 앞섶 가장자리 점의 법선이 옆(nx .86~.99)을 보고,
#   가슴 밑 점들도 nx ±.5로 들쭉날쭉(점이 성기고 겹친 앞자락 면에서 계산 + body_fit가 가슴 중심 둘로 법선을 돌림) → 빛이 가운데 골·가슴 밑 둥근 선을 그림.
# 방법: 앞가슴 겉면(x·y마다 가장 앞 점)을 넓게 고르게 한 곡면 zs(x,y)를 만들고 ① 조끼·안 셔츠의 앞가슴 법선을 그 곡면의 법선으로 바꿈 ② 모양도 그 곡면 쪽으로 겹 간격 그대로 옮김.
#   곡면은 x칸마다 허리~가슴 꼭지 사이를 세로 볼록 껍질로 만들어 가슴 밑 턱(그늘 띠)도 없앰. 옆가슴(|x|>.75부터 줄여 1.2에서 0)·허리 아래(y<3.0)·쇄골(y>5.35)은 그대로. may_uniform.py로 옷을 다시 만들면(→ body_fit 다시) 이 도구도 다시 돌릴 것. 같은 파일에 두 번 돌려도 됨(조금 더 고르게 될 뿐)
import sys, os, json, numpy as np
from scipy.ndimage import gaussian_filter
from scipy.interpolate import RegularGridInterpolator
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/chars/mayparker/outfits/'
names = sys.argv[1:] or ['uni_' + a + b for a in 'dn' for b in 'ABCD']
GEO = float(os.environ.get('GEO', .8)); NRM = float(os.environ.get('NRM', 1)); SX = float(os.environ.get('SX', .32)); SY = float(os.environ.get('SY', .12)); Y0 = float(os.environ.get('Y0', 3.0)); INB = float(os.environ.get('INB', .06)); FLAT = float(os.environ.get('FLAT', .14))   # Y0 = 손대기 시작하는 허리 높이
ss = lambda a, b, v: (lambda t: t * t * (3 - 2 * t))(np.clip((v - a) / (b - a), 0, 1))
def hull_up(x, z):
    H = []
    for p in zip(x, z):
        while len(H) >= 2 and (H[-1][0] - H[-2][0]) * (p[1] - H[-2][1]) - (H[-1][1] - H[-2][1]) * (p[0] - H[-2][0]) >= 0: H.pop()
        H.append(p)
    H = np.array(H); return H[:, 0], H[:, 1]
def reg(Q, O, sx, sy):   # 겉면 점 O(x,y,z)를 가우스로 고르게 한 높이
    w = np.exp(-(((Q[:, None, 0] - O[None, :, 0]) / sx) ** 2 + ((Q[:, None, 1] - O[None, :, 1]) / sy) ** 2))
    return (w * O[None, :, 2]).sum(1) / (w.sum(1) + 1e-9)
for nm in names:
    f = R + nm + '.json'; d = json.load(open(f))
    Ms = [m for m in d['meshes'] if m['name'] in ('vest', 'sshirt', 'offsh')]
    A = np.vstack([np.array(m['pos']).reshape(-1, 3) for m in Ms])
    A = A[(A[:, 2] > .3) & (np.abs(A[:, 0]) < 1.6) & (A[:, 1] > Y0 - .4) & (A[:, 1] < 5.8)]
    # 겉면: 둘레 .09 안에 더 앞(.03 넘게)인 점이 없는 점
    d2 = (A[:, None, 0] - A[None, :, 0]) ** 2 + (A[:, None, 1] - A[None, :, 1]) ** 2
    O = A[~((d2 < .09 ** 2) & (A[None, :, 2] > A[:, None, 2] + .03)).any(1)]
    O = np.vstack([O, O * [-1, 1, 1]])   # 좌우 같게
    # 곡면 격자: 고르게 한 겉면 → x칸마다 허리~가슴 꼭지 사이를 세로 볼록 껍질로(가슴 밑으로 말려 들어가지 않고 꼭지에서 허리로 곧게 내려오는 천) → 한 번 더 고르게
    gx_ = np.arange(-1.4, 1.401, .05); gy_ = np.arange(Y0 - .2, 5.61, .05); GX, GY = np.meshgrid(gx_, gy_, indexing='ij')
    Z = reg(np.c_[GX.ravel(), GY.ravel()], O, SX, SY).reshape(GX.shape); Z = np.maximum(Z, Z[::-1])
    for i in range(len(gx_)):
        j1 = int(np.argmax(Z[i])); hy, hz = hull_up(gy_[:j1 + 1], Z[i, :j1 + 1]); Z[i, :j1 + 1] = np.maximum(Z[i, :j1 + 1], np.interp(gy_[:j1 + 1], hy, hz))
    Z = gaussian_filter(Z, 1.5, mode='nearest'); F_ = RegularGridInterpolator((gx_, gy_), Z, bounds_error=False, fill_value=None)
    for m in Ms:
        P = np.array(m['pos']).reshape(-1, 3); N = np.array(m['n']).reshape(-1, 3) if 'n' in m else None
        w = (1 - ss(.75, 1.2, np.abs(P[:, 0]))) * ss(Y0, Y0 + .3, P[:, 1]) * (1 - ss(5.0, 5.35, P[:, 1])) * (P[:, 2] > .3)
        k = w > 0; Q = P[k][:, :2]; e = .05
        zs = F_(Q); zl = reg(Q, O, .07, .07)
        gx = (F_(Q + [e, 0]) - F_(Q - [e, 0])) / (2 * e); gy = (F_(Q + [0, e]) - F_(Q - [0, e])) / (2 * e)
        g = np.clip(zl - P[k, 2], 0, None); gn = np.where(g < FLAT, g * .25, g - FLAT * .75)   # 겉면에서 FLAT 안쪽으로 구겨진 점은 겉면 가까이 폄(가슴 밑 구김 띠), 더 깊은 겹은 간격 그대로
        P[k, 2] += GEO * w[k] * (zs - zl) + w[k] * (g - gn)
        if m['name'] != 'vest': P[k, 2] -= INB * w[k] * (1 - ss(4.7, 5.0, P[k, 1]))   # 안 셔츠는 겉옷 밑으로 조금 더(앞섶 솔기 사이로 비치지 않게, V 트임 위쪽은 그대로)
        if N is not None:
            S = np.c_[-gx, -gy, np.ones(len(gx))]; S /= np.linalg.norm(S, axis=1, keepdims=True)
            S[N[k, 2] < 0] *= 1   # 두 면 그리기라 앞쪽 법선 하나로 통일
            M = N[k] * (1 - NRM * w[k])[:, None] + S * (NRM * w[k])[:, None]; N[k] = M / (np.linalg.norm(M, axis=1, keepdims=True) + 1e-9)
            m['n'] = N.round(4).ravel().tolist()
        il = isinstance(m['pos'][0], list); m['pos'] = P.round(4).tolist() if il else P.round(4).ravel().tolist()
        print(nm, m['name'], '고친 점', int(k.sum()), '모양 가장 크게 %.1fcm' % (np.abs(GEO * w[k] * (zs - zl)).max() * 10 if k.any() else 0))
    json.dump(d, open(f, 'w'), separators=(',', ':'))
