# 릴스 글자 효과 모음(공용). 도시 설정(cities/<도시>.py)에서 from fx import * 로 쓴다.
# 화면 1080x1920. 글자는 안전 영역 SAFE(x 60~890, y 250~1500) 안에만(쇼츠·릴스 겸용).
import os
from PIL import Image,ImageDraw,ImageFont
W,H,FPS=1080,1920,30
SAFE=(60,250,890,1500)
FD=os.environ.get('REEL_FONTS','rv/fonts')   # compose.py가 도시 설정을 읽기 전에 정함
BUN=os.path.join(FD,'Bungee-Regular.ttf');CHK=os.path.join(FD,'ChakraPetch-Bold.ttf');ITA=os.path.join(FD,'PlexIt.ttf');KOR=os.path.join(FD,'BlackHanSans-Regular.ttf')   # KOR: 한국어(Black Han Sans, OFL)
def F(path,size):return ImageFont.truetype(path,size)
def FI(size):
  f=ImageFont.truetype(ITA,size)
  try:f.set_variation_by_name('Bold Italic')
  except Exception:pass
  return f
HOT=(255,79,163);AMB=(255,207,110);CYAN=(54,226,255);MINT=(157,255,200);INK=(14,8,34);WHITE=(255,255,255)
ease=lambda t:1-(1-max(0,min(1,t)))**3
back=lambda t:(lambda t:1+2.7*(t-1)**3+1.7*(t-1)**2)(max(0,min(1,t)))
def clamp(v,a,b):return max(a,min(b,v))

def txt(layer,xy,s,f,fill,stroke=6,shadow=(0,0),alpha=255,anchor='la'):
  d=ImageDraw.Draw(layer)
  if shadow!=(0,0):d.text((xy[0]+shadow[0],xy[1]+shadow[1]),s,font=f,fill=HOT+(alpha,),anchor=anchor)
  d.text(xy,s,font=f,fill=fill+(alpha,),stroke_width=stroke,stroke_fill=INK+(alpha,),anchor=anchor)

def letters(layer,x,y,s,f,fill,t,per=0.06,dur=0.35,mode='drop',stroke=6,shadow=(0,0)):
  # 글자 하나씩: drop(위에서 떨어짐), up(아래서 올라오며 나타남)
  d=ImageDraw.Draw(layer);cx=x
  for i,ch in enumerate(s):
    k=(t-i*per)/dur
    if k>0:
      a=int(255*clamp(k*1.6,0,1))
      oy=(1-back(k))*-90 if mode=='drop' else (1-ease(k))*60
      if shadow!=(0,0):d.text((cx+shadow[0],y+oy+shadow[1]),ch,font=f,fill=HOT+(a,))
      d.text((cx,y+oy),ch,font=f,fill=fill+(a,),stroke_width=stroke,stroke_fill=INK+(a,))
    cx+=d.textlength(ch,font=f)
  return cx

def typew(layer,x,y,s,f,fill,t,cps=26,stroke=5,cursor=True):
  # 타자 글씨(깜박이는 커서)
  n=int(clamp(t*cps,0,len(s)));sub=s[:n]
  d=ImageDraw.Draw(layer);d.text((x,y),sub,font=f,fill=fill+(255,),stroke_width=stroke,stroke_fill=INK+(255,))
  if cursor and n<len(s) and int(t*6)%2==0:
    w=d.textlength(sub,font=f);d.rectangle([x+w+4,y+6,x+w+14,y+f.size],fill=fill+(255,))

def kay(layer,s,t,y=1330,wrap=False):
  # 케이 대사: 노란 기울임, 아래서 살짝 올라오며. wrap=True면 길 때 두 줄(글자를 너무 줄이지 않게)
  if t<0:return
  a=int(255*clamp(t*4,0,1));oy=(1-ease(t*3))*30
  f1=F(CHK,50);d=ImageDraw.Draw(layer);x=SAFE[0]+28
  w=d.textlength('Kay: ',font=f1);fs=54
  if wrap and d.textlength(s,font=FI(46))>SAFE[2]-x-w-30:
    ws=s.split();best=None
    for k in range(1,len(ws)):
      l1,l2=' '.join(ws[:k]),' '.join(ws[k:]);m=max(d.textlength(l1,font=FI(48)),d.textlength(l2,font=FI(48)))
      if best is None or m<best[0]:best=(m,l1,l2)
    _,l1,l2=best;fs=48
    while max(d.textlength(l1,font=FI(fs)),d.textlength(l2,font=FI(fs)))>SAFE[2]-x-w-30 and fs>34:fs-=2
    tw=w+max(d.textlength(l1,font=FI(fs)),d.textlength(l2,font=FI(fs)));y2=y-fs-8
    d.rounded_rectangle([x-20,y2+oy-14,x+tw+22,y+oy+fs+22],radius=22,fill=(10,6,24,int(a*.72)))
    d.text((x,y2+oy+4),'Kay:',font=f1,fill=AMB+(a,))
    d.text((x+w,y2+oy),l1,font=FI(fs),fill=(255,236,160,a));d.text((x+w,y+oy),l2,font=FI(fs),fill=(255,236,160,a))
    return
  while d.textlength(s,font=FI(fs))>SAFE[2]-x-w-30 and fs>34:fs-=2
  tw=w+d.textlength(s,font=FI(fs))
  d.rounded_rectangle([x-20,y+oy-14,x+tw+22,y+oy+fs+22],radius=22,fill=(10,6,24,int(a*.72)))   # 읽기 쉽게 어두운 띠
  d.text((x,y+oy+4),'Kay:',font=f1,fill=AMB+(a,))
  d.text((x+w,y+oy),s,font=FI(fs),fill=(255,236,160,a))

def punch(layer,cx,cy,s,f,fill,t,start=2.2,shadow=(8,8)):
  # 크게 시작해 제자리로 '쾅' (뒤에 잔상 두 개)
  if t<0:return
  k=ease(t/0.28);sc=start+(1-start)*k;a=int(255*clamp(t*6,0,1))
  tmp=Image.new('RGBA',(W,400),(0,0,0,0));d=ImageDraw.Draw(tmp)
  d.text((W//2+shadow[0],200+shadow[1]),s,font=f,fill=HOT+(255,),anchor='mm')
  d.text((W//2,200),s,font=f,fill=fill+(255,),stroke_width=8,stroke_fill=INK+(255,),anchor='mm')
  for g,ga in ([(1.18,60),(1.08,110)] if t<0.35 else [])+[(1,255)]:
    s2=sc*g;im=tmp.resize((int(W*s2),int(400*s2)),Image.BICUBIC)
    al=im.split()[3].point(lambda v:v*ga*a//(255*255));im.putalpha(al)
    layer.alpha_composite(im,(int(cx-im.width/2),int(cy-im.height/2)))

def warn_sign(layer,cx,cy,t,size=230):
  # 노란 마름모 경고판(과나코 그림)이 튀어나옴
  if t<0:return
  s=size*back(t/0.35);a=int(255*clamp(t*5,0,1))
  if s<4:return
  im=Image.new('RGBA',(size*2,size*2),(0,0,0,0));d=ImageDraw.Draw(im);c=size
  r=size*0.92;d.polygon([(c,c-r),(c+r,c),(c,c+r),(c-r,c)],fill=(18,14,10,255))
  r2=r*0.88;d.polygon([(c,c-r2),(c+r2,c),(c,c+r2),(c-r2,c)],fill=(255,204,0,255))
  k=size/230;L=lambda x,y:(c+x*k,c+y*k);ink=(18,14,10,255);w=int(14*k)
  d.rounded_rectangle([*L(-62,-10),*L(38,34)],radius=int(20*k),fill=ink)   # 몸
  d.line([L(30,0),L(48,-72)],fill=ink,width=int(18*k))   # 목
  d.ellipse([*L(36,-92),*L(76,-66)],fill=ink)   # 머리
  d.polygon([L(50,-90),L(56,-108),L(62,-90)],fill=ink)   # 귀
  for lx in (-52,-30,12,30):d.line([L(lx,28),L(lx,82)],fill=ink,width=w)
  im=im.resize((int(s*2),int(s*2)),Image.BICUBIC);im=im.rotate(-8+8*ease(t/0.4),resample=Image.BICUBIC,expand=False)
  al=im.split()[3].point(lambda v:v*a//255);im.putalpha(al)
  layer.alpha_composite(im,(int(cx-im.width/2),int(cy-im.height/2)))

def counter(layer,x,y,t,target=55,dur=0.9,unit='KM/H',label='WIND'):
  # 숫자 0→target 올라감 + 단위 두 줄
  v=int(round(target*ease(t/dur)))if t>0 else 0
  f=F(BUN,230);d=ImageDraw.Draw(layer)
  d.text((x+10,y+10),f'{v}',font=f,fill=HOT+(255,));d.text((x,y),f'{v}',font=f,fill=(255,255,255,255),stroke_width=8,stroke_fill=INK+(255,))
  w=d.textlength(f'{v}',font=f)
  d.text((x+w+18,y+60),unit,font=F(CHK,64),fill=CYAN+(255,),stroke_width=5,stroke_fill=INK+(255,))
  d.text((x+w+18,y+130),label,font=F(CHK,64),fill=(255,255,255,255),stroke_width=5,stroke_fill=INK+(255,))

def underline(layer,x,y,w,t,col=CYAN,h=10):
  if t<=0:return
  ImageDraw.Draw(layer).rectangle([x,y,x+w*ease(t/0.4),y+h],fill=col+(255,))

def darken(layer,t,alpha=170):
  # 화면 어둡게(끝 화면 등)
  layer.alpha_composite(Image.new('RGBA',(W,H),(8,4,20,int(alpha*clamp(t*3,0,1)))))

def end_card(layer,u,tagline='DRIVE THE REAL WORLD',url='cityarcade21.github.io',more=None):
  # 끝 화면: 어둡게 + CITY ARCADE 쾅 + 한 줄 + 주소 타자 (+ more: 맨 아래 한 줄, 예 '+3 MORE CITIES')
  darken(layer,u)
  punch(layer,475,690,'CITY',F(BUN,170),WHITE,u,start=1.9,shadow=(10,10))
  punch(layer,475,860,'ARCADE',F(BUN,170),WHITE,u-0.12,start=1.9,shadow=(10,10))
  if u>0.45:letters(layer,SAFE[0]+60,990,tagline,F(CHK,52),HOT,u-0.45,per=0.02,mode='up',stroke=4)
  if u>0.7:typew(layer,SAFE[0]+70,1080,url,F(CHK,50),MINT,u-0.7,cps=60)
  if more and u>1.0:letters(layer,SAFE[0]+70,1190,more,F(BUN,58),AMB,u-1.0,per=0.03,mode='up',stroke=5)

def progress(layer,frac):
  # 맨 위 진행 막대(가림 영역이라 장식만)
  d=ImageDraw.Draw(layer);d.rectangle([0,0,W,10],fill=(255,255,255,50));d.rectangle([0,0,int(W*frac),10],fill=HOT+(230,))

def local(layer,t,text,trans,font=None,size=110,y=520,col=(255,204,0)):
  # 현지어 한 줄을 가운데 크게 쾅 + 아래에 영어 해석 자막(작게, 서서히). 폭이 넘치면 글자를 줄임
  if t<0:return
  font=font or BUN;d=ImageDraw.Draw(layer)
  while d.textlength(text,font=F(font,size))>SAFE[2]-SAFE[0]-20 and size>40:size-=4
  punch(layer,475,y,text,F(font,size),col,t,start=2.0,shadow=(7,7))
  if t>0.45:
    a=int(255*clamp((t-0.45)*3,0,1));f2=FI(46);w=d.textlength(trans,font=f2)
    while w>SAFE[2]-SAFE[0]-40:f2=FI(f2.size-2);w=d.textlength(trans,font=f2)
    x=475-w/2;yy=y+size*0.62+18
    d.rounded_rectangle([x-18,yy-8,x+w+18,yy+f2.size+18],radius=16,fill=(10,6,24,int(a*.6)))
    d.text((x,yy),trans,font=f2,fill=(255,255,255,a))

def kay_local(layer,text,trans,t,font=None,y=1330):
  # 케이 대사 띠에 현지어(크게) + 아래 영어 해석(작게 기울임). font: 현지어 글꼴(한국어는 KOR)
  if t<0:return
  a=int(255*clamp(t*4,0,1));oy=(1-ease(t*3))*30
  d=ImageDraw.Draw(layer);x=SAFE[0]+28;f1=F(CHK,50);w=d.textlength('Kay: ',font=f1)
  fs=56;ff=lambda n:F(font,n) if font else FI(n)
  while d.textlength(text,font=ff(fs))>SAFE[2]-x-w-30 and fs>34:fs-=2
  f2=FI(40);tw=w+max(d.textlength(text,font=ff(fs)),d.textlength(trans,font=f2))
  d.rounded_rectangle([x-20,y+oy-14,x+tw+22,y+oy+fs+66],radius=22,fill=(10,6,24,int(a*.72)))
  d.text((x,y+oy+4),'Kay:',font=f1,fill=AMB+(a,))
  d.text((x+w,y+oy),text,font=ff(fs),fill=(255,236,160,a))
  d.text((x+w,y+oy+fs+12),trans,font=f2,fill=(255,255,255,int(a*.9)))
