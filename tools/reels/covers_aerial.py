# 하늘 릴스 커버 5종(1080x1920). 글자는 안전 영역 안, 핵심은 가운데(그리드 4:5 자름 y 285~1635 안)
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from fx import *
from PIL import Image,ImageDraw,ImageFilter,ImageEnhance
O='docs/reels/aerial/covers/'
def fr(p,i):return Image.open(f'rv/{p}/{i:04d}.jpg').convert('RGB').resize((W,H))
def dark(im,a=0.35):return Image.blend(im,Image.new('RGB',(W,H),(10,6,24)),a)
def brand(L,y=1480):
  d=ImageDraw.Draw(L);f=F(BUN,54);t='CITY ARCADE';w=d.textlength(t,font=f)
  d.text(((W-w)/2+5,y+5),t,font=f,fill=HOT+(255,));d.text(((W-w)/2,y),t,font=f,fill=WHITE+(255,),stroke_width=5,stroke_fill=INK+(255,))
def center(L,y,s,f,col,shadow=8,stroke=8):
  d=ImageDraw.Draw(L);w=d.textlength(s,font=f);x=(W-w)/2
  d.text((x+shadow,y+shadow),s,font=f,fill=HOT+(255,));d.text((x,y),s,font=f,fill=col+(255,),stroke_width=stroke,stroke_fill=INK+(255,))
def save(base,L,n):
  im=base.convert('RGBA');im.alpha_composite(L);im.convert('RGB').save(O+f'cover_{n}.jpg',quality=92)
# 1) 맨해튼 전광판 위에서 + PICK A CITY.
b=dark(fr('aerial/manhattan',20),0.25);L=Image.new('RGBA',(W,H))
center(L,700,'PICK',F(BUN,230),WHITE);center(L,930,'A CITY.',F(BUN,170),(255,204,0));brand(L);save(b,L,1)
# 2) 다섯 도시 띠 + WHERE TO NEXT?
P=[('aerial/manhattan',20,'NYC'),('aerial/paris',60,'PARIS'),('aerial/seoul',150,'SEOUL'),('aerial/lofoten',60,'LOFOTEN'),('aerial/vik',60,'VÍK')]
b=Image.new('RGB',(W,H));sw=W//5
for k,(p,i,n) in enumerate(P):
  im=fr(p,i);c=im.crop((W//2-sw//2,0,W//2+sw//2,H));b.paste(c,(k*sw,0))
b=dark(b,0.2);L=Image.new('RGBA',(W,H));d=ImageDraw.Draw(L)
for k in range(1,5):d.rectangle([k*sw-3,0,k*sw+3,H],fill=(10,6,24,255))
for k,(p,i,n) in enumerate(P):
  f=F(CHK,40);w=d.textlength(n,font=f);d.text((k*sw+(sw-w)/2,1260),n,font=f,fill=WHITE+(255,),stroke_width=4,stroke_fill=INK+(255,))
d.rectangle([0,690,W,1060],fill=(10,6,24,200))
center(L,720,'WHERE TO',F(BUN,140),WHITE);center(L,880,'NEXT?',F(BUN,150),HOT,shadow=0);brand(L);save(b,L,2)
# 3) 파리 개선문 위에서 + DRIVE THE REAL WORLD
b=dark(fr('aerial/paris',60),0.2);L=Image.new('RGBA',(W,H))
center(L,330,'DRIVE',F(BUN,180),WHITE);center(L,510,'THE REAL',F(BUN,120),(255,204,0));center(L,640,'WORLD',F(BUN,180),WHITE);brand(L);save(b,L,3)   # 글자는 위로(개선문이 가리지 않게)
# 4) 로포텐 눈 산 + NYC → ARCTIC
b=fr('aerial/lofoten',60);L=Image.new('RGBA',(W,H))
center(L,560,'FROM',F(CHK,70),WHITE,shadow=0,stroke=6);center(L,640,'TIMES SQUARE',F(BUN,100),WHITE);center(L,770,'TO THE',F(CHK,70),WHITE,shadow=0,stroke=6);center(L,850,'ARCTIC',F(BUN,180),CYAN);brand(L);save(b,L,4)
# 5) 케이 차가 보이는 타임스스퀘어 노을 + 5 REAL CITIES
b=fr('aerial_drive/tsq',70);L=Image.new('RGBA',(W,H))
center(L,420,'5 REAL',F(BUN,190),WHITE);center(L,620,'CITIES',F(BUN,190),(255,204,0))
d=ImageDraw.Draw(L);t='ONE BLUE CAR';f=F(CHK,58);w=d.textlength(t,font=f);d.rounded_rectangle([(W-w)/2-24,830,(W+w)/2+24,912],radius=18,fill=(10,6,24,210));d.text(((W-w)/2,838),t,font=f,fill=CYAN+(255,))
brand(L);save(b,L,5)
# 한눈에 보기
sh=Image.new('RGB',(5*360,640))
for k in range(5):sh.paste(Image.open(O+f'cover_{k+1}.jpg').resize((360,640)),(k*360,0))
sh.save(O+'covers_all.jpg',quality=88)
print('ok')
