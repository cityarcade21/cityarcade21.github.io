# 광대뼈를 갸름하게: 광대 높이(눈 아래)의 얼굴 옆쪽 점을 가운데로 당긴다. 머리카락 등 다른 조각도 같이 옮겨 틈이 안 생김
# python3 cheek_slim.py <폴더(base.json)> <출력폴더> <단계 1~10>   (1단계마다 광대 폭 약 3% 줄어듦. 환경값 STEP=0.03, FILL=볼살 채우는 양(0.03~0.12, 확정 0.06), TEMPLE=관자놀이 들이는 비율(0.04~0.16), MOUTH=입 줄이는 비율(0.08~0.32), HEADV=머리 높이 줄이는 비율(0.04~0.13))
# 미도리 확정값(2026-12-17): 단계 5, FILL=0.06 TEMPLE=0.15 MOUTH=0.24 HEADV=0.10
import json, os, sys
import numpy as np
D, OUT, LV = sys.argv[1], sys.argv[2], float(sys.argv[3]); K = LV * float(os.environ.get('STEP', 0.03))
FILL = float(os.environ.get('FILL', 0)); TEMPLE = float(os.environ.get('TEMPLE', 0)); MOUTH = float(os.environ.get('MOUTH', 0)); HEADV = float(os.environ.get('HEADV', 0)); os.makedirs(OUT, exist_ok=True); M = json.load(open(D + '/base.json'))
E = np.array(next(m for m in M['meshes'] if m['name'] == 'eyes')['pos'], float).reshape(-1, 3); ey = E[:, 1].mean(); ez = E[:, 2].max()
sm = lambda t: (lambda u: u * u * (3 - 2 * u))(np.clip(t, 0, 1))
_B = np.array(next(m for m in M['meshes'] if m['name'] == 'body')['pos'], float).reshape(-1, 3); _c = _B[(np.abs(_B[:, 0]) < 0.04) & (_B[:, 2] > ez - 0.6)]
_n = _c[(_c[:, 1] < ey) & (_c[:, 1] > ey - 0.7)]; ny = _n[np.argmax(_n[:, 2]), 1]; _m = _c[(_c[:, 1] < ny - 0.12) & (_c[:, 1] > ny - 0.5)]; my = _m[np.argmax(_m[:, 2]), 1] - 0.03   # 입 높이(makeup_k.py와 같은 방법)
chin = _c[_c[:, 1] > ey - 1.7, 1].min()
for m in M['meshes']:
    P = np.array(m['pos'], float); shp = P.shape; P = P.reshape(-1, 3); ax = np.abs(P[:, 0]); y = P[:, 1]; z = P[:, 2]
    w = np.exp(-((y - (ey - 0.42)) / 0.4) ** 2) * sm((ax - 0.25) / 0.3) * sm((z - (ez - 1.3)) / 0.4) * (1 - sm((ax - 0.9) / 0.5))
    if m['name'] == 'hair': w = w * (1 - sm((ax - 0.75) / 0.3))          # 얼굴에서 먼 바깥 머리는 그대로
    P[:, 0] *= 1 - K * w; P[:, 2] -= 0.35 * K * w * sm((ax - 0.35) / 0.25)   # 옆으로 줄이면서 살짝 뒤로(앞에서 봐도 옆에서 봐도 들어감)
    if TEMPLE:                                                            # 관자놀이와 양 눈 옆 튀어나온 곳 들어가게
        ax = np.abs(P[:, 0]); z = P[:, 2]
        w3 = np.exp(-((y - (ey + 0.1)) / 0.4) ** 2) * sm((ax - 0.36) / 0.22) * sm((z - (ez - 1.25)) / 0.4) * (1 - sm((ax - 0.9) / 0.5))   # 관자놀이 + 눈 바로 옆(눈 높이)까지
        if m['name'] == 'hair': w3 = w3 * (1 - sm((ax - 0.78) / 0.3))
        P[:, 0] *= 1 - TEMPLE * w3; P[:, 2] -= 0.5 * TEMPLE * w3 * sm((ax - 0.42) / 0.2)   # 옆으로 들이면서 뒤로도(비스듬히 봐도 들어가게)
    if MOUTH and m['name'] != 'hair':                                     # 입 작게: 입 둘레를 입 가운데로 모음(가로를 주로, 세로는 조금)
        ax = np.abs(P[:, 0]); z = P[:, 2]
        w4 = np.exp(-(ax / 0.3) ** 2) * np.exp(-((y - my) / 0.15) ** 2) * sm((z - (ez - 0.6)) / 0.3)
        P[:, 0] *= 1 - MOUTH * w4; P[:, 1] = my + (P[:, 1] - my) * (1 - 0.5 * MOUTH * w4); y = P[:, 1]
    if FILL and m['name'] != 'hair':                                      # 볼살 채우기: 광대 바로 아래 볼을 바깥·앞으로 도톰하게(파여 보이지 않게)
        ax = np.abs(P[:, 0]); z = P[:, 2]
        w2 = np.exp(-((y - (ey - 0.55)) / 0.2) ** 2) * np.exp(-((ax - 0.52) / 0.18) ** 2) * sm((z - (ez - 0.8)) / 0.3)
        P[:, 0] += np.sign(P[:, 0]) * 0.8 * FILL * w2; P[:, 2] += 0.6 * FILL * w2
    if HEADV:                                                             # 머리통 위아래로 짧게: 턱 끝을 기준으로 머리 전체 높이를 줄임(목 아래는 그대로)
        yy = P[:, 1]; P[:, 1] = yy - HEADV * (yy - chin) * sm((yy - (chin - 0.25)) / 0.5)
    m['pos'] = np.round(P.reshape(shp), 4).tolist()
json.dump(M, open(OUT + '/base.json', 'w'), separators=(',', ':'))
for f in os.listdir(D):
    if f.endswith(('.jpg', '.png')) and not os.path.lexists(OUT + '/' + f): os.symlink(os.path.realpath(D + '/' + f), OUT + '/' + f)
