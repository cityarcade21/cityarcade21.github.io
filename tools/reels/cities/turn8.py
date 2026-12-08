# 릴스 구성안 5 "모퉁이를 돌면 다른 나라"(2026-12-08 사용자 선택). 장면 폴더 cities/turn8.js
# 장면 끝마다 초록 도로 표지판이 다음 도시를 가리키고, 옆으로 밀며 그 도시로 넘어감. 글자는 표지판과 첫·끝 한 줄만
from fx import *
from PIL import ImageDraw
OUT='docs/reels/turn8/turn8_reel.mp4'
GREEN=(18,112,62)
def road_sign(L,t,name,arrow,cy=1300):
  # 초록 고속도로 표지판(흰 테두리, 화살표 + 도시 이름)이 아래에서 튀어오름. arrow: 'L','R','U'
  if t<0:return
  f=F(BUN,92);tw=f.getbbox(name)[2];w=tw+260;h=200
  im=Image.new('RGBA',(w+20,h+20),(0,0,0,0));d=ImageDraw.Draw(im)
  d.rounded_rectangle([10,10,w+10,h+10],radius=26,fill=(10,10,10,120))
  d.rounded_rectangle([0,0,w,h],radius=26,fill=GREEN+(255,));d.rounded_rectangle([10,10,w-10,h-10],radius=20,outline=WHITE,width=7)
  ax,ay=110,h//2;W2=(255,255,255,255)
  if arrow=='U':d.polygon([(ax,ay-62),(ax+50,ay-8),(ax+20,ay-8),(ax+20,ay+60),(ax-20,ay+60),(ax-20,ay-8),(ax-50,ay-8)],fill=W2)
  else:
    s=-1 if arrow=='L' else 1
    d.polygon([(ax+62*s,ay),(ax+8*s,ay-50),(ax+8*s,ay-20),(ax-60*s,ay-20),(ax-60*s,ay+20),(ax+8*s,ay+20),(ax+8*s,ay+50)],fill=W2)
  d.text((200,h//2),name,font=f,fill=WHITE,anchor='lm')
  k=back(t/0.32);a=clamp(t*6,0,1)
  im=im.resize((max(1,int(im.width*k)),max(1,int(im.height*k))),Image.BICUBIC)
  al=im.split()[3].point(lambda v:int(v*a));im.putalpha(al)
  L.alpha_composite(im,(int(540-im.width/2),int(cy-im.height/2+(1-ease(t*3))*60)))
def sc(nxt,arrow,at,hook=False,last=False):
  def f(L,t,i):
    if hook and t<at:punch(L,475,560,'ONE TURN.',F(BUN,150),WHITE,t-0.1,start=at-0.1)
    if nxt:road_sign(L,t-at,nxt,arrow)
  return f
def end(L,t,i):
  if t<1.3:punch(L,475,560,'WHERE NEXT?',F(BUN,120),(255,204,0),t-0.15,start=1.15)
  else:end_card(L,t-1.3,more='12 CITIES · REAL MAPS')
SCENES=[
 dict(dir='1',frames=range(0,72),draw=sc('PARIS','L',1.35,hook=True),pv=[0.7,1.9]),
 dict(dir='2',frames=range(0,60),draw=sc('SEOUL','R',0.95),pv=[1.5]),
 dict(dir='3',frames=range(0,60),draw=sc('KATHMANDU','U',0.95),pv=[1.5]),
 dict(dir='4',frames=range(0,60),draw=sc('ICELAND','L',0.95),pv=[1.5]),
 dict(dir='5',frames=range(0,54),draw=sc('LOFOTEN','U',0.8),pv=[1.4]),
 dict(dir='6',frames=range(0,54),draw=sc('PATAGONIA','R',0.8),pv=[1.4]),
 dict(dir='7',frames=range(0,60),draw=sc('THE DESERT','L',0.95),pv=[1.5]),
 dict(dir='8',frames=list(range(0,90))+[89]*27,draw=end,pv=[0.7,2.6]),
]
AMBIENT=dict(color='brown',lowpass=900,highpass=80,vol=0.35)
