# 홀덤 딜러 Female_Adult_07 옷 색(2026-12-06 사용자 선택 9번·와인 조끼+흰 셔츠): 재킷·소매→와인(2026-12-06 사용자 요청: 팔도 몸통과 같은 붉은색), 안 옷→흰색, 청바지·부츠→검정
# 실행: python3 dealer07.py <Rocketbox Female_Adult_07/Textures/f007_body_color.tga> <저장 f07_body.jpg>  → conv.html·conv.js 07 → gltf-transform meshopt
import sys,numpy as np
from PIL import Image
a=np.asarray(Image.open(sys.argv[1]).convert('RGB').resize((512,512),Image.LANCZOS)).astype(float)
H,S,V=[c for c in np.moveaxis(np.asarray(Image.fromarray(a.astype('uint8')).convert('HSV')).astype(float)/255,-1,0)];H=H*360
yy,xx=np.mgrid[0:512,0:512]
def tint(m,t,lo=.5,hi=1.3,k=1.):
  L=a.mean(-1);mu=L[m].mean();f=np.clip(1+(L/mu-1)*k,lo,hi)
  for c in range(3):a[...,c]=np.where(m,np.clip(t[c]*f,0,255),a[...,c])
skin=(H>=4)&(H<=42)&(S>.16)&(S<.72)&(V>.5);bg=V<.05;side=(xx<165)|(xx>345)
pink=(((H>300)|(H<12))&(S>.35)&(V>.25))&(yy>235)&(yy<330)&(xx>215)&(xx<300)
jeans=(yy>262)&(yy<445)&side&~bg&~skin;boots=(yy>=445)&~bg&~skin;sleeves=(yy<262)&side&~skin&~bg
torso=~skin&~bg&~pink&~jeans&~boots&~sleeves
tint(torso|sleeves,(92,14,32));tint(pink,(238,236,232),.8,1.06,.35);tint(jeans,(30,28,32));tint(boots,(24,22,24))
Image.fromarray(a.astype('uint8')).save(sys.argv[2],quality=88)
