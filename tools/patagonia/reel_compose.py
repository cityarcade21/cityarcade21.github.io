# 사용: python3 tools/patagonia/reel_compose.py 장면폴더(reel_capture.js 결과) 글꼴폴더(Bungee·ChakraPetch·IBM Plex Sans Italic, Google Fonts OFL) sfx/kay 출력.mp4
# 엘 찰텐 릴스 합성: 게임 장면(rv/<장면>/*.jpg, 30fps 1080x1920) + 글자 효과 + 장면 넘김 + 케이 목소리·바람 소리
# 사용: python3 rv_comp.py 장면폴더 글꼴폴더 케이목소리폴더 출력.mp4
import sys,os,math,random,subprocess
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageChops,ImageEnhance
RV,FD,VOX,OUT=sys.argv[1:5]
W,H,FPS=1080,1920,30
SAFE=(60,250,890,1500)   # 글자 안전 영역(쇼츠·릴스 겸용)
BUN=os.path.join(FD,'Bungee-Regular.ttf');CHK=os.path.join(FD,'ChakraPetch-Bold.ttf');ITA=os.path.join(FD,'PlexIt.ttf')
def F(path,size):return ImageFont.truetype(path,size)
def FI(size):
  f=ImageFont.truetype(ITA,size)
  try:f.set_variation_by_name('Bold Italic')
  except Exception:pass
  return f
HOT=(255,79,163);AMB=(255,207,110);CYAN=(54,226,255);MINT=(157,255,200);INK=(14,8,34)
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
  n=int(clamp(t*cps,0,len(s)));sub=s[:n]
  d=ImageDraw.Draw(layer);d.text((x,y),sub,font=f,fill=fill+(255,),stroke_width=stroke,stroke_fill=INK+(255,))
  if cursor and n<len(s) and int(t*6)%2==0:
    w=d.textlength(sub,font=f);d.rectangle([x+w+4,y+6,x+w+14,y+f.size],fill=fill+(255,))

def kay(layer,s,t,y=1330):
  # 케이 대사: 노란 기울임, 아래서 살짝 올라오며
  if t<0:return
  a=int(255*clamp(t*4,0,1));oy=(1-ease(t*3))*30
  f1=F(CHK,50);d=ImageDraw.Draw(layer);x=SAFE[0]+28
  w=d.textlength('Kay: ',font=f1);fs=54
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

def counter(layer,x,y,t,target=55,dur=0.9):
  v=int(round(target*ease(t/dur)))if t>0 else 0
  f=F(BUN,230);d=ImageDraw.Draw(layer)
  d.text((x+10,y+10),f'{v}',font=f,fill=HOT+(255,));d.text((x,y),f'{v}',font=f,fill=(255,255,255,255),stroke_width=8,stroke_fill=INK+(255,))
  w=d.textlength(f'{v}',font=f)
  d.text((x+w+18,y+60),'KM/H',font=F(CHK,64),fill=CYAN+(255,),stroke_width=5,stroke_fill=INK+(255,))
  d.text((x+w+18,y+130),'WIND',font=F(CHK,64),fill=(255,255,255,255),stroke_width=5,stroke_fill=INK+(255,))

def underline(layer,x,y,w,t,col=CYAN,h=10):
  if t<=0:return
  ImageDraw.Draw(layer).rectangle([x,y,x+w*ease(t/0.4),y+h],fill=col+(255,))

def progress(layer,frac):
  # 맨 위 진행 막대(가림 영역이라 장식만)
  d=ImageDraw.Draw(layer);d.rectangle([0,0,W,10],fill=(255,255,255,50));d.rectangle([0,0,int(W*frac),10],fill=HOT+(230,))

# ---------- 장면 목록: (폴더, 쓸 프레임 범위, 그리기 함수, 흔들림) ----------
def load(name,i):return Image.open(os.path.join(RV,name,f'{i:04d}.jpg')).convert('RGB')
def sc_wind(L,t,i):
  counter(L,SAFE[0]+10,640,t-0.15)
  letters(L,SAFE[0]+12,560,'THE WIND IS LIVE',F(BUN,66),(255,255,255),t-0.05,per=0.035)
  underline(L,SAFE[0]+12,945,560,t-0.9)
  if 1.25<t<2.2:punch(L,470,1060,'GUST 85!',F(BUN,96),(255,154,106),t-1.25,start=2.6)
  kay(L,'Whoa! This wind wants my car.',t-1.6)
def sc_ripio(L,t,i):
  punch(L,470,520,'RIPIO',F(BUN,190),(255,255,255),t-0.05)
  typew(L,SAFE[0]+12,650,'gravel roads. dust behind you.',F(CHK,50),AMB,t-0.4)
  kay(L,'Easy, Kay. Easy on the ripio.',t-1.2)
def sc_guan(L,t,i):
  warn_sign(L,745,700,t-0.35,size=150)
  letters(L,SAFE[0]+12,360,'GUANACO',F(BUN,104),(255,255,255),t-0.1,per=0.05,shadow=(7,7))
  letters(L,SAFE[0]+12,480,'CROSSING',F(BUN,104),(255,204,0),t-0.35,per=0.05,shadow=(7,7))
  kay(L,"Hey, it's a guanaco! Hi, buddy.",t-1.3)
def sc_vill(L,t,i):
  f=F(BUN,108);letters(L,SAFE[0]+12,640,'EL CHALTÉN',f,(255,255,255),t-0.1,per=0.07,dur=0.5,mode='up',shadow=(7,7))
  underline(L,SAFE[0]+14,780,330,t-0.8,col=AMB,h=6)
  typew(L,SAFE[0]+14,810,'PATAGONIA · ARGENTINA',F(CHK,46),CYAN,t-0.9,cps=30,cursor=False)
  kay(L,"That's Fitz Roy. Wow.",t-1.4)
def sc_stars(L,t,i):
  if t<1.9:
    letters(L,SAFE[0]+12,660,'SOUTHERN',F(BUN,100),(255,255,255),t-0.1,per=0.05,mode='up')
    letters(L,SAFE[0]+12,775,'CROSS',F(BUN,100),(255,255,255),t-0.3,per=0.06,mode='up')
    kay(L,'Wrong side of the world, right stars.',t-0.5)
  else:   # 끝 화면: 어둡게 + 게임 이름이 쾅
    u=t-1.9;dk=Image.new('RGBA',(W,H),(8,4,20,int(170*clamp(u*3,0,1))));L.alpha_composite(dk)
    punch(L,475,690,'CITY',F(BUN,170),(255,255,255),u,start=1.9,shadow=(10,10))
    punch(L,475,860,'ARCADE',F(BUN,170),(255,255,255),u-0.12,start=1.9,shadow=(10,10))
    if u>0.45:letters(L,SAFE[0]+60,990,'DRIVE THE REAL WORLD',F(CHK,52),HOT,u-0.45,per=0.02,mode='up',stroke=4)
    if u>0.7:typew(L,SAFE[0]+70,1080,'cityarcade21.github.io',F(CHK,50),MINT,u-0.7,cps=60)
SC=[('wind',range(0,96),sc_wind,(1.25,1.9)),('ripio',range(0,84),sc_ripio,None),('guanaco',range(0,96),sc_guan,None),
    ('village',range(10,90),sc_vill,None),('stars',range(0,108),sc_stars,None)]
XF=6   # 장면 넘김 프레임 수(빠른 옆 밀기 + 흐림)

def shake(img,t,win):
  if not win or not(win[0]<t<win[1]):return img
  k=1-(t-win[0])/(win[1]-win[0]);dx=int(random.uniform(-16,16)*k);dy=int(random.uniform(-10,10)*k)
  out=img.crop((max(0,-dx),max(0,-dy),W-max(0,dx),H-max(0,dy))).resize((W,H));return out
def flash(img,t,win):
  if not win or not(win[0]<t<win[0]+0.15):return img
  return Image.blend(img,Image.new('RGB',(W,H),(255,250,240)),0.55*(1-(t-win[0])/0.15))
def hblur(img,amt):
  if amt<1:return img
  s=img.resize((max(8,int(W/amt)),H),Image.BILINEAR);return s.resize((W,H),Image.BILINEAR)

def scene_frames(k):
  name,rng,fn,win=SC[k];out=[]
  for j,i in enumerate(rng):
    t=j/FPS;base=load(name,i);base=shake(base,t,win);base=flash(base,t,win)
    zoom=1+0.035*j/len(rng)   # 아주 천천히 다가감
    if zoom>1.001:cw,ch=int(W/zoom),int(H/zoom);base=base.crop(((W-cw)//2,(H-ch)//2,(W-cw)//2+cw,(H-ch)//2+ch)).resize((W,H),Image.BICUBIC)
    L=Image.new('RGBA',(W,H),(0,0,0,0));fn(L,t,j)
    im=base.convert('RGBA');im.alpha_composite(L);out.append(im.convert('RGB'))
  return out

proc=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-',
  '-c:v','libx264','-preset','medium','-crf','19','-pix_fmt','yuv420p',os.path.join(os.path.dirname(OUT),'_v.mp4')],stdin=subprocess.PIPE)
total=sum(len(s[1]) for s in SC)-XF*(len(SC)-1);n=0;starts=[]
prev=None
for k in range(len(SC)):
  fr=scene_frames(k);starts.append(n- (XF if prev else 0) if prev else 0)
  if prev:
    tail=prev[-XF:];head=fr[:XF]
    for m in range(XF):
      a=(m+1)/(XF+1);A=hblur(tail[m],2+10*a);B=hblur(head[m],2+10*(1-a))
      sh=int(W*0.25*a);A=ImageChops.offset(A,-sh,0);B=ImageChops.offset(B,int(W*0.25*(1-a)),0)
      im=Image.blend(A,B,a);L=Image.new('RGBA',(W,H),(0,0,0,0));progress(L,n/total);im=im.convert('RGBA');im.alpha_composite(L)
      proc.stdin.write(im.convert('RGB').tobytes());n+=1
    fr=fr[XF:]
  body=fr[:-XF] if k<len(SC)-1 else fr
  for im in body:
    L=Image.new('RGBA',(W,H),(0,0,0,0));progress(L,n/total);im=im.convert('RGBA');im.alpha_composite(L)
    proc.stdin.write(im.convert('RGB').tobytes());n+=1
  prev=fr
proc.stdin.close();proc.wait()
T=n/FPS
# ---------- 소리: 바람(갈색 잡음), 돌풍 때 크게, 장면 넘김 '휙', 케이 목소리 ----------
st=[0];acc=0
for k in range(1,len(SC)):acc+=len(SC[k-1][1])-XF;st.append(acc/FPS)
vox=[('pg_wind_1',st[0]+1.6),('pg_gravel_1',st[1]+1.2),('pg_guanaco_0',st[2]+1.3),('city_patagonia_1',st[3]+1.4),('pg_stars_1',st[4]+0.5)]
args=['ffmpeg','-loglevel','error','-y','-i',os.path.join(os.path.dirname(OUT),'_v.mp4'),
  '-f','lavfi','-t',f'{T:.2f}','-i','anoisesrc=color=brown:amplitude=0.6:sample_rate=44100']
for v,_ in vox:args+=['-i',os.path.join(VOX,v+'.mp3')]
fc=[f"[1:a]lowpass=f=650,highpass=f=70,volume='0.55+0.9*between(t,{st[0]+1.25},{st[0]+2.1})':eval=frame,afade=t=in:d=0.4,afade=t=out:st={T-1:.2f}:d=1[wind]"]
# 장면 넘김 휙: 짧은 흰 잡음을 높은 음으로 쓸어 올림
wh=[]
for k,s in enumerate(st[1:]):
  fc.append(f"anoisesrc=color=white:amplitude=0.5:sample_rate=44100:d=0.35,highpass=f=1500,lowpass=f=6000,afade=t=in:d=0.12,afade=t=out:st=0.15:d=0.2,volume=0.5,adelay={int((s-0.1)*1000)}|{int((s-0.1)*1000)}[w{k}]");wh.append(f'[w{k}]')
vs=[]
for k,(v,tt) in enumerate(vox):fc.append(f"[{2+k}:a]aresample=44100,volume=2.2,adelay={int(tt*1000)}|{int(tt*1000)}[k{k}]");vs.append(f'[k{k}]')
fc.append('[wind]'+''.join(wh)+''.join(vs)+f'amix=inputs={1+len(wh)+len(vs)}:normalize=0,alimiter=limit=0.9,atrim=0:{T:.2f}[a]')
args+=['-filter_complex',';'.join(fc),'-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','160k','-movflags','+faststart','-shortest',OUT]
subprocess.run(args,check=True)
os.remove(os.path.join(os.path.dirname(OUT),'_v.mp4'))
print('ok',n,'frames',round(T,2),'s','scene starts',[round(s,2) for s in st])
