# 미도리 새 머리(midori_hair10.py) 중 틈으로 정수리 살이 보이는 머리의 두피를 머리색으로 칠한 몸 그림(2026-12-18 미도리17)
# python3 tools/midori_hair10_scalp.py D J   → chars/midori/body_h<이름>.jpg, 모델 body tex를 그것으로
#  머리 점에서 0.08(환경값 NEAR, D는 0.2) 안쪽, 눈썹보다 위(눈 높이+0.12)인 몸 면을 body_up.jpg 위에 고른 머리색으로 칠함(가장자리 7화소 흐림)
import json,sys,numpy as np
from PIL import Image,ImageDraw,ImageFilter
from scipy.spatial import cKDTree
D='chars/midori/'
for lab in sys.argv[1:]:
  f=D+f'midori_h{lab}_game.json';M=json.load(open(f));b=next(m for m in M['meshes'] if m['name']=='body');h=next(m for m in M['meshes'] if m['name']=='hair')
  P=np.array(b['pos'],float).reshape(-1,3);F=np.array(b['idx']).reshape(-1,3);U=np.array(b['uv'],float).reshape(-1,2);C=P[F].mean(1)
  ey=np.array(next(m for m in M['meshes'] if m['name']=='eyes')['pos'],float).reshape(-1,3)[:,1].mean()
  d,_=cKDTree(np.array(h['pos'],float).reshape(-1,3)).query(C);sel=(d<float(__import__("os").environ.get("NEAR",".08")))&(C[:,1]>ey+.12)
  im=Image.open(D+'body_up.jpg').convert('RGB');S=im.size[0];mk=Image.new('L',im.size,0);dr=ImageDraw.Draw(mk)
  for t in F[sel]:dr.polygon([(U[i,0]*S,(1-U[i,1])*S) for i in t],fill=255)
  hc=np.asarray(Image.open(D+f'hair_h{lab}.png').convert('RGBA')).astype(float);hc=hc[hc[...,3]>128][:,:3].mean(0)*.8
  w=np.asarray(mk.filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(3))).astype(float)[...,None]/255
  A=np.asarray(im).astype(float)*(1-w)+hc*w;Image.fromarray(A.clip(0,255).astype('uint8')).save(D+f'body_h{lab}.jpg',quality=88)
  b['tex']=f'body_h{lab}.jpg';json.dump(M,open(f,'w'),separators=(',',':'));print(lab,'칠한 면',int(sel.sum()))
