# 릴스 커버 후보 3개(1080x1920). 글자는 인스타 격자 3:4(가운데 1080x1440) 안에 둠. 사용: python3 tools/reels/story3_cover.py
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import os
R='rv/story3/';O='docs/reels/story3/cover/';FD='rv/fonts'
BUN=ImageFont.truetype(FD+'/Bungee-Regular.ttf',10).path;CHK=FD+'/ChakraPetch-Bold.ttf'
def im(p):return Image.open(R+p).convert('RGB')
def band(img,y0,h,cy):  # img에서 세로 가운데 cy를 중심으로 높이 h 자르기
  t=max(0,min(1920-h,cy-h//2));return img.crop((0,t,1080,t+h))
def txt(d,xy,s,size,font=BUN,fill='#fff',anchor='mm',sh=6):
  f=ImageFont.truetype(font,size);x,y=xy
  d.text((x+sh,y+sh),s,font=f,fill=(0,0,0),anchor=anchor);d.text(xy,s,font=f,fill=fill,anchor=anchor)
def pill(d,xy,s,size=40,bg=(0,0,0,150)):
  f=ImageFont.truetype(CHK,size);b=d.textbbox(xy,s,font=f,anchor='lm');d.rounded_rectangle((b[0]-18,b[1]-12,b[2]+18,b[3]+12),14,fill=bg);d.text(xy,s,font=f,fill='#fff',anchor='lm')
ny,se,au=im('s1c/0090.jpg'),im('s1b/0040.jpg'),im('s2d/0149.jpg')
# A: 세 줄(뉴욕·서울·오로라)
A=Image.new('RGB',(1080,1920));A.paste(band(ny,0,640,760),(0,0));A.paste(band(se,0,640,900),(0,640));A.paste(band(au,0,640,560),(0,1280))
d=ImageDraw.Draw(A,'RGBA');d.rectangle((0,636,1080,644),fill='#ff3ea5');d.rectangle((0,1276,1080,1284),fill='#ff3ea5')
pill(d,(60,330),'NEW YORK 03:24');pill(d,(60,700),'SEOUL 17:24');pill(d,(60,1340),'LOFOTEN, NORWAY')
txt(d,(540,1060),'SAME MOMENT.',96,fill='#ffe27a');txt(d,(540,1170),'DIFFERENT SKY.',96)
txt(d,(540,1560),'CITY ARCADE',64,sh=4)
A.save(O+'cover_A.jpg',quality=92)
# B: 위아래(뉴욕 밤 / 서울 노을), 가운데 큰 글자
B=Image.new('RGB',(1080,1920));B.paste(band(ny,0,960,720),(0,0));B.paste(band(se,0,960,960),(0,960))
d=ImageDraw.Draw(B,'RGBA');d.rectangle((0,950,1080,970),fill='#ff3ea5')
pill(d,(60,330),'NEW YORK 03:24');pill(d,(60,1250),'SEOUL 17:24')
d.rounded_rectangle((90,760,990,1180),40,fill=(10,8,30,170))
txt(d,(540,860),'3 AM HERE.',92,fill='#fff');txt(d,(540,970),'SUNSET THERE.',92,fill='#ffe27a');txt(d,(540,1100),'REAL TIME. REAL SKY.',50,font=CHK,sh=3)
txt(d,(540,1560),'CITY ARCADE',64,sh=4)
B.save(O+'cover_B.jpg',quality=92)
# C: 오로라 한 장 + 글자
C=au.copy();d=ImageDraw.Draw(C,'RGBA')
txt(d,(540,640),'REAL SKY.',120,fill='#7dffc8');txt(d,(540,780),'REAL TIME.',120)
txt(d,(540,900),'NEW YORK · SEOUL · LOFOTEN',44,font=CHK,sh=3)
txt(d,(540,1560),'CITY ARCADE',64,sh=4)
C.save(O+'cover_C.jpg',quality=92)
S=Image.new('RGB',(1080*3+80,1920),'#fff')
for i,x in enumerate([A,B,C]):S.paste(x,(i*1120,0))
S.resize((S.width//3,S.height//3)).save(O+'covers_3.jpg',quality=90);print('ok')
