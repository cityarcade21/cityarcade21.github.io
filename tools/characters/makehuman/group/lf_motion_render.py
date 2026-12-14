# 롱폼 모션 영상 프레임 찍기(2026-12-13 단셀6). python3 lf_motion_render.py <스크래치 S> <5|10> [시험 시각들 t1,t2..]
# 모델은 rebuild_models.sh <S> + dress.py(케이 cocktail.json), 목소리 <S>/v<판>(lf_motion.py lines → tts.py), 시간표 <S>/m<판>.json(lf_motion.py meta)
# 옷 입은 장면(옥상·벤치)과 맨몸 장면을 따로 묶고, 600~700장씩 나눠 group.js 4개를 동시에 돌림 → <S>/mo<판>/fr/f_<번호>.png(1920×880)
import json, sys, os, subprocess, glob, shutil
from concurrent.futures import ThreadPoolExecutor
G = os.path.dirname(os.path.abspath(__file__)); MH = os.path.dirname(G); R = os.path.abspath(MH + '/../../..')
S, V = sys.argv[1], sys.argv[2]; TEST = sys.argv[3] if len(sys.argv) > 3 else None
VW, VH = os.environ.get('VW', '1920'), os.environ.get('VH', '880'); NP = int(os.environ.get('NP', '4'))
m = json.load(open(f'{S}/m{V}.json')); FPS = 24; O = f'{S}/mo{V}' + ('t' if TEST else '') + os.environ.get('OUTSUF', '')
os.makedirs(O, exist_ok=True)
def seg_at(t): return [s for s in m['segs'] if s['t0'] <= t + 1e-9][-1]
NUDE = (f'{S}/m/kei,{S}/m/bess,{S}/m/ser,{R}/chars/pixie,{R}/chars/deepdark', 'nude.json,nude.json,nude.json,pixie_game.json,deepdark_game.json')
CLO = (f'{R}/chars/kay,{R}/chars/bess,{R}/chars/ember,{R}/chars/pixie,{R}/chars/deepdark', 'hero_game.json,hero_game.json,ember_game.json,pixie_game.json,deepdark_game.json')   # 케이는 게임 기본 옷(2026-12-14 단셀10 사용자). 예전 칵테일: KCOCKTAIL=1
if os.environ.get('KCOCKTAIL') == '1': CLO = (f'{S}/m/kei,' + CLO[0].split(',', 1)[1], 'cocktail.json,' + CLO[1].split(',', 1)[1])
if TEST:
    ts = [float(x) for x in TEST.split(',')]; jobs = {}
    for t in ts: jobs.setdefault(seg_at(t)['clothed'], []).append(t)
    jobs = [(cl, ','.join('%.4f' % t for t in v), None) for cl, v in jobs.items()]
else:
    jobs = []; f0 = int(round(m['title'] * FPS)); cur = None
    for f in range(f0, m['nf']):
        sg = seg_at(f / FPS); key = sg['clothed']
        if cur is None or key != cur[0] or (f - cur[1] >= 600 and sg['beat'] == 0 and abs(sg['t0'] - f / FPS) < 1 / FPS) or f - cur[1] >= 720:
            if cur: jobs.append((cur[0], '%d:%d' % (cur[1], f), cur[1]))
            cur = [key, f]
    jobs.append((cur[0], '%d:%d' % (cur[1], m['nf']), cur[1]))
FX = ['fx_ep2.js', 'fx_ep3.js', 'wrist.js', 'gest_hands.js', 'wake.js', 'haircol.js', 'fx_ep1n.js', 'selfie.js', 'lf_sets.js']
HELPX = ''.join(open(f'{G}/{x}').read() + '\n' for x in FX) + 'window.THREE=window.THREE||__S.T;\n' + open(MH + '/../mouth.js').read() + '\n' + open(G + '/gmouth.js').read()
HELPX += "\nwindow.GMID={3:'pixie',4:'deepdark',1:'bess',2:'ember',0:'kay'};\n"
HELPX += '\n' + open(R + '/tools/characters/pose_mh.js').read().replace('const MH={', 'window.MH_LIB={', 1).replace('module.exports={MH,BONES,mirrorMH};', 'window.mirrorMH=mirrorMH;') + '\n'   # MakeHuman 자료실 포즈(단셀8)
HELPX += '\n' + open(R + '/dance/hips.js').read().replace('window.DanceHips={pose,HIPS,prep};', 'window.DanceHips={pose,HIPS,prep,kayShake};') + '\n'   # 엉덩이 춤 패치(메인 게임 승인판)
HX = O + '/helpx.js'; open(HX, 'w').write(HELPX)
def run(j):
    k, (cl, sel, f0) = j; P = f'{O}/j{k}'
    subprocess.run(['python3', G + '/lf_motion.py', V, 'frames', f'{S}/v{V}', P + '.json', sel], check=True, capture_output=True)
    subprocess.run(['python3', G + '/mk_ep1.py', MH, P + '.json', P + 's.json'], check=True, env=dict(os.environ, HELPX='', HELPXF=HX))
    subprocess.run(['python3', G + '/selfie.py', '--async', P + 's.json'], check=True)
    sp = json.load(open(P + 's.json')); sp['shots'] = [x.replace('(()=>{PLACE', '(async()=>{PLACE', 1) if 'await ' in x else x for x in sp['shots']]; json.dump(sp, open(P + 's.json', 'w'))
    D, M = CLO if cl else NUDE
    with open(P + '.log', 'w') as lg:
        subprocess.run(['node', G + '/group.js', R, P + '/q', P + 's.json'], cwd=G, stdout=lg, stderr=subprocess.STDOUT,
                       env=dict(os.environ, GNOSELF='1', GD=MH + '/gallery', MHDIRS=D, MODELS=M, VW=VW, VH=VH))
    return k, len(glob.glob(P + '/q_*.png'))
if os.environ.get('RANGE'):   # 구간만 찍기(예: RANGE=2809:3274, 2026-12-13 단셀7 춤 장면만). 4묶음으로 나눠 동시에
    r0, r1 = map(int, os.environ['RANGE'].split(':')); st = max(1, (r1 - r0 + NP - 1) // NP)
    jobs = [(seg_at(a_ / FPS)['clothed'], '%d:%d' % (a_, min(r1, a_ + st)), a_) for a_ in range(r0, r1, st)]
if os.environ.get('ONLY'): jobs = [j for j in jobs if j[1] in os.environ['ONLY'].split(',')]   # 일부 묶음만 다시 찍기(예: ONLY=4415:4482)
for k in range(len(jobs)): os.makedirs(f'{O}/j{k}', exist_ok=True)
print('jobs', [(j[0], j[1]) for j in jobs], flush=True)
with ThreadPoolExecutor(NP) as ex:
    for k, n in ex.map(run, enumerate(jobs)): print('job', k, 'frames', n, flush=True)
os.makedirs(O + '/fr', exist_ok=True)
for k, (cl, sel, f0) in enumerate(jobs):
    fs = sorted(glob.glob(f'{O}/j{k}/q_*.png'), key=lambda f: int(f.split('_')[-1][:-4]))
    for j, f in enumerate(fs):
        dst = f'{O}/fr/f_%05d.png' % (f0 + j if f0 is not None else j)
        if TEST: dst = f'{O}/fr/t_{k}_{j}.png'
        if os.path.lexists(dst): os.remove(dst)
        os.symlink(f, dst)
os.system(f"grep -hE '^E |Error|LOG' {O}/j*.log | sort | uniq -c | head -8")
print('done', O)
