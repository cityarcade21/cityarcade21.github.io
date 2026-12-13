# 엉덩이춤 대결 릴스(2026-12-13 엉덩이춤대결1): hipdance2_video.js를 VW=270 VH=700 DSF=2 NOCAP=1 KEEP=<폴더>로 케이·베스 따로 찍은 프레임을
#  1080×1920 한 장면에 나란히 붙이고 자막을 말하는 사람 쪽에 넣음. 소리는 왼쪽(케이) 녹화의 a.wav(방 음악 + 네 줄 목소리)
# 사용: python3 hipdance_duel.py <왼쪽 폴더> <오른쪽 폴더> <저장.mp4>
import sys,os,subprocess,tempfile
from PIL import Image,ImageDraw,ImageFont
L,R,OUT=sys.argv[1:4]
F='/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc'
f=lambda n:ImageFont.truetype(F,n)
CAP=[(1.5,4.3,0,"Okay, I was dancing. Want to join?"),(4.6,7.6,1,"Oh, you want to compete? Adorable."),
     (8.4,11.2,0,"Out of breath? No. Totally normal."),(11.3,14.8,1,"Eyes up here, darlings. Eventually.")]
fl=sorted(x for x in os.listdir(L) if x.endswith('.png'));fr=sorted(x for x in os.listdir(R) if x.endswith('.png'))
n=min(len(fl),len(fr));tmp=tempfile.mkdtemp()
def wrap(d,t,font,w):
  out,cur=[], ''
  for wd in t.split():
    c=(cur+' '+wd).strip()
    if d.textlength(c,font=font)>w and cur:out.append(cur);cur=wd
    else:cur=c
  return out+[cur]
bg=Image.new('RGB',(1080,1920))
d=ImageDraw.Draw(bg)
for y in range(1920):d.line([(0,y),(1080,y)],fill=(int(30+20*y/1920),10,int(40+25*y/1920)))
d.text((540,130),"엉덩이춤 대결",font=f(92),fill=(255,230,120),anchor='mm',stroke_width=4,stroke_fill=(90,20,60))
d.text((270,250),"K",font=f(64),fill=(255,120,170),anchor='mm',stroke_width=3,stroke_fill=(0,0,0))
d.text((540,250),"VS",font=f(54),fill=(255,255,255),anchor='mm',stroke_width=3,stroke_fill=(0,0,0))
d.text((810,250),"BESS",font=f(64),fill=(120,200,255),anchor='mm',stroke_width=3,stroke_fill=(0,0,0))
d.text((540,1800),"누가 이겼나요? 댓글로 K / BESS",font=f(52),fill=(255,255,255),anchor='mm',stroke_width=3,stroke_fill=(0,0,0))
for i in range(n):
  t=i*.04;im=bg.copy()
  im.paste(Image.open(os.path.join(L,fl[i])).convert('RGB'),(0,310));im.paste(Image.open(os.path.join(R,fr[i])).convert('RGB'),(540,310))
  d=ImageDraw.Draw(im);d.line([(540,310),(540,1710)],fill=(255,255,255),width=4)
  for a,b,side,tx in CAP:
    if a<=t<b:
      ft=f(38);ls=wrap(d,tx,ft,480);y0=1600-len(ls)*25
      for j,ln in enumerate(ls):d.text((270+540*side,y0+j*50),ln,font=ft,fill=(255,255,255),anchor='mm',stroke_width=4,stroke_fill=(0,0,0))
  im.save(os.path.join(tmp,'%05d.png'%i))
subprocess.run(['ffmpeg','-loglevel','error','-y','-framerate','25','-i',os.path.join(tmp,'%05d.png'),'-i',os.path.join(L,'a.wav'),
  '-c:a','aac','-b:a','160k','-shortest','-vf','format=yuv420p','-c:v','libx264','-crf','20','-movflags','+faststart',OUT],check=True)
for i in (int(n*.1),int(n*.35),int(n*.6),int(n*.85)):os.replace(os.path.join(tmp,'%05d.png'%i),OUT.replace('.mp4','_%d.png'%i))
print('saved',OUT,n*.04)
