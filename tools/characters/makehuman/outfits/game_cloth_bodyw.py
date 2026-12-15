# 게임 모델 옷 조각의 뼈 무게를 그 인물 몸(body)의 가까운 점 K개 무게로 바꿈(케이 몸 기준 무게를 옮겨 온 옷이 춤출 때 살 속에 묻히지 않게, 2026-12-13 세리나 회색 비키니)
# python3 game_cloth_bodyw.py <게임 모델.json> <조각> [K=8] [A=1] [R0=0.08] [R1=0.2]   A: 몸 무게 섞는 정도(1 = 전부 몸 무게). 가장 가까운 몸 점이 R0보다 멀면 덜 섞고 R1부터는 원래 무게(몸 면을 지운 옷 속). 뒤에 game_weight_smooth.py로 옷 면을 따라 고르게 펼 것
import json,sys,numpy as np
from scipy.spatial import cKDTree
src,name=sys.argv[1:3];K=int(sys.argv[3]) if len(sys.argv)>3 else 8;A=float(sys.argv[4]) if len(sys.argv)>4 else 1;R0=float(sys.argv[5]) if len(sys.argv)>5 else 0.08;R1=float(sys.argv[6]) if len(sys.argv)>6 else 0.2
M=json.load(open(src));NB=len(M['bones']);m=[x for x in M['meshes'] if x['name']==name][0];b=[x for x in M['meshes'] if x['name']=='body'][0]
def dense(x):
  S=np.array(x['skinIndex']).reshape(-1,4);W=np.array(x['skinWeight'],float).reshape(-1,4);D=np.zeros((len(S),NB))
  for k in range(4):np.add.at(D,(np.arange(len(S)),S[:,k]),W[:,k])
  return D
BP=np.array(b['pos'],float);BD=dense(b);P=np.array(m['pos'],float);D=dense(m)
d,j=cKDTree(BP).query(P,k=K);w=1/(d+0.02);w/=w.sum(1,keepdims=True)
a=(A*np.clip((R1-d[:,0])/(R1-R0),0,1))[:,None];D=a*(BD[j]*w[...,None]).sum(1)+(1-a)*D;print('몸 무게 쓴 점(반 넘게)',(a[:,0]>.5).sum())
o=np.argsort(-D,1)[:,:4];W=np.take_along_axis(D,o,1);W/=W.sum(1,keepdims=True)
m['skinIndex']=o.ravel().tolist();m['skinWeight']=np.round(W,4).ravel().tolist()
json.dump(M,open(src,'w'),separators=(',',':'));print('몸 무게로 바꿈',len(P),'점, 가장 먼 몸 점(0.1m)',round(d[:,0].max(),3))
