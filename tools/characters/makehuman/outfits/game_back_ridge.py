# 게임 모델 옷 조각의 뒤 가운데 솟은 이음 띠(폭 약 4cm, 1cm 솟음)를 폄 = 엉덩이 가운데 세로줄(2026-12-13 세리나 회색 비키니)
# 가운데 띠(|x|<W) 점의 앞뒤(z)를 같은 높이(±DY)의 띠 바깥 점(W<|x|<W+B) z 평균으로 맞춤. 좌우 한쪽만 있으면 그쪽 값
# python3 game_back_ridge.py <게임 모델.json> <조각> [W=0.07] [B=0.06] [DY=0.035] [Y0=0.3] [Y1=1.8]   뒤에 game_weld_normals.py로 법선을 다시 넣을 것
import json,sys,numpy as np
a=sys.argv;src,name=a[1],a[2];d=['0.07','0.06','0.035','0.3','1.8'];W,B,DY,Y0,Y1=[float(x) for x in (a[3:8]+d[len(a[3:8]):])]
M=json.load(open(src));m=[x for x in M['meshes'] if x['name']==name][0]
P=np.array(m['pos'],float);back=P[:,2]<0
E=P[back&(np.abs(P[:,0])>W)&(np.abs(P[:,0])<W+B)];Z=P[:,2].copy();n=0;mx=0
for i in np.where(back&(np.abs(P[:,0])<W)&(P[:,1]>Y0)&(P[:,1]<Y1))[0]:
  r=E[np.abs(E[:,1]-P[i,1])<DY]
  if not len(r):continue
  L,R=r[r[:,0]<0,2],r[r[:,0]>0,2];zb=np.mean([v.mean() for v in (L,R) if len(v)])
  mx=max(mx,abs(zb-P[i,2]));Z[i]=zb;n+=1
P[:,2]=Z;print('옮긴 점',n,'가장 많이(0.1m)',round(mx,3))
m['pos']=np.round(P,4).tolist();m.pop('n',None)
json.dump(M,open(src,'w'),separators=(',',':'))
