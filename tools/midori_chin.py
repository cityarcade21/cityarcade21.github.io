# 미도리 턱 짧게(2026-12-17 미도리5, 사용자 "턱 조금 짧게")
# python3 tools/midori_chin.py <올림 dc> <입력.json> <출력.json>
#  턱끝(앞 y 6.5~6.6)을 dc만큼 올리고, 아랫입술 밑(6.69)과 목(6.3)으로 갈수록 0. 좌표는 목 +0.3 뒤 게임 모델 기준(1 ≈ 10.6cm)
import json,sys,math
dc=float(sys.argv[1]);src,out=sys.argv[2],sys.argv[3]
M=json.load(open(src));b=next(m for m in M['meshes'] if m['name']=='body')
def sm(t):t=min(1.,max(0.,t));return t*t*(3-2*t)
for q in b['pos']:
  if q[2]<0.2 or abs(q[0])>0.8 or not 6.3<q[1]<6.69:continue
  w=sm((q[1]-6.3)/0.2) if q[1]<6.5 else (1. if q[1]<6.6 else 1-sm((q[1]-6.6)/0.09))
  q[1]+=dc*w*math.exp(-(q[0]/0.5)**2)*sm((q[2]-0.2)/0.5)
json.dump(M,open(out,'w'),separators=(',',':'))
