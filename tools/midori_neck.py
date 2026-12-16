# 미도리 목 늘이기(2026-12-17 미도리5, 사용자 "목이 너무 짧은 느낌")
# python3 tools/midori_neck.py <dy> <입력.json> <출력.json> [y0 y1]
#  y0(목 밑, 쇄골 위)~y1(턱 밑) 사이는 부드럽게 늘이고, y1 위(얼굴·머리)는 dy만큼 통째로 올림.
#  눈·눈썹·속눈썹·머리카락은 통째로 dy. 옷 파일(outfits/*.json)에도 같은 값으로 쓰면 목 둘레 옷(목폴라·목걸이)이 같이 늘어남
#  뼈: 머리 위쪽에 있는 뼈와 neck_01 끝을 dy만큼 올림. 게임 단위 1 ≈ 10.6cm(키 162cm)
import json,sys
dy=float(sys.argv[1]);src,out=sys.argv[2],sys.argv[3]
y0,y1=(float(sys.argv[4]),float(sys.argv[5])) if len(sys.argv)>5 else (5.9,6.55)
RIGID={'eyes','brows','lashes','hair'}
def f(y):
  if y<=y0:return 0.
  if y>=y1:return 1.
  t=(y-y0)/(y1-y0);return t*t*(3-2*t)
M=json.load(open(src))
for m in M['meshes']:
  r=m['name'] in RIGID
  m['pos']=[[p[0],p[1]+dy*(1. if r else f(p[1])),p[2]] for p in m['pos']]
if 'bones' in M:
  for b in M['bones']:
    if b['head'][1]>=y1-0.3:b['head'][1]+=dy;b['tail'][1]+=dy
    elif b['name']=='neck_01':b['tail'][1]+=dy
json.dump(M,open(out,'w'),separators=(',',':'))
