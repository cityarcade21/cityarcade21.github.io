# 윗극 곧게(점검표 1): 꼭지~윗끝 사이 앞 윤곽을 직선 쪽으로. python3 upper.py 입력 출력 세기 [아랫극 채움]
import json,sys,numpy as np
src,dst,s=sys.argv[1],sys.argv[2],float(sys.argv[3]);fl=float(sys.argv[4]) if len(sys.argv)>4 else 0
M=json.load(open(src))
sk=[x for x in M['meshes'] if x['name']=='skin'][0];P=np.array(sk['pos'],float).reshape(-1,3)
B=P[(P[:,0]>.3)&(P[:,0]<1.8)&(P[:,1]>3.2)&(P[:,1]<5.4)];t=B[np.argmax(B[:,2])]
C=P[(np.abs(P[:,0]-t[0])<.12)&(P[:,2]>0)];ys=np.arange(3.0,5.8,.05)
Z=np.array([C[np.abs(C[:,1]-y)<.04][:,2].max() if (np.abs(C[:,1]-y)<.04).any() else np.nan for y in ys]);ok=~np.isnan(Z);Z=np.interp(ys,ys[ok],Z[ok]);zw=np.interp(ys,[ys[0],ys[-1]],[Z[0],Z[-1]])
on=np.where(Z-zw>.08)[0];top=ys[on.max()];bot=ys[on.min()]
sm=lambda u:np.clip(u,0,1)**2*(3-2*np.clip(u,0,1))
def f(Q):
  Q=Q.copy();ax=np.abs(Q[:,0]);y=Q[:,1];z=Q[:,2]
  Zc=np.interp(y,ys,Z);Zw=np.interp(y,ys,zw);ex=Zc-Zw
  r=np.clip((z-Zw)/np.maximum(ex,1e-3),0,1.2)
  lat=np.exp(-((ax-t[0])/.75)**2)*sm((z-Zw)/.15)
  Zs=np.interp(y,[t[1],top],[t[2],np.interp(top,ys,Z)])
  up=(y>t[1])&(y<top);g=sm((y-t[1])/.3)*sm((top-y)/.5)
  zn=Zw+r*(Zs-Zw)
  z2=np.where(up,z+(zn-z)*s*g*lat,z)
  # 아랫극 채움: 꼭지 아래 덩어리를 앞쪽으로 조금(둥글게)
  if fl:
    lo=(y<t[1])&(y>bot);u=(t[1]-y)/(t[1]-bot);bump=np.sin(np.pi*np.clip(u,0,1))**1.5*fl*sm(r)*lat
    z2=np.where(lo,z2+bump,z2)
  Q[:,2]=z2;return Q
for m in M['meshes']:
  if m['name'] in('skin',):
    flat=not isinstance(m['pos'][0],list);Q=np.round(f(np.array(m['pos'],float).reshape(-1,3)),4);m['pos']=Q.ravel().tolist() if flat else Q.tolist()
json.dump(M,open(dst,'w'),separators=(',',':'))
