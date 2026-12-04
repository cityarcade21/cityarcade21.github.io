# fist_bake.json 다시 만들기 (2026-12-04): 굳히기 전 모델로 가드 자세에서 주먹 쥔 손 피부를 꺼낸다(fight.js bakeHands).
# python3 rebake.py 굳히기전폴더 출력.json ['{"t3":0.06,"to":0.17}']   (굳히기 전 모델: NOBAKE=1 bash ../make_reel_hi.sh 폴더)
import json, os, subprocess, sys, tempfile
D = os.path.dirname(os.path.abspath(__file__)); tmp = tempfile.mkdtemp()
subprocess.run([sys.executable, os.path.join(D, 'reel2_frames.py'), tmp, 'keys'], check=True, capture_output=True)
g = json.load(open(os.path.join(tmp, 'reel.json')))[0]; o = g['o']; F = json.loads(o['post'][len('fight('):-len(',o)')])
f = json.loads(sys.argv[3]) if len(sys.argv) > 3 else {'t3': 0.06, 'to': 0.17}   # 2026-12-04 다듬기 4차: 엄지 끝을 손가락에 더 붙임(전에는 t3 0.12, to 0.2: 옆에서 보면 엄지 끝이 뾰족하게 주먹 아래로 나옴)
for s in 'LR': F[s]['f'] = f
o['yaw'] = 0; o.pop('pre', None); o['post'] = 'fight(' + json.dumps(F) + ',o);bakeHands()'   # 기존 방식 피부 계산(듀얼 쿼터니언 끔), 인물은 돌리지 않는다
json.dump([g], open(os.path.join(tmp, 'b.json'), 'w'))
r = subprocess.run([sys.executable, os.path.join(D, 'run.py'), os.path.join(tmp, 'b.json'), os.path.join(tmp, 'f')], env=dict(os.environ, VW='64', VH='64', EXTRA='yoga.js,fight.js', MHDIR=sys.argv[1], MODEL='hero_game.json'), capture_output=True, text=True)
line = [l for l in r.stdout.splitlines() if l.startswith('LOGBAKE')][-1]; open(sys.argv[2], 'w').write(line[len('LOGBAKE'):])
print('baked', {k: len(v) for k, v in json.loads(line[len('LOGBAKE'):]).items()}, f)
