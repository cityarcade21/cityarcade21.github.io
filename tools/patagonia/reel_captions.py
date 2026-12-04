# 엘 찰텐 릴스 장면에 영어 자막 얹기(쇼츠·릴스 겸용 안전 영역 x 60~890, y 250~1500). python3 tools/patagonia/reel_captions.py 장면폴더 → scene_N.png, guide_N.png(확인용 선), preview_all.png
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import sys,os
D=sys.argv[1];FB="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
W,H=1080,1920;TOP,BOTTOM,RIGHT,LEFT=250,420,190,60;SAFE=(LEFT,TOP,W-RIGHT,H-BOTTOM)
S=[('s1.png','EL CHALTÉN','Real streets at the end of the world',360),
   ('s2.png','THE WIND IS LIVE','Real Patagonian wind pushes your car',600),
   ('s3.png','RIPIO','Gravel roads, dust behind you',360),
   ('s4.png','GUANACOS','They cross whenever they want',360),
   ('s5.png','SOUTHERN CROSS','Clear night, no city lights',770)]
def text(d,xy,t,f,fill):
  x,y=xy
  for dx,dy in [(-4,0),(4,0),(0,-4),(0,4),(-3,-3),(3,3),(-3,3),(3,-3)]: d.text((x+dx,y+dy),t,font=f,fill=(10,6,24))
  d.text((x,y),t,font=f,fill=fill)
def fit(d,t,size,maxw):
  while True:
    f=ImageFont.truetype(FB,size)
    if d.textlength(t,font=f)<=maxw or size<30: return f
    size-=4
def dashed(d,box,color,width=4,dash=24,gap=16):
  x0,y0,x1,y1=box
  for x in range(x0,x1,dash+gap): d.line([(x,y0),(min(x+dash,x1),y0)],fill=color,width=width);d.line([(x,y1),(min(x+dash,x1),y1)],fill=color,width=width)
  for y in range(y0,y1,dash+gap): d.line([(x0,y),(x0,min(y+dash,y1))],fill=color,width=width);d.line([(x1,y),(x1,min(y+dash,y1))],fill=color,width=width)
for k,(fn,t1,t2,y) in enumerate(S,1):
  im=Image.open(os.path.join(D,fn)).convert('RGB').resize((W,H))
  d=ImageDraw.Draw(im);mw=SAFE[2]-SAFE[0]-20
  f1=fit(d,t1,96,mw);f2=fit(d,t2,44,mw)
  text(d,(LEFT+10,y),t1,f1,(255,255,255));text(d,(LEFT+14,y+f1.size+22),t2,f2,(255,207,110))
  im.save(os.path.join(D,f'scene_{k}.png'))
  g=im.copy().convert('RGBA');ov=Image.new('RGBA',(W,H),(0,0,0,0));o=ImageDraw.Draw(ov)
  o.rectangle([0,0,W,TOP],fill=(255,40,40,80));o.rectangle([0,H-BOTTOM,W,H],fill=(255,40,40,80));o.rectangle([W-RIGHT,TOP,W,H-BOTTOM],fill=(255,140,0,80))
  o.rectangle(SAFE,outline=(0,230,120,255),width=5);dashed(o,(0,240,W,1680),(60,140,255,230))
  Image.alpha_composite(g,ov).convert('RGB').save(os.path.join(D,f'guide_{k}.png'))
ims=[Image.open(os.path.join(D,f'scene_{k}.png')) for k in range(1,6)]
m=Image.new('RGB',(5*324,576),(20,20,24))
for k,i in enumerate(ims): m.paste(i.resize((324,576)),(k*324,0))
m.save(os.path.join(D,'preview_all.png'))
ims=[Image.open(os.path.join(D,f'guide_{k}.png')) for k in range(1,6)]
m=Image.new('RGB',(5*324,576),(20,20,24))
for k,i in enumerate(ims): m.paste(i.resize((324,576)),(k*324,0))
m.save(os.path.join(D,'guide_all.png'))
