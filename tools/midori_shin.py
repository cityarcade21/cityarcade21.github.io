# 미도리 정강이 줄이기(2026-12-17 미도리9, 사용자 "왜이리 커보이나요" → 후보 C 선택: 무릎 높이/키 0.298 → 0.279, 케이 0.269)
# python3 tools/midori_shin.py <기준 몸.json> <무릎 비율> 파일…
#   기준 몸(고치기 전 midori_game.json)의 무릎(calf_l 머리)·발바닥 높이로 s를 구해, 무릎 아래 점 y를 무릎 쪽으로 s배 줄이고
#   몸 전체를 내려 발바닥을 그대로 둠. 모든 메시 점과 뼈(head·tail)에 같은 식. 파일에 shinK를 적어 두 번 들어가지 않게 함
import json,sys,numpy as np
ref,r,files=sys.argv[1],float(sys.argv[2]),sys.argv[3:]
R=json.load(open(ref));P=np.array(next(m for m in R['meshes'] if m['name']=='body')['pos'],float).reshape(-1,3)
y0=P[:,1].min();H=P[:,1].max()-y0;B={b['name']:b for b in R['bones']};knee=(B['calf_l']['head'][1]+B['calf_r']['head'][1])/2;L=knee-y0
s=r*(H-L)/(L*(1-r));dy=-L*(1-s);print('s=%.4f knee=%.4f dy=%.4f'%(s,knee,dy))
f=lambda y:np.where(y<knee,knee-(knee-y)*s,y)+dy
for fn in files:
  M=json.load(open(fn))
  if M.get('shinK'):print(fn,'이미 함');continue
  for m in M['meshes']:
    Q=np.array(m['pos'],float);flat=Q.ndim==1;Q=Q.reshape(-1,3);Q[:,1]=f(Q[:,1]);m['pos']=np.round(Q,5).flatten().tolist() if flat else np.round(Q,5).tolist()
  for b in M.get('bones',[]):
    for k in ('head','tail'):
      if b.get(k):b[k][1]=round(float(f(b[k][1])),5)
  M['shinK']=round(r,3);json.dump(M,open(fn,'w'),separators=(',',':'));print(fn,'ok')
