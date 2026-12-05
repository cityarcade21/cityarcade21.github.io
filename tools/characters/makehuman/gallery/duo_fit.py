# 둘이 나오는 장면에서 케이 주먹이 유키 얼굴(바디샷은 배)에 닿도록 유키 자리 보정값을 잰다 (2026-12-05, 사용자: 펀치가 얼굴에 더 정확히 닿게)
# python3 duo_fit.py 장면폴더 유키yaw(도) [이전 보정 json]  → 장면폴더/off.json. 먼저 reel2_frames.py(DUO=1)로 reel.json을 만들고, 환경변수 DUO·MHDIR·MODEL은 run.py와 같게 준다.
import json, math, os, subprocess, sys
d, yaw = sys.argv[1], math.radians(float(sys.argv[2])); prev = json.load(open(sys.argv[3])) if len(sys.argv) > 3 else {}
kinds = os.environ['KINDS'].split(','); s = json.load(open(d + '/reel.json')); SUB = int(os.environ.get('SUB', '2'))
hits = [int(l.split()[0]) for l in open(d + '/hits.txt')]; out = [s[0]]
for h, kd in zip(hits, kinds):   # 옆에서 들어오는 펀치(훅·바디)는 앞뒤 여러 장을 재서 주먹이 유키 정면을 지나는 장을 고른다
    for i in [h * SUB]:
        x = json.loads(json.dumps(s[i])); x['o']['post'] += ';' + os.environ.get('FIT_JS', '') + ';duolog("%d_%d")' % (h, i); out.append(x)   # FIT_JS: 얼굴·배 기준점 바꾸기(예: window.DUO_FACE=[0,0.7,1.0])
json.dump(out, open(d + '/fit.json', 'w'))
r = subprocess.run(['python3', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'run.py'), d + '/fit.json', d + '/fit'], env=dict(os.environ, VW='90', VH='160'), capture_output=True, text=True)
for f in os.listdir(d):
    if f.startswith('fit_') and f.endswith('.png'): os.remove(os.path.join(d, f))
if 'LOGD' not in r.stdout: print('측정 실패', r.stdout[-300:], r.stderr[-600:])
off = {}; best = {}
for l in r.stdout.splitlines():
    if not l.startswith('LOGD'): continue
    q = json.loads(l[5:]); h, i = map(int, q['tag'].split('_')); kd = kinds[hits.index(h)]
    K = q['kr'] if kd in ('cross', 'upper', 'rhook', 'big') else q['kl']; Tg = q['yb'] if kd == 'body' else q['yf']
    w = [(K[j] - Tg[j]) * 10 for j in range(3)]   # 세계 좌표 차이(모델 단위)
    lx = w[0] * math.cos(yaw) - w[2] * math.sin(yaw); lz = w[0] * math.sin(yaw) + w[2] * math.cos(yaw)   # 유키 기준(왼쪽, 앞)
    if h not in best or abs(lx) < abs(best[h][1]): best[h] = (i, lx, w[1], lz, kd)
for h, (i, lx, wy, lz, kd) in best.items():
    p0 = prev.get(str(h), [0, 0, 0, 0]); o = [p0[0] + lx, p0[1] + wy, p0[2] + lz - 0.25]   # 주먹 마디가 살에 2.5cm쯤 못 미친 자리
    off[h] = [round(max(-1.8, min(1.8, o[0])), 2), round(max(float(os.environ.get('FIT_YMIN', '-2.4')), min(0.6, o[1])), 2), round(max(-2.5, min(4.5, o[2])), 2), round(i / SUB - h, 1)]   # 넷째 값: 닿는 장이 hits보다 몇 장 늦은지
    print(h, kd, 'need', [round(v, 2) for v in (lx, wy, lz)], '->', off[h])
json.dump(off, open(d + '/off.json', 'w'))
