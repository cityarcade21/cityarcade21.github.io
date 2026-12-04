# 주먹 쥘 때 손바닥이 비어 보이지 않게, 손바닥 가운데를 살짝 부풀리는 모양 바꾸기 값(모프 'palmfill')을 넣는다 (2026-12-04)
# 손을 펼 때는 0으로 두면 원래 손바닥. 찍을 때 P.face에 {'palmfill':1}을 주면 켜진다(fight.js의 fist가 켜 준다).
# PALM=0.2(부풀리는 높이, 모델 단위 약 10cm → 0.2 = 2cm) R=0.28(반지름, 더 넓히면 가드 때 옆에서 분홍 원판처럼 튀어나와 보임) AT=0.78(위치) HW=0.5(손바닥 뼈 비중) python3 palmfill.py 모델폴더/hero_game.json
import json, os, sys
import numpy as np
A = float(os.environ.get('PALM', 0.2)); R = float(os.environ.get('R', 0.28))
p = sys.argv[1]; M = json.load(open(p)); B = {b['name']: np.array(b['head']) for b in M['bones']}
body = [m for m in M['meshes'] if m['name'] == 'body'][0]; P = np.array(body['pos'])
names = [b['name'] for b in M['bones']]; SI = np.array(body['skinIndex']).reshape(-1, 4); SW = np.array(body['skinWeight']).reshape(-1, 4)
HW = float(os.environ.get('HW', 0.5))   # 손(손바닥) 뼈에 이만큼 이상 묶인 피부만: 손가락 뿌리는 빼기
idx, dd = [], []
for s, sgn in (('l', -1), ('r', 1)):
    h, I, K = B['hand_' + s], B['index_01_' + s], B['pinky_01_' + s]
    n = np.cross(I - h, K - h) * sgn; n /= np.linalg.norm(n)            # 손바닥 바깥쪽
    c = h + float(os.environ.get("AT", 0.78)) * ((I + K) / 2 - h)          # 손가락 끝이 닿는 자리(손목 0 ~ 손가락 뿌리 1)
    v = P - c; out = v @ n; inplane = np.linalg.norm(v - np.outer(out, n), axis=1)
    hw = (SW * (SI == names.index('hand_' + s))).sum(1)
    sel = np.where((out > -0.05) & (out < 0.35) & (inplane < R) & (hw >= HW))[0]
    for i in sel:
        w = 0.5 + 0.5 * np.cos(np.pi * inplane[i] / R)
        idx.append(int(i)); dd += list(np.round(n * A * w, 5))
    print(s, len(sel), 'verts')
body['morph']['palmfill'] = {'i': idx, 'd': [float(x) for x in dd]}
json.dump(M, open(p, 'w'), separators=(',', ':')); print('palmfill', len(idx), 'A', A, 'R', R)
