# story3 합성용 장면 만들기(찍은 장면을 이어 붙여 새 폴더로): s1cd 위아래 나눈 화면(파리 잭 / 서울 케이), s5e 책상 위로 떨어지는 엽서 3장
# 사용: python3 tools/reels/story3_make.py (rv/story3 안에 만듦)
import os,math
from PIL import Image,ImageDraw,ImageFilter
R='rv/story3';W,H=1080,1920
def frames(n):return sorted(os.listdir(f'{R}/{n}'))
def mk(n):os.makedirs(f'{R}/{n}',exist_ok=True)
# 1) 위아래 나누기: 각 장면 가운데 960줄을 잘라 위·아래에, 가운데 흰 줄
mk('s1cd');A,B=frames('s1c'),frames('s1d')
for i in range(min(len(A),len(B))):
  a=Image.open(f'{R}/s1c/{A[i]}');b=Image.open(f'{R}/s1d/{B[i]}');o=Image.new('RGB',(W,H))
  o.paste(a.crop((0,860,W,1820)),(0,0));o.paste(b.crop((0,860,W,1820)),(0,960))
  ImageDraw.Draw(o).rectangle([0,954,W,966],fill=(255,255,255));o.save(f'{R}/s1cd/{i:04d}.jpg',quality=92)
import sys
if not all(os.path.isdir(f'{R}/{n}') for n in ('s5a','s5b','s5c')):print('s1cd ok (s5 장면 없음, 엽서 건너뜀)');sys.exit()
# 2) 엽서 3장이 책상 위로 떨어짐(0.35초 간격), 마지막 엽서 뒷면 글은 합성에서 씀
mk('s5e');desk=Image.new('RGB',(W,H),(58,40,30));d=ImageDraw.Draw(desk)
for y in range(0,H,120):d.line([0,y,W,y+30],fill=(50,34,25),width=6)
def card(n,k):
  im=Image.open(f'{R}/{n}/'+frames(n)[k]).resize((640,1138));c=Image.new('RGBA',(700,1300),(250,248,240,255));c.paste(im.crop((0,80,640,1060)),(30,30));return c
C=[card('s5a',119),card('s5b',119),card('s5c',119)];POS=[(-70,250,-9),(330,330,7),(150,560,-3)]
N=75
for i in range(N):
  o=desk.copy()
  for k,c in enumerate(C):
    t=(i-k*10)/9
    if t<0:continue
    t=min(t,1);x,y,r=POS[k];s=1.5-0.5*(1-(1-t)**3)
    cc=c.rotate(r,expand=True,resample=Image.BICUBIC);cc=cc.resize((int(cc.width*s*0.62),int(cc.height*s*0.62)))
    sh=Image.new('RGBA',cc.size,(0,0,0,110));sh.putalpha(cc.split()[3].point(lambda v:v*110//255));o.paste(sh.filter(ImageFilter.GaussianBlur(14)),(x+26,y+30),sh)
    o.paste(cc,(x-int((s-1)*200),y-int((s-1)*300)),cc)
  o.save(f'{R}/s5e/{i:04d}.jpg',quality=92)
print('ok')
