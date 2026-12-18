# 미도리 기본 얼굴 C(댄스 FACE0, 2026-12-18 미도리13 사용자 선택)를 Room1009·카지노용 한 벌 모델에 굽는다(2026-12-18 미도리14, 사용자 "전체다 적용하라고 했는데").
# 댄스는 midori_game.json의 표정 morph로 FACE0를 실행 때 넣지만, 한 벌 모델(kbx·kal·brasuit·turtleneck·suit·officer)은 morph가 없어 화난 기본 얼굴이었음.
# python3 tools/midori_face_bake.py   → 몸·눈썹·속눈썹 점에 FACE0 값만큼 morph 이동을 더하고 파일에 face0를 적어 두 번 적용을 막음
# FACE0 값은 dance/index.html의 const FACE0={midori:{…}}에서 읽음(바꾸면 git에서 굽기 전 파일로 되돌린 뒤 다시)
import json,re,numpy as np
s=open('dance/index.html').read();W=json.loads(re.sub(r'([:,\[]\s*)(-?)\.(\d)',r'\g<1>\g<2>0.\3',re.search(r'const FACE0=\{midori:(\{[^}]*\})\}',s).group(1)))
G=json.load(open('chars/midori/midori_game.json'));gm={m['name']:m for m in G['meshes'] if 'morph' in m}
for f in ['kbx','kal','brasuit','turtleneck','suit','officer']:
  p=f'chars/midori/{f}_game.json';M=json.load(open(p))
  if M.get('face0'):print(p,'이미 구움');continue
  for m in M['meshes']:
    g=gm.get(m['name'])
    if not g:continue
    A=np.array(g['pos'],float).reshape(-1,3);P=np.array(m['pos'],float).reshape(-1,3);assert A.shape==P.shape and np.abs(A-P).max()<1e-3,(p,m['name'])
    for k,v in W.items():
      U=g['morph'].get(k)
      if not U or not v:continue
      I=np.array(U['i']);D=np.array(U['d'],float).reshape(-1,3);np.add.at(P,I,D*v)
    m['pos']=np.round(P,4).tolist()
  M['face0']=W;json.dump(M,open(p,'w'),separators=(',',':'));print(p,'구움')
