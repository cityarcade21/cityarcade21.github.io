# 게임 모델 옷 조각의 뒤 가운데 이음매 띠(|x|<W)를 양옆 천에 맞춰 폄(2026-12-13 세리나 회색 비키니 엉덩이 가운데 세로선)
#  원인: 이음매 골을 줄인 뒤에도 띠 안에 뒤집힌 면·옆으로 선 가는 면이 남아, 양면 그리기에서 뒷면 빛(무대 분홍빛)을 받아 선으로 보였음
#  ① 띠 점의 자리(법선 쪽)·뼈 무게·법선을 띠 바로 바깥(W~W+B) 왼쪽·오른쪽 점에서 받아 옴(높이 가까운 점일수록, 띠에 가까운 점일수록 많이; 왼·오 반반)
#  ② 띠에 닿은 면 중 법선이 반대로 뒤집힌 면은 도는 방향을 바꿈  ③ 조각 전체 법선 n을 다시 넣음(띠에 닿은 면은 빼고 계산, 띠 점은 ①의 값)
# python3 game_seam_flat.py <게임 모델.json> <조각> [W=0.08] [B=0.2] [Y0=0] [Y1=1.8] [ZMAX=0.2]   단위 0.1m. 맨 마지막에 돌릴 것(game_weld_normals.py를 뒤에 또 돌리면 ③이 지워짐)
import json,sys,numpy as np
a=sys.argv;src,name=a[1],a[2];d=['0.08','0.2','0','1.8','0.2'];W,B,Y0,Y1,ZM=[float(x) for x in (a[3:8]+d[len(a[3:8]):])]
M=json.load(open(src));NB=len(M['bones']);m=[x for x in M['meshes'] if x['name']==name][0]
P=np.array(m['pos'],float);I=np.array(m['idx']).reshape(-1,3);S=np.array(m['skinIndex']).reshape(-1,4);Wt=np.array(m['skinWeight'],float).reshape(-1,4);D=np.zeros((len(P),NB))
for k in range(4):np.add.at(D,(np.arange(len(P)),S[:,k]),Wt[:,k])
reg=(P[:,1]>Y0)&(P[:,1]<Y1)&(P[:,2]<ZM);band=reg&(np.abs(P[:,0])<W);tb=band[I].any(1)
def normals(P,use):                                           # 같은 자리 점끼리 묶은 넓이 무게 법선
  _,inv=np.unique(np.round(P*500).astype(int),axis=0,return_inverse=True);inv=inv.ravel();acc=np.zeros((inv.max()+1,3))
  fn=np.cross(P[I[:,1]]-P[I[:,0]],P[I[:,2]]-P[I[:,0]]);fn[~use]=0
  for k in range(3):np.add.at(acc,inv[I[:,k]],fn)
  N=acc[inv];return N/(np.linalg.norm(N,axis=1,keepdims=True)+1e-12)
N=normals(P,~tb);z0=np.linalg.norm(N,axis=1)<.5;N[z0]=normals(P,np.ones(len(I),bool))[z0]   # 띠 면에만 닿은 점은 전체 면으로
ok=~z0
out=np.where(reg&(np.abs(P[:,0])>=W)&(np.abs(P[:,0])<W+B)&ok)[0];SY,SX=0.07,0.05;n=0;mx=0;P0=P.copy()
for i in np.where(band)[0]:
  w=np.exp(-((P[out,1]-P0[i,1])**2+(P[out,2]-P0[i,2])**2)/SY**2-((np.abs(P[out,0])-W)/SX)**2);L=P[out,0]<0;wl,wr=w[L].sum(),w[~L].sum()
  if wl<1e-3 or wr<1e-3:continue                              # 한쪽에 받을 점이 없으면 그대로
  t=(P[i,0]+W)/(2*W);w=np.where(L,w/wl*(1-t),w/wr*t)           # 띠 안 자리에 따라 왼쪽에서 오른쪽으로 고르게 넘어감
  v=(w[:,None]*N[out]).sum(0);v/=np.linalg.norm(v)+1e-12;q=(w[:,None]*P[out]).sum(0);dz=(q-P0[i])@v   # 양옆을 이은 면까지 법선 쪽으로만 옮김(가랑이 밑처럼 굽은 곳도)
  mx=max(mx,abs(dz));P[i]=P0[i]+v*dz;D[i]=(w[:,None]*D[out]).sum(0);N[i]=v;n+=1
fn=np.cross(P[I[:,1]]-P[I[:,0]],P[I[:,2]]-P[I[:,0]]);fl=tb&((fn*N[I].mean(1)).sum(1)<0);I[fl]=I[fl][:,[0,2,1]]
o=np.argsort(-D,1)[:,:4];V=np.take_along_axis(D,o,1);V/=V.sum(1,keepdims=True)
m['pos']=np.round(P,4).tolist();m['idx']=I.ravel().tolist();m['skinIndex']=o.ravel().tolist();m['skinWeight']=np.round(V,4).ravel().tolist();m['n']=np.round(N,3).ravel().tolist()
json.dump(M,open(src,'w'),separators=(',',':'));print('편 점',n,'가장 많이(0.1m)',round(float(mx),3),'/ 방향 바꾼 면',int(fl.sum()),'/ 띠에 닿은 면',int(tb.sum()))
