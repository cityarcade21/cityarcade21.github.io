# 게임 옷 조각에서 그림(UV) 이음매를 가로지르는 면을 고침(2026-12-13 세리나비키니4: 장교 군복 등 가운데 지그재그 금)
#  원인: 면 수를 줄일 때 서로 다른 그림 섬의 점이 한 삼각형으로 묶여, 그 면이 그림판을 가로질러 단추·벨트 색까지 끌어와 가는 줄로 보임
#  고침: 그림 위 변 길이/실제 변 길이가 보통(가운데값)의 K배를 넘는 면을 찾아, 세 점을 새로 만들고, 멀쩡한 이웃 면의 그림 자리를 이 면까지 이어 붙임(무늬가 이어짐)
# python3 game_uv_seam_fix.py <chars/kay/outfits/옷.json> <조각> [K=6]   (값만 보려면 K 뒤에 dry)
import json,sys,numpy as np
src,name=sys.argv[1],sys.argv[2];K=float(sys.argv[3]) if len(sys.argv)>3 else 6;dry=len(sys.argv)>4
M=json.load(open(src));m=[x for x in M['meshes'] if x['name']==name][0]
P=np.array(m['pos'],float);U=np.array(m['uv'],float);I=np.array(m['idx']).reshape(-1,3)
def ratio(a,b):return np.linalg.norm(U[I[:,a]]-U[I[:,b]],axis=1)/(np.linalg.norm(P[I[:,a]]-P[I[:,b]],axis=1)+1e-6)
R=np.stack([ratio(0,1),ratio(1,2),ratio(2,0)],1);med=np.median(R);bad=R.max(1)>K*med
print(name,'면',len(I),'가운데값',round(float(med),4),'가로지르는 면',int(bad.sum()))
if dry or not bad.any():sys.exit()
from scipy.spatial import cKDTree
fn=np.cross(P[I[:,1]]-P[I[:,0]],P[I[:,2]]-P[I[:,0]]);fn/=np.linalg.norm(fn,axis=1,keepdims=True)+1e-12
vt={}                                                           # 꼭짓점 → 멀쩡한 이웃 면들
for t in np.where(~bad)[0]:
  for v in I[t]:vt.setdefault(int(v),[]).append(t)
gv=np.array(sorted(vt));tree=cKDTree(P[gv]);per=len(m['skinIndex'])//len(P)
ext={k:[] for k in ('pos','uv','col','n','skinIndex','skinWeight') if k in m}
n0=len(P);new=n0;I0=I.copy()
for t in np.where(bad)[0]:
  v=I0[t];cand=[int(x) for x in v if int(x) in vt]
  if cand:a0=max(cand,key=lambda x:max(fn[g]@fn[t] for g in vt[x]))   # 이 면과 가장 나란한 멀쩡한 이웃 면을 가진 꼭짓점
  else:a0=int(gv[tree.query(P[v].mean(0))[1]])                 # 세 점 모두 멀쩡한 이웃이 없으면 가장 가까운 멀쩡한 점
  g=max(vt[a0],key=lambda g:fn[g]@fn[t]);ga=[int(x) for x in I0[g]];ga.remove(a0);ga=[a0]+ga
  J=(U[ga[1:]]-U[a0]).T@np.linalg.pinv((P[ga[1:]]-P[a0]).T)     # 그 이웃 면의 '실제 자리→그림 자리' 변환을 이 면까지 이어 씀(벨트·무늬가 끊기지 않음)
  for k in range(3):
    i=int(v[k]);ext['pos'].append(m['pos'][i]);ext['uv'].append(np.round(np.clip(U[I0[g]].mean(0)+.25*J@(P[i]-P[v].mean(0)),0,1),4).tolist())   # 이웃 면 한가운데 둘레의 작은 조각을 씀(섬 밖 바탕색을 집지 않게)
    if 'col' in ext:ext['col'].append(m['col'][i])
    if 'n' in ext:ext['n'].extend(m['n'][3*i:3*i+3])
    ext['skinIndex'].extend(m['skinIndex'][per*i:per*i+per]);ext['skinWeight'].extend(m['skinWeight'][per*i:per*i+per])
    I[t,k]=new;new+=1
for k in ext:m[k]=m[k]+ext[k]
m['idx']=I.reshape(-1).tolist();json.dump(M,open(src,'w'),separators=(',',':'));print('새 점',new-n0)
