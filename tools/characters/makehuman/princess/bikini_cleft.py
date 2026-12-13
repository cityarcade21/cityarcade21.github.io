# 베스 비키니 뒤 가운데(2026-12-13): python3 bikini_cleft.py <bikini_merge 결과.json> <저장.json> 0.35
# 엉덩이 골 건너가기: 팬티 뒤 가운데(|x|<W) 점을 양옆 볼기 꼭대기를 잇는 면까지 뒤로 뺌(뒤 = -z)
import json,sys,numpy as np
src,dst=sys.argv[1:3];W=float(sys.argv[3]) if len(sys.argv)>3 else 0.35
T=json.load(open(src));m=[x for x in T['meshes'] if x['name']=='bikini'][0]
p=np.array(m['pos'],float);bot=(p[:,1]<2.3)&(p[:,1]>-0.3)&(p[:,2]<0.2)
ys=np.linspace(-0.3,2.3,53);zt=[]
for yy in ys:
  s=bot&(np.abs(p[:,1]-yy)<0.06)&(np.abs(p[:,0])>W*0.8)&(np.abs(p[:,0])<W*1.6)
  zt.append(p[s,2].min() if s.any() else np.nan)
zt=np.array(zt);ok=~np.isnan(zt);zt=np.interp(ys,ys[ok],zt[ok])
zl=np.interp(p[:,1],ys,zt);ax=np.abs(p[:,0])
t=np.clip(1-ax/W,0,1);t=t*t*(3-2*t)   # 가운데 1 → W에서 0
zb=zl+0.0*t
sel=bot&(ax<W)
import os;FD=float(os.environ.get('CLFADE','0'))   # 2026-12-13 케이: 팬티 밑단 쪽은 FD 높이에 걸쳐 덜 뺌(엉덩이 아래로 판처럼 튀어나오지 않게)
if FD>0 and sel.any():yl=p[sel,1].min();t=t*np.clip((p[:,1]-yl)/FD,0,1)**2
new=np.where(sel,np.minimum(p[:,2],p[:,2]+(zl-p[:,2])*t),p[:,2])
print('moved',int((np.abs(new-p[:,2])>1e-4).sum()),'max',float(np.abs(new-p[:,2]).max().round(3)))
p[:,2]=new;m['pos']=p.round(4).tolist()
json.dump(T,open(dst,'w'),separators=(',',':'))
