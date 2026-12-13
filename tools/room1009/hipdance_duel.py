# 엉덩이춤 대결 릴스(2026-12-13 엉덩이춤대결1): hipdance2_video.js를 VW=270 VH=700 DSF=2 NOCAP=1 KEEP=<폴더>로 케이·베스 따로 찍은 프레임을
#  1080×1920 한 장면에 나란히 붙이고 자막을 말하는 사람 쪽에 넣음. 소리는 왼쪽(케이) 녹화의 a.wav(방 음악 + 네 줄 목소리)
# 겉 디자인(2026-12-13 춤대결3, 사용자 시안 A 'Neon Arcade' 영어판): Monoton 제목 HIP SHAKE + Bungee SHOWDOWN, 네온 분홍(K)·하늘(BESS),
#  빛나는 VS 동그라미, 분홍→하늘 가운데 선, 말하는 쪽 테두리 자막 상자(Montserrat Bold), 아래 'WHO WON? K or BESS'. 글꼴은 fonts/(OFL)
# 사용: python3 hipdance_duel.py <왼쪽 폴더> <오른쪽 폴더> <저장.mp4>
#  다른 상대(2026-12-13 춤대결3): RN=SERENA(오른쪽 이름) CAPS='[[시작,끝,0|1,"자막"],...]'
import sys,os,subprocess,tempfile,json
from PIL import Image,ImageDraw,ImageFont,ImageFilter
L,R,OUT=sys.argv[1:4]
FD=os.path.join(os.path.dirname(os.path.abspath(__file__)),'fonts')
def font(name,n,w=None):
  f=ImageFont.truetype(os.path.join(FD,name),n)
  if w:f.set_variation_by_axes([w])
  return f
MONO=lambda n:font('Monoton-Regular.ttf',n);BUN=lambda n:font('Bungee-Regular.ttf',n);MS=lambda n,w=700:font('Montserrat-VF.ttf',n,w)
PINK,PINK2,CYAN,CYAN2,WH=(255,79,180),(255,127,200),(34,216,255),(127,246,255),(255,255,255)
Y0,Y1=310,1710   # 인물 화면 위·아래
CAP=[(1.5,4.3,0,"Okay, I was dancing. Want to join?"),(4.6,7.6,1,"Oh, you want to compete? Adorable."),
     (8.4,11.2,0,"Out of breath? No. Totally normal."),(11.3,14.8,1,"Eyes up here, darlings. Eventually.")]
if os.environ.get('CAPS'):CAP=json.loads(os.environ['CAPS'])
RN=os.environ.get('RN','BESS')
fl=sorted(x for x in os.listdir(L) if x.endswith('.png'));fr=sorted(x for x in os.listdir(R) if x.endswith('.png'))
n=min(len(fl),len(fr));tmp=tempfile.mkdtemp()
W,H=1080,1920
def glow(layer,r,k=2):   # 빛: 흐린 사본을 k번 겹친 뒤 원본
  g=layer.filter(ImageFilter.GaussianBlur(r));out=Image.new('RGBA',layer.size)
  for _ in range(k):out=Image.alpha_composite(out,g)
  return Image.alpha_composite(out,layer)
def neon_text(xy,t,f,col,r=14,k=3,**kw):
  ly=Image.new('RGBA',(W,H));ImageDraw.Draw(ly).text(xy,t,font=f,fill=col+(255,),anchor='mm',**kw);return glow(ly,r,k)
def wrap(d,t,font,w):
  out,cur=[], ''
  for wd in t.split():
    c=(cur+' '+wd).strip()
    if d.textlength(c,font=font)>w and cur:out.append(cur);cur=wd
    else:cur=c
  return out+[cur]
# 배경: 가운데 위쪽이 밝은 보라 → 가장자리 검보라
bg=Image.new('RGB',(W,H));px=bg.load()
for y in range(H):
  for x in range(0,W):
    dd=min(1,(((x-540)/900)**2+((y-560)/1300)**2)**.5/.7)
    px[x,y]=(int(58+(11-58)*dd),int(13+(6-13)*dd),int(77+(20-77)*dd))
# 위·아래 꾸밈(인물 화면 위에 덮음)
ov=Image.new('RGBA',(W,H))
ov=Image.alpha_composite(ov,neon_text((540,78),"HIP SHAKE",MONO(108),PINK,16,3))
ov=Image.alpha_composite(ov,neon_text((540,166),"SHOWDOWN",BUN(46),CYAN2,12,2,stroke_width=0))
# 가운데 선(분홍→하늘)
ln=Image.new('RGBA',(W,H));dl=ImageDraw.Draw(ln)
for y in range(Y0,Y1):
  a=(y-Y0)/(Y1-Y0);dl.line([(538,y),(542,y)],fill=(int(PINK[0]+(CYAN2[0]-PINK[0])*a),int(PINK[1]+(CYAN2[1]-PINK[1])*a),int(PINK[2]+(CYAN2[2]-PINK[2])*a),255))
ov=Image.alpha_composite(ov,glow(ln,8,2))
# 이름표(알약)
def pill(cx,cy,t,col,txt):
  ly=Image.new('RGBA',(W,H));d=ImageDraw.Draw(ly);f=BUN(54);tw=d.textlength(t,font=f);w=tw+90
  d.rounded_rectangle([cx-w/2,cy-44,cx+w/2,cy+44],radius=44,fill=(11,6,20,200),outline=col+(255,),width=6)
  g=glow(ly,12,2);d=ImageDraw.Draw(g);d.text((cx,cy+3),t,font=f,fill=txt+(255,),anchor='mm');return g
ov=Image.alpha_composite(ov,pill(220,258,"K",PINK,PINK2))
ov=Image.alpha_composite(ov,pill(860,258,RN,CYAN,CYAN2))
# VS 동그라미
vs=Image.new('RGBA',(W,H));d=ImageDraw.Draw(vs);d.ellipse([540-74,258-68,540+68,258+68],outline=PINK+(255,),width=14)
vs=glow(vs,18,3);d=ImageDraw.Draw(vs);d.ellipse([540-70,258-64,540+64,258+64],fill=(11,6,20,255),outline=WH+(255,),width=7)
d.ellipse([540-60,258-55,540+55,258+55],outline=CYAN+(150,),width=3);d.text((540,262),"VS",font=BUN(54),fill=WH+(255,),anchor='mm')
ov=Image.alpha_composite(ov,vs)
# 아래 문구: WHO WON? K or BESS ▼
f=BUN(58);parts=[("WHO WON?  ",WH),("K",PINK2),(" or ",WH),(RN,CYAN2)]
dd=ImageDraw.Draw(Image.new('RGBA',(1,1)));tot=sum(dd.textlength(t,font=f) for t,_ in parts)+60;x=540-tot/2
bt=Image.new('RGBA',(W,H));d=ImageDraw.Draw(bt)
for t,c in parts:d.text((x,1815),t,font=f,fill=c+(255,),anchor='lm');x+=d.textlength(t,font=f)
d.polygon([(x+18,1800),(x+58,1800),(x+38,1834)],fill=PINK2+(255,))
ov=Image.alpha_composite(ov,Image.alpha_composite(Image.new('RGBA',(W,H)),glow(bt,10,2)))
# 자막 상자(미리 만들어 둠)
caps=[]
for a,b,side,tx in CAP:
  ly=Image.new('RGBA',(W,H));d=ImageDraw.Draw(ly);ft=MS(40,700);ls=wrap(d,tx,ft,440);col=PINK if side==0 else CYAN
  cx=270+540*side;h=len(ls)*54+44;y1=1680;y0=y1-h
  d.rounded_rectangle([cx-246,y0,cx+246,y1],radius=30,fill=(10,0,20,190),outline=col+(255,),width=5)
  g=glow(ly,10,1);d=ImageDraw.Draw(g)
  for j,s in enumerate(ls):d.text((cx,y0+22+27+j*54),s,font=ft,fill=WH+(255,),anchor='mm')
  caps.append((a,b,g))
for i in range(n):
  t=i*.04;im=bg.copy()
  im.paste(Image.open(os.path.join(L,fl[i])).convert('RGB'),(0,Y0));im.paste(Image.open(os.path.join(R,fr[i])).convert('RGB'),(540,Y0))
  im=Image.alpha_composite(im.convert('RGBA'),ov)
  for a,b,g in caps:
    if a<=t<b:im=Image.alpha_composite(im,g)
  im.convert('RGB').save(os.path.join(tmp,'%05d.png'%i))
subprocess.run(['ffmpeg','-loglevel','error','-y','-framerate','25','-i',os.path.join(tmp,'%05d.png'),'-i',os.path.join(L,'a.wav'),
  '-c:a','aac','-b:a','160k','-shortest','-vf','format=yuv420p','-c:v','libx264','-crf','20','-movflags','+faststart',OUT],check=True)
for i in (int(n*.1),int(n*.35),int(n*.6),int(n*.85)):os.replace(os.path.join(tmp,'%05d.png'%i),OUT.replace('.mp4','_%d.png'%i))
print('saved',OUT,n*.04)
