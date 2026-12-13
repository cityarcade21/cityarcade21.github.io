# 아래 가리는 손 값 찾기(어려운 일 21): python3 stand_cro.py <S(rebuild_models.sh 폴더)> [사람들=0,1,2] [iters=300]
#  → 사람마다 LOG crofit <사람> <o> <점수>(crosearch.js CROFIT). 찾은 o는 stand_talk.py의 CRO 환경변수에 넣어 쓴다. 사람 셋 약 2~3분
#  env: KEYS=k0,k2(재는 키) · LEGS·LEAN(stand_talk 값) · SEEDS='[o0,o1,o2]'(그 값에서 다듬기) · PRE='window.CRODENSE=1;window.CROSIG=0.06'(촘촘히·작은 걸음) · TAG(동시에 돌릴 때 파일 이름)
#  CANDS='[o,..]'(사람 하나): 찾지 않고 점수만. DBG=1 관절 자리·몸까지 거리(cm), DBG=2 키·카메라별 보이는 선 수 / CHECK='[o0,o1,o2]' 키 5개 점수 / GEO=1 허벅지 사이 앞면 높낮이 표
import sys, os, json, subprocess
G = os.path.dirname(os.path.abspath(__file__)); S = os.path.abspath(sys.argv[1]); ps = [int(x) for x in (sys.argv[2] if len(sys.argv) > 2 else '0,1,2').split(',')]; it = int(sys.argv[3]) if len(sys.argv) > 3 else 300
os.makedirs(S + '/o', exist_ok=True); out = S + '/o/cro%s.json' % os.environ.get('TAG', '')
os.chdir(G); sys.path.insert(0, G); sys.argv = ['x', '..', out, 'render']
import stand_talk as V
V.M.BLKJS += open(G + '/crosearch.js').read()
ARM = [V.STC[i][1][0] for i in range(3)]
SEEDS = [dict(dy=y, dz=dz, tz=tz, c=c, c4=c, pa=pa, cl=-8, cf=10) for y, dz, tz, c, pa in ((0.5, 0.0, 0.0, -12, 80), (0.6, 0.03, 0.08, -10, 70), (0.45, 0.0, -0.06, -8, 85), (0.55, 0.05, 0.15, -12, 60))]
chk = json.loads(os.environ['CHECK']) if os.environ.get('CHECK') else None
fr = []
for p in ps:
    sa = 1 if ARM[p] == 'l' else -1; sd = [dict(s, dx=sa * 0.38 - 0.09 + s.get('dx', 0), tx=sa * 0.02) for s in SEEDS]
    if os.environ.get('CANDS'):
        for o in json.loads(os.environ['CANDS']): fr.append("(()=>{%s;window.CRODBG=%s;const r=CROCOST(%d,'%s',%s,%s);for(const k in r)if(typeof r[k]=='number')r[k]=+r[k].toFixed(3);console.log('LOG crochk %d '+JSON.stringify(r));return ''})()" % (os.environ.get('PRE', ''), os.environ.get('DBG', '0'), p, ARM[p], json.dumps(os.environ.get('KEYS', ','.join(V.K)).split(',')), json.dumps(o), p))
    elif os.environ.get('GEO'): fr.append("(()=>{window.CROPR=[-7,-16,1,-3,3,0.5];CROPROF(%d,'%s');return ''})()" % (p, ARM[p]))
    elif chk: fr.append("(()=>{window.CRODBG=%s;" % os.environ.get('DBG', '0') + "console.log('LOG crochk %d '+JSON.stringify(CROCOST(%d,'%s',%s,%s)));return ''})()" % (p, p, ARM[p], json.dumps(os.environ.get('KEYS', ','.join(V.K)).split(',')), json.dumps(chk[p])))
    if os.environ.get('SEEDS'): sd = [json.loads(os.environ['SEEDS'])[p]]   # 다듬기: 찾은 값에서 다시(PRE로 CROSIG·CRODENSE·CROCAMS)
    if not chk and not os.environ.get('CANDS') and not os.environ.get('GEO'): fr.append("(()=>{%s;CROFIT(" % os.environ.get('PRE', '') + "%d,'%s',%s,%s,%d,%d);return ''})()" % (p, ARM[p], json.dumps(os.environ.get('KEYS', 'k0').split(',')), json.dumps(sd), it, p + 1))
print(V.M.build('..', out, fr))
env = dict(os.environ, GD=G + '/../gallery', GNOSELF='1', MODELS='nude.json,nude.json,nude.json', MHDIRS=','.join(S + '/m/' + n for n in ('kei', 'bess', 'ser')), VW='540', VH='960')
R = os.path.abspath(G + '/../../../..')
r = subprocess.run(['node', 'group.js', R, S + '/o/cro' + os.environ.get('TAG', ''), out], env=env, capture_output=True, text=True)
print('\n'.join(l for l in (r.stdout + r.stderr).split('\n') if l.startswith(('LOG cro', 'E ', 'LOG crogap')) or 'Error' in l))
