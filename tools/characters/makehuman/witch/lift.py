# 가슴 위치 올리기 (2026-12-11 사용자: "가슴 위치가 너무 아래, 3·5·10cm 올려서")
# python3 lift.py <r.json> <cm>   몸(body)의 가슴 자리 점을 위로 옮긴다. 가슴 꼭대기에서 멀어질수록 덜 옮겨 매끈하게 이어진다.
# 코르셋 그림을 칠한 뒤에 옮긴다(그림이 살과 함께 올라감). 키 174cm = 몸 높이(맨 위~발바닥) 단위로 cm를 바꾼다. 코트는 이 뒤에 몸에서 만들어지므로 따라온다.
import sys, json, numpy as np
f, cm = sys.argv[1], float(sys.argv[2]); d = json.load(open(f))
m = [x for x in d['meshes'] if x['name'] == 'body'][0]; P = np.array(m['pos'], float).reshape(-1, 3)
L = cm * (P[:, 1].max() - P[:, 1].min()) / 174.
ch = (P[:, 1] > 4.2) & (P[:, 1] < 6.0) & (np.abs(P[:, 0]) < 1.0) & (P[:, 2] > 0.8)
tip = P[ch][np.argmax(P[ch, 2])]; ax, ay = abs(tip[0]), tip[1]
RX, RY = 0.75 + L * 0.3, 0.9 + L * 1.2                     # 많이 올릴수록 넓게 퍼뜨려 늘어남을 줄인다
ry = np.clip(1 - np.abs(P[:, 1] - ay) / RY, 0, 1); w = ry * ry * (3 - 2 * ry)   # 높이: 꼭대기에서 멀수록 덜
w *= np.clip((ax + RX - np.abs(P[:, 0])) / 0.4, 0, 1)        # 가로: 가슴골(가운데)까지 같이 올리고 옆구리로 갈수록 덜
w *= np.clip((P[:, 2] - 0.6) / 0.6, 0, 1)                   # 앞쪽만(등은 그대로)
w *= np.clip((1.35 - np.abs(P[:, 0])) / 0.25, 0, 1)         # 팔 쪽은 그대로
P[:, 1] += L * w
m['pos'] = P.round(5).tolist(); json.dump(d, open(f, 'w'))
print('lift', cm, 'cm =', round(L, 3), '꼭대기', round(ax, 2), round(ay, 2))
