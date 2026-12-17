# 미도리 아랫입술 얇게(2026-12-17 미도리5, 사용자 "아랫입술 얇게")
# python3 tools/midori_lip_thin.py <남길 두께 비율 s 0~1> <입력.json> <출력.json>
#  아랫입술(입 선 YM ~ 입술 아래끝 YB)을 입 선 쪽으로 s배로 눌러 얇게 하고, 앞으로 나온 만큼도 같은 비율로 뒤로 넣음.
#  입술 아래(턱 쪽 FALL)는 부드럽게 따라 올라감. 입술 그림은 점을 따라 같이 줄어듦. 좌표는 목 +0.3 뒤 게임 모델 기준
import json,sys,math
s=float(sys.argv[1]);src,out=sys.argv[2],sys.argv[3]
YM,YB,FALL,XR,ZF=6.895,6.69,0.08,0.24,1.0   # 입 선·아랫입술 아래끝(입술 그림 빨강으로 잼)
M=json.load(open(src));b=next(m for m in M['meshes'] if m['name']=='body')
for q in b['pos']:
  if q[2]<ZF or abs(q[0])>0.4 or not YB-FALL<q[1]<YM:continue
  wx=math.exp(-(q[0]/XR)**4)
  if q[1]>=YB:ny=YM+(q[1]-YM)*s;wz=1.
  else:t=(q[1]-(YB-FALL))/FALL;t=t*t*(3-2*t);ny=q[1]+(YB-YM)*(s-1)*t;wz=t
  q[1]+= (ny-q[1])*wx
  q[2]-= (1-s)*0.5*max(0.,q[2]-1.25)*wx*wz
json.dump(M,open(out,'w'),separators=(',',':'))
