# 가슴 사이: 꼭지 높이 2cm 아래에서 가운데선~안쪽 경계(가슴벽보다 .5cm 넘게 나온 곳) 거리, 가운데 골 깊이
import json,sys,numpy as np
for f in sys.argv[1:]:
  P=np.array([m for m in json.load(open(f))['meshes'] if m['name']=='skin'][0]['pos'],float).reshape(-1,3)
  B=P[(P[:,0]>.3)&(P[:,0]<1.8)&(P[:,1]>3.2)&(P[:,1]<5.4)];t=B[np.argmax(B[:,2])]
  s=P[(np.abs(P[:,1]-(t[1]-.2))<.05)&(P[:,2]>0)];xs=np.arange(0,1.6,.02)
  z=np.array([s[np.abs(s[:,0]-x)<.03][:,2].max() if (np.abs(s[:,0]-x)<.03).any() else np.nan for x in xs]);ok=~np.isnan(z);z=np.interp(xs,xs[ok],z[ok])
  z0=z[0];ins=xs[np.argmax(z-z0>.05)]
  print(f.split('/')[-1],f'가운데~안쪽 경계 {ins*10:.1f}cm  골 깊이 {(z.max()-z0)*10:.1f}cm  꼭지 가로 {t[0]*10:.1f}cm')
