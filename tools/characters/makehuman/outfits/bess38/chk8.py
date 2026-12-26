# 점검표 재기(게임 베스 skin): 오른쪽 가슴(x>0) 옆 단면으로 꼭지(가장 앞 점)·윗극·밑주름, 1단위=10cm
import json,sys,numpy as np
for f in sys.argv[1:]:
  M=json.load(open(f));m=[x for x in M['meshes'] if x['name']=='skin'][0]
  P=np.array(m['pos'],float).reshape(-1,3)
  B=P[(P[:,0]>.3)&(P[:,0]<1.8)&(P[:,1]>3.2)&(P[:,1]<5.4)]
  t=B[np.argmax(B[:,2])]  # 가장 앞 점=꼭지 자리
  # 꼭지 x 근처 세로 띠의 앞 윤곽 z(y)
  S=P[(np.abs(P[:,0]-t[0])<.12)&(P[:,2]>0)]
  ys=np.arange(3.0,5.8,.05);z=np.array([S[np.abs(S[:,1]-y)<.04][:,2].max() if (np.abs(S[:,1]-y)<.04).any() else np.nan for y in ys])
  # 가슴벽 선: 위(5.5)와 아래(3.2) 점을 잇는 직선, 덩어리 = 선보다 .08 넘게 나온 곳
  zw=np.interp(ys,[ys[0],ys[-1]],[z[0],z[-1]]); on=np.where(z-zw>.08)[0]
  top,bot=ys[on.max()],ys[on.min()]
  up=(top-t[1]);lo=(t[1]-bot)
  # 윗극 곧음: 꼭지~위끝 사이 윤곽이 직선보다 볼록한 정도(cm, +면 부풂)
  k=(ys>t[1])&(ys<top);line=np.interp(ys[k],[t[1],top],[t[2],np.interp(top,ys,z)]);conv=np.nanmax(z[k]-line)*10
  # 위팔 가운데 높이
  nm=[b['name'] for b in M['bones']];hb=lambda n:np.array(M['bones'][nm.index(n)]['head'])
  ua=(hb('upperarm_r')[1]+hb('lowerarm_r')[1])/2 if 'upperarm_r' in nm else np.nan
  notch=hb('neck_01') if 'neck_01' in nm else np.full(3,np.nan)
  print(f.split('/')[-1],f"위:아래 {up/(up+lo)*100:.0f}:{lo/(up+lo)*100:.0f}  윗극 부풂 {conv:.1f}cm  꼭지 높이-위팔가운데 {(t[1]-ua)*10:+.1f}cm  꼭지-가운데선 {t[0]*10:.1f}cm(사이 {t[0]*20:.1f})  목패임-꼭지 {np.linalg.norm(notch-t)*10:.1f}cm  앞으로 {(t[2]-np.interp(t[1],ys,zw))*10:.1f}cm  밑주름-꼭지 {lo*10:.1f}cm")
