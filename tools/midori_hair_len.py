# 미도리 머리 길이 줄이기(2026-12-17 미도리11, 사용자 후보 C: 머리끝 허리 위, y 0.83 → 2.5)
# 목(y 5.5) 아래 머리카락 점을 같은 비율로 위로 당김: y' = 5.5 − (5.5 − y)·k, k = (5.5−2.5)/(5.5−0.83)
# python3 tools/midori_hair_len.py [모델 파일…]   기본: chars/midori/*_game.json 전부. 파일에 hairLen 표시가 있으면 건너뜀(두 번 돌려도 안전)
import json,sys,glob,os
R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
Ys,B0,NB=5.5,0.83,2.5;k=(Ys-NB)/(Ys-B0)
for f in sys.argv[1:] or sorted(glob.glob(R+'/chars/midori/*_game.json')):
  d=json.load(open(f))
  if d.get('hairLen'):print('건너뜀',f);continue
  h=[m for m in d.get('meshes',[]) if m['name']=='hair']
  if not h:continue
  for m in h:m['pos']=[[p[0],round(Ys-(Ys-p[1])*k,5) if p[1]<Ys else p[1],p[2]] for p in m['pos']]
  d['hairLen']=NB;json.dump(d,open(f,'w'),separators=(',',':'));print('줄임',f)
