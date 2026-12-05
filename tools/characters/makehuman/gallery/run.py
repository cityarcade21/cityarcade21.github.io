# 20컷 찍기: python3 run.py [shots.json] [출력 접두어]
# 저장소 맨 위의 lib/three.min.js와 ../preview_v2/hero_v2.json을 쓴다. playwright(node) 필요.
import json,subprocess,sys,os
D=os.path.dirname(os.path.abspath(__file__))
REPO=os.path.abspath(os.path.join(D,'../../../..'))
MH=os.path.abspath(os.environ.get('MHDIR') or os.path.join(D,'../preview_v2'))
shots=json.load(open(sys.argv[1] if len(sys.argv)>1 else os.path.join(D,'shots.json')))
out=os.path.abspath(sys.argv[2] if len(sys.argv)>2 else 'shot')
H=open(os.path.join(D,'helpers.js')).read().replace("setPose(P);","if(o.pre)eval(o.pre);enhance();if(typeof P.face=='string')P.face=FACES[P.face];setPose(P);if(o.hl)hand('l',o.hl);else hand('l','relax');if(o.hr)hand('r',o.hr);else hand('r','relax');",1)
H=open(os.path.join(D,'enh.js')).read()+H
for e in filter(None,os.environ.get('EXTRA','').split(',')): H+=open(os.path.join(D,e)).read()  # 예: EXTRA=yoga.js 또는 EXTRA=yoga.js,fight.js
DUO=os.environ.get('DUO')   # 둘째 인물: 폴더/모델.json,x,z,yaw (MHDIR 기준, duo.js)
if DUO: H+=open(os.path.join(D,'duo.js')).read()   # 여러 명은 ; 로 나눔(키 B, C, ...)
spec=[H+";mood('night');"+('Promise.all(['+','.join(f"loadDuo({json.dumps(q.split(',')[0])},{q.split(',')[1]},{q.split(',')[2]},{q.split(',')[3]},{json.dumps('BCDE'[i])})" for i,q in enumerate(DUO.split(';')))+'])' if DUO else '')]+[f"mood({json.dumps(s.get('mood','night'))});snap({json.dumps(s['P'])},{json.dumps(s.get('o',{}))})" for s in shots]
env=dict(os.environ,VW=os.environ.get('VW','720'),VH=os.environ.get('VH','1080'))
sp=out+'_spec.json'; open(sp,'w').write(json.dumps(spec))   # 인자로 넘기면 약 130KB(장면 90장쯤)에서 OSError라 파일로 넘긴다(2026-12-04)
subprocess.run(['node',os.path.join(D,'gallery.js'),REPO,MH,out,os.environ.get('MODEL','hero_v2.json'),'@'+sp],env=env,check=True)
# 첫 장(_0000)은 준비용이라 버리고, _0001부터가 shots 순서다
