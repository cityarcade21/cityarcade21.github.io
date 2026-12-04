# 풍경 위주 커버 10종(1080x1920, 2026-12-04 사용자: 풍경 위주, 글자는 작게 아래). 글자는 안전 영역 아래쪽(y 1330~1470)
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from fx import *
from PIL import Image,ImageDraw
O='docs/reels/aerial/covers/'
P=[('aerial/manhattan',100,'MANHATTAN','NEW YORK'),('manhattan/tsq',40,'TIMES SQUARE','NEW YORK'),('aerial/paris',30,'ARC DE TRIOMPHE','PARIS'),
   ('citynights/p_eiffel',50,'EIFFEL TOWER','PARIS'),('aerial/seoul',130,'GANGNAM','SEOUL'),('city3/se',100,'GANGNAM-DAERO','SEOUL'),
   ('aerial/lofoten',20,'LOFOTEN','NORWAY'),('aerial/lofoten',150,'REINE','LOFOTEN · NORWAY'),('aerial/vik',110,'VÍK','ICELAND'),
   ('manhattan/night',40,'7TH AVENUE','NEW YORK')]
for k,(p,i,n,sub) in enumerate(P):
  im=Image.open(f'rv/{p}/{i:04d}.jpg').convert('RGBA').resize((W,H))
  g=Image.new('RGBA',(W,H),(0,0,0,0));d=ImageDraw.Draw(g)
  for y in range(1150,H):d.line([(0,y),(W,y)],fill=(8,4,20,int(170*min(1,(y-1150)/350))))   # 아래만 살짝 어둡게
  im.alpha_composite(g);d=ImageDraw.Draw(im)
  f1=F(BUN,56);f2=F(CHK,34);x=SAFE[0]+12
  d.text((x,1335),n,font=f1,fill=WHITE+(255,),stroke_width=4,stroke_fill=INK+(255,))
  d.rectangle([x+2,1408,x+70,1413],fill=HOT+(255,))
  d.text((x,1425),sub+'   ·   CITY ARCADE',font=f2,fill=(230,230,240,255))
  im.convert('RGB').save(O+f'cover_{k+6}.jpg',quality=92)
sh=Image.new('RGB',(5*300,2*533))
for k in range(10):sh.paste(Image.open(O+f'cover_{k+6}.jpg').resize((300,533)),((k%5)*300,(k//5)*533))
sh.save(O+'covers_scenic_all.jpg',quality=88);print('ok')
