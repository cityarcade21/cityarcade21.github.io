# 게임 모델 옷 조각의 뒤 가운데 띠(|x|<W) 뼈 무게를 왼쪽·오른쪽이 서로 거울처럼 섞이게 함(2026-12-13 세리나 회색 비키니 엉덩이 가운데 세로 골)
#  가운데 선에서 왼다리·오른다리 무게가 갑자기 바뀌면 춤출 때 천이 그 선에서 접혀 골이 생김 → 가운데는 좌우 평균, 띠 가장자리로 갈수록 원래 무게
# python3 game_cloth_symw.py <게임 모델.json> <조각> [W=0.6] [Y0=0] [Y1=2] [ZMAX=-0.2]   단위 0.1m
import json,sys,numpy as np
from scipy.spatial import cKDTree
a=sys.argv;src,name=a[1],a[2];d=['0.6','0','2','-0.2'];W,Y0,Y1,ZM=[float(x) for x in (a[3:7]+d[len(a[3:7]):])]
M=json.load(open(src));NB=len(M['bones']);m=[x for x in M['meshes'] if x['name']==name][0];bn=[x['name'] for x in M['bones']]
sw=np.array([bn.index(n[:-2]+('_r' if n.endswith('_l') else '_l')) if n[-2:] in('_l','_r') else i for i,n in enumerate(bn)])
P=np.array(m['pos'],float);S=np.array(m['skinIndex']).reshape(-1,4);Wt=np.array(m['skinWeight'],float).reshape(-1,4);D=np.zeros((len(P),NB))
for k in range(4):np.add.at(D,(np.arange(len(P)),S[:,k]),Wt[:,k])
reg=(P[:,1]>Y0)&(P[:,1]<Y1)&(P[:,2]<ZM);band=reg&(np.abs(P[:,0])<W);src_i=np.where(reg)[0]
dd,j=cKDTree(P[src_i]).query(P[band]*[-1,1,1],k=4);w=1/(dd+0.01);w/=w.sum(1,keepdims=True)
Dm=(D[src_i][j]*w[...,None]).sum(1)[:,sw]                      # 거울 자리 무게(왼·오 뼈 바꿈)
t=1-np.abs(P[band,0])/W;al=(0.5*t*t*(3-2*t))[:,None];D[band]=(1-al)*D[band]+al*Dm
o=np.argsort(-D,1)[:,:4];V=np.take_along_axis(D,o,1);V/=V.sum(1,keepdims=True)
m['skinIndex']=o.ravel().tolist();m['skinWeight']=np.round(V,4).ravel().tolist()
json.dump(M,open(src,'w'),separators=(',',':'));print('좌우 섞은 점',int(band.sum()))
