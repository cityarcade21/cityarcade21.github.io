# 시나리오 3편(2026-12-08 사용자 선택 1·2·5). 장면 폴더 rv/story3(cities/story3.js + story3_make.py)
# python3 tools/reels/compose.py story3:s1 [--preview]  (s1 같은 시간 다른 하늘, s2 오로라, s5 엽서)
from fx import *
from PIL import ImageDraw
DESK=(58,40,30)
def bubble(L,t,text,right=False,y=300,who=''):
  # 휴대폰 메시지 말풍선(아래서 튀어오름). right=True면 오른쪽(보낸 사람 다름)
  if t<0:return
  f=F(CHK,54);tw=f.getbbox(text)[2];w,h=tw+80,130;k=back(t/0.3);a=clamp(t*6,0,1)
  im=Image.new('RGBA',(w,h+40),(0,0,0,0));d=ImageDraw.Draw(im);col=(54,226,255) if right else (255,255,255)
  d.rounded_rectangle([0,0,w,h],radius=48,fill=col+(240,));tx=w-60 if right else 60
  d.polygon([(tx-24,h-6),(tx+24,h-6),(tx+(30 if right else -30),h+34)],fill=col+(240,))
  d.text((40,h//2),text,font=f,fill=INK,anchor='lm')
  if who:txt(L,(80 if not right else 1000,y-58),who,F(BUN,40),WHITE,stroke=5,anchor='ra' if right else 'la',alpha=int(255*a))
  im=im.resize((max(1,int(w*k)),max(1,int((h+40)*k))),Image.BICUBIC);im.putalpha(im.split()[3].point(lambda v:int(v*a)))
  L.alpha_composite(im,((1000-im.width) if right else 80,y+int((1-ease(t*3))*40)))
def tag(L,t,s,y=1500,x=80):
  # 작은 장소·시각 표시(왼쪽 아래)
  if t<0:return
  txt(L,(x,y),s,F(BUN,52),WHITE,stroke=6,alpha=int(255*clamp(t*4,0,1)))
def polaroid(L,t,cap):
  # 화면이 멈추며 사진이 됨: 찰칵 흰 번쩍 → 바깥을 책상색으로 덮고 흰 테두리 + 손글씨
  if t<0:return
  d=ImageDraw.Draw(L);x0,y0,x1,y1=130,330,950,1330
  d.rectangle([0,0,W,y0-34],fill=DESK+(255,));d.rectangle([0,y1+230,W,H],fill=DESK+(255,))
  d.rectangle([0,0,x0-34,H],fill=DESK+(255,));d.rectangle([x1+34,0,W,H],fill=DESK+(255,))
  d.rectangle([x0-34,y0-34,x1+34,y0],fill=(250,248,240,255));d.rectangle([x0-34,y0,x0,y1],fill=(250,248,240,255));d.rectangle([x1,y0,x1+34,y1],fill=(250,248,240,255))
  d.rectangle([x0-34,y1,x1+34,y1+230],fill=(250,248,240,255))
  typew(L,x0+20,y1+60,cap,F(ITA,96),(40,40,70),t-0.25,cps=16,stroke=0,cursor=False)
  if t<0.15:d.rectangle([0,0,W,H],fill=(255,255,255,int(255*(1-t/0.15))))
def note(L,t,lines):
  # 노란 쪽지가 마지막 엽서 위에 붙음 + 손글씨
  if t<0:return
  k=back(t/0.3);im=Image.new('RGBA',(760,420),(255,226,110,255));d=ImageDraw.Draw(im)
  for j,s in enumerate(lines):d.text((44,60+j*110),s,font=F(ITA,74),fill=(50,40,60))
  im=im.rotate(4,expand=True,resample=Image.BICUBIC);im=im.resize((max(1,int(im.width*k)),max(1,int(im.height*k))))
  L.alpha_composite(im,(int(540-im.width/2),int(1450-im.height/2)))
def endc(tag_):
  return lambda L,t,i:end_card(L,t,tagline=tag_)
HOLD=lambda n,last:list(range(0,n))+[last]*36   # 1.2초 멈춤(사진 되는 시간)
def S1a(L,t,i):tag(L,t-0.3,'NEW YORK  03:24');bubble(L,t-1.5,"Can't sleep. It's 3 AM here.",who='JACK')
def S1b(L,t,i):tag(L,t-0.3,'SEOUL  17:24');bubble(L,t-1.1,"3 AM?? I'm watching the sunset.",right=True,who='KAY')
def S1c(L,t,i):
  tag(L,t-0.1,'03:24 NEW YORK',y=80);tag(L,t-0.1,'17:24 SEOUL',y=1000)
  if t>1.4:punch(L,540,1130,'SAME MOMENT.',F(BUN,96),(255,204,0),t-1.4,start=9)
def S1e(L,t,i):
  if t<1.6:punch(L,540,1130,'REAL TIME. REAL SKY.',F(BUN,74),WHITE,t,start=9)
  else:end_card(L,t-1.6,more='EVERY CITY, LIVE')
def S2a(L,t,i):tag(L,t-0.2,'LOFOTEN, NORWAY');kay(L,"They said tonight's the night.",t-1.2)
def S2c(L,t,i):kay(L,'...nothing yet.',t-0.8)
def S2d(L,t,i):kay_local(L,'Der er det!','There it is!',t-1.4)
def S5(c):return lambda L,t,i:polaroid(L,t-4.0,c)
def S5e(L,t,i):note(L,t-1.2,['Next one —',"you're coming.",'— J'])
def S5d(L,t,i):kay(L,'On my way.',t-0.6)
def S1x(L,t,i):punch(L,540,1130,'REAL TIME. REAL SKY.',F(BUN,74),WHITE,t,start=9)
VARIANTS={
 # 1+2 이어 붙인 30초(2026-12-08 사용자 요청): 1의 끝 화면 빼고, 옆 밀기로 2로 넘어감. 배경 음악 tools/reels/music/story12.mp3
 's12':{'OUT':'docs/reels/story3/s12_sky_aurora.mp4','AMBIENT':dict(color='brown',lowpass=900,highpass=80,vol=0.16),'SCENES':[
   dict(dir='s1a',frames=range(0,120),draw=S1a,vox=[('tools/reels/music/'+__import__('os').environ.get('MUSIC','m3_cine'),0),('tools/reels/vox/sfx_msg',1.5)],pv=[2.6]),
   dict(dir='s1b',frames=range(12,120),draw=S1b,vox=('tools/reels/vox/sfx_msg',1.1),pv=[2.6]),
   dict(dir='s1cd',frames=range(0,102),draw=S1c,pv=[2.6]),
   dict(dir='s1cd',frames=[101]*48,draw=S1x,cut=True,pv=[0.9]),
   dict(dir='s2a',frames=range(0,120),draw=S2a,pv=[2.4]),
   dict(dir='s2b',frames=range(0,120),draw=lambda L,t,i:None,pv=[2.6]),
   dict(dir='s2c',frames=range(8,90),draw=S2c,cut=True,pv=[2.0]),
   dict(dir='s2d',frames=range(0,150),draw=S2d,cut=True,vox=('tools/reels/vox/no_derer',1.45),pv=[1.0,3.0]),
   dict(dir='s2d',frames=[149]*75,draw=endc('EVERY CITY, LIVE'),cut=True,pv=[2.0])]},
 's1':{'OUT':'docs/reels/story3/s1_same_sky.mp4','SCENES':[   # 15초판(2026-12-08 사용자 요청: 뉴욕 타임스스퀘어 밤 03:24 = 서울 노을 17:24)
   dict(dir='s1a',frames=range(0,120),draw=S1a,vox=[('tools/reels/music/'+__import__('os').environ.get('MUSIC','m3_cine'),0),('tools/reels/vox/sfx_msg',1.5)],pv=[1.0,2.8]),
   dict(dir='s1b',frames=range(12,120),draw=S1b,vox=('tools/reels/vox/sfx_msg',1.1),pv=[0.4,2.6]),
   dict(dir='s1cd',frames=range(0,102),draw=S1c,pv=[0.6,2.6]),
   dict(dir='s1cd',frames=[101]*48,draw=S1x,cut=True,pv=[0.9]),
   dict(dir='s1cd',frames=[101]*75,draw=endc('EVERY CITY, LIVE'),cut=True,pv=[2.0])]},
 's2':{'OUT':'docs/reels/story3/s2_aurora.mp4','SCENES':[
   dict(dir='s2a',frames=range(0,120),draw=S2a,pv=[2.4]),
   dict(dir='s2b',frames=range(0,120),draw=lambda L,t,i:None,pv=[2.6]),
   dict(dir='s2c',frames=range(8,90),draw=S2c,cut=True,pv=[2.0]),
   dict(dir='s2d',frames=range(0,150),draw=S2d,cut=True,vox=('tools/reels/vox/no_derer',1.45),pv=[1.0,3.0]),
   dict(dir='s2d',frames=[149]*75,draw=endc('CHASE THE AURORA'),cut=True,pv=[2.0])]},
 's5':{'OUT':'docs/reels/story3/s5_postcards.mp4','SCENES':[
   dict(dir='s5a',frames=HOLD(120,119),draw=S5('Paris'),pv=[2.0,4.9]),
   dict(dir='s5b',frames=HOLD(120,119),draw=S5('Iceland'),pv=[4.9]),
   dict(dir='s5c',frames=HOLD(120,119),draw=S5('Kathmandu'),pv=[1.0,4.9]),
   dict(dir='s5e',frames=range(0,75),draw=S5e,pv=[2.4]),
   dict(dir='s5d',frames=range(0,90),draw=S5d,pv=[2.0]),
   dict(dir='s5d',frames=[89]*75,draw=endc('WHERE WOULD YOU GO?'),cut=True,pv=[2.0])]},
}
WHOOSH=False   # 장면 넘김 소리 없음(2026-12-08 사용자 결정)
AMBIENT=dict(color='brown',lowpass=900,highpass=80,vol=0.3)
