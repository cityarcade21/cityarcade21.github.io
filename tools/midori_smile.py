# 미도리 살짝 환하게(2026-12-17 미도리7, 사용자 "풀이 죽어 있는 표정 → 살짝만 환한 표정")
# python3 tools/midori_smile.py <입꼬리 올림 u> <입력.json> <출력.json> [볼 올림 k=u*.4]
#  입꼬리(x ±CX, y YM 입 선)를 위·뒤로, 볼(입꼬리 위 바깥)을 조금 위로. 좌표는 목 +0.3 뒤 모델 기준(게임·고화질 같음, 1 ≈ 10.6cm)
import json,sys,math
u=float(sys.argv[1]);src,out=sys.argv[2],sys.argv[3];k=float(sys.argv[4]) if len(sys.argv)>4 else u*.4
CX,YM,R,RK=0.2,6.895,0.085,0.13
M=json.load(open(src));b=next(m for m in M['meshes'] if m['name']=='body')
g=lambda d,r:math.exp(-(d/r)**2)
for q in b['pos']:
  if q[2]<0.7 or abs(q[0])>0.5 or not 6.7<q[1]<7.2:continue
  w=g(math.hypot(abs(q[0])-CX,(q[1]-YM)*1.2),R);wk=g(math.hypot(abs(q[0])-CX*1.25,q[1]-(YM+0.17)),RK)
  dy=u*w+k*wk;q[1]+=dy;q[2]-=0.25*u*w
json.dump(M,open(out,'w'),separators=(',',':'))
