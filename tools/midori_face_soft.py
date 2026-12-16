# 미도리 표정 부드럽게(2026-12-17 미도리5, 사용자 "표정이 너무 화나 보이는데 미묘한 듯한 무표정으로")
# python3 tools/midori_face_soft.py <입꼬리 올림 c> <아랫입술 넣기 p> <눈썹 안쪽 올림 b> <입력.json> <출력.json>
#  게임 모델(목 늘인 뒤, chars/midori/midori_game.json) 기준 좌표. 값 단위는 게임 단위(1 ≈ 10.6cm)
#  c: 입꼬리(x ±CX, y CY) 둘레를 위로 / p: 아랫입술 가운데를 뒤·위로 / b: 눈썹 안쪽 끝을 위로(미간이 풀려 덜 찡그려 보임)
import json,sys,math
c,p,b=map(float,sys.argv[1:4]);src,out=sys.argv[4],sys.argv[5]
CX,CY,LY=0.19,7.02,6.94   # 입꼬리, 아랫입술 가운데 높이(목 +0.3 반영한 지금 모델 기준)
M=json.load(open(src))
def g(d,r):return math.exp(-(d/r)**2)
for m in M['meshes']:
  if m['name']=='body':
    P=m['pos']
    for q in P:
      if q[2]<0.7 or abs(q[0])>0.45 or not 6.75<q[1]<7.2:continue
      w=g(math.hypot(abs(q[0])-CX,q[1]-CY),0.09);q[1]+=c*w
      w2=g(q[0],0.16)*g(q[1]-LY,0.06)*(1 if q[1]<CY else 0);q[2]-=p*w2;q[1]+=p*0.4*w2
  if m['name']=='brows':
    for q in m['pos']:
      w=max(0.,1-abs(q[0])/0.3);q[1]+=b*w
json.dump(M,open(out,'w'),separators=(',',':'))
