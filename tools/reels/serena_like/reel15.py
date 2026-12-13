# 15초 릴스 합치기. python3 reel15.py <3D프레임폴더> <sfA> <sfB> <line.mp3> <저장.mp4|preview.jpg>
import sys,os,math,json,subprocess,wave,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
FD,SA,SB,LINE,OUT=sys.argv[1:6]
W,H,FPS,DUR=1080,1920,30,15.0
ZH='/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc';DB='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
F=lambda p,s:ImageFont.truetype(p,s)
VO=6.7;TAP=11.2
EN="So it's \"I show my butt, you hit like\"?";KO="엉덩이 보여 줄 테니 라이크 눌러라, 이거야?"
HJ=json.load(open(os.path.join(FD,'heart.json')))
ease=lambda u:1-(1-max(0,min(1,u)))**3
BG=Image.new('RGB',(W,H));g=ImageDraw.Draw(BG)
for y in range(H):c=y/H;g.line([(0,y),(W,y)],fill=(int(58+20*c),int(32+8*c),int(48+10*c)))
def heart(d,cx,cy,s,fill):
  pts=[(cx+s*16*math.sin(t)**3/17,cy-s*(13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t))/17) for t in np.linspace(0,2*math.pi,60)];d.polygon(pts,fill=fill)
def frame3d(t,prev=None):
  i=int(round(t*FPS));n=f'f{i:04d}'
  if not os.path.exists(os.path.join(FD,n+'.png')):
    c=sorted(f for f in os.listdir(FD) if f.endswith('.png'));n=min(c,key=lambda f:abs(int(f[1:5])-i))[:-4]
  return Image.open(os.path.join(FD,n+'.png')).convert('RGB').resize((W,H),Image.LANCZOS),HJ.get(n)
PLATE=Image.open(os.environ.get('PLATE','/tmp/claude-0/s/249520076231/scratchpad/plate/plate.png')).convert('RGB').resize((W,H),Image.LANCZOS).filter(ImageFilter.GaussianBlur(7))
def face(folder,t,t0):
  fs=sorted(os.listdir(folder));i=min(len(fs)-1,max(0,int((t-t0)*FPS)));f=Image.open(os.path.join(folder,fs[i])).convert('RGB').resize((1500,1500),Image.LANCZOS)
  a=np.asarray(f).astype(np.float32);r,g,b=a[...,0],a[...,1],a[...,2];m=np.maximum(r,b);k=g-m
  al=np.clip(1-(k-25)/60,0,1);a[...,1]=np.where(k>0,np.minimum(g,m+ (g-m)*0.15),g)
  fi=Image.fromarray(a.clip(0,255).astype(np.uint8));ma=Image.fromarray((al*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1))
  im=PLATE.copy();im.paste(fi,((W-1500)//2,420),ma);return im
def render(t):
  if 6.4<=t<9.4:
    im=face(SA,t,6.4);d=ImageDraw.Draw(im)
    d.text((475,470),"SERENA",font=F(DB,64),fill=(255,215,106),anchor='mm',stroke_width=5,stroke_fill=(0,0,0))
    if VO-.05<=t<=VO+2.6:
      d.text((475,1390),EN,font=F(DB,40),fill=(255,255,255),anchor='mm',stroke_width=4,stroke_fill=(0,0,0))
      d.text((475,1460),KO,font=F(ZH,44),fill=(255,225,140),anchor='mm',stroke_width=4,stroke_fill=(0,0,0))
    return im
  if t>=13.4:return face(SB,t,13.4)
  im,hp=frame3d(t);d=ImageDraw.Draw(im)
  if 10.4<=t<12.4 and hp:
    hx,hy=hp[0]*W,hp[1]*H
    if t>=TAP:
      u=min(1,(t-TAP)/.6)
      for k in range(10):
        an=k*math.pi/5+.3;r=50+190*ease(u);s=max(0,22*(1-u))
        if s>0:heart(d,hx+r*math.cos(an),hy+r*math.sin(an),s,(255,80,120))
    p=ease((t-10.5)/.6) if t<TAP else 1-ease((t-TAP-.25)/.5)
    if p>0:
      fy=hy+30+(1-p)*900;fl=Image.new('RGBA',(W,H));fd=ImageDraw.Draw(fl)
      fd.rounded_rectangle([hx-46,fy,hx+46,fy+900],radius=46,fill=(236,190,165,255));fd.rounded_rectangle([hx-32,fy+10,hx+32,fy+76],radius=26,fill=(245,212,200,255))
      fl=fl.filter(ImageFilter.GaussianBlur(1.5));im.paste(fl,(0,0),fl)
  if t<.35:im=Image.blend(Image.new('RGB',(W,H)),im,t/.35)
  return im
if OUT.endswith('.jpg'):
  ts=[.3,1.4,2.0,2.6,3.2,3.8,4.4,5.0,5.6,6.2,7.4,8.6,9.8,10.8,11.3,11.9,12.8,14.5];sw,sh=270,480
  S=Image.new('RGB',(sw*6,sh*3))
  for i,t in enumerate(ts):
    fr=render(t).resize((sw,sh));dd=ImageDraw.Draw(fr);dd.text((6,6),f"{t:.1f}s",font=F(DB,22),fill=(255,255,0),stroke_width=2,stroke_fill=(0,0,0));S.paste(fr,((i%6)*sw,(i//6)*sh))
  S.save(OUT,quality=90);sys.exit()
SR=44100;N=int(DUR*SR);tt=np.arange(N)/SR;mix=np.zeros(N);beat=60/96
chords=[[220,261.6,329.6],[174.6,220,261.6],[196,246.9,293.7],[164.8,196,246.9]]
for b in range(int(DUR/beat/4)+1):
  st=b*4*beat
  for f0 in chords[b%4]:
    m=(tt>=st)&(tt<st+4*beat);x=tt[m]-st;mix[m]+=.05*np.sin(2*np.pi*f0*x)*np.exp(-x*.6)
  for q in range(4):
    s0=st+q*beat;i0=int(s0*SR);L=int(.25*SR)
    if i0+L<N:x=np.arange(L)/SR;mix[i0:i0+L]+=.35*np.sin(2*np.pi*(50+80*np.exp(-x*30))*x)*np.exp(-x*14)
    i1=int((s0+beat/2)*SR);L2=int(.05*SR)
    if i1+L2<N:mix[i1:i1+L2]+=.05*np.random.randn(L2)*np.exp(-np.arange(L2)/SR*80)
mix[int(6.4*SR):int(9.4*SR)]*=.45
i0=int(TAP*SR);L=int(.18*SR);x=np.arange(L)/SR;mix[i0:i0+L]+=.5*np.sin(2*np.pi*(900+600*np.exp(-x*40))*x)*np.exp(-x*25)
mix[-int(.5*SR):]*=np.linspace(1,0,int(.5*SR))
v=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',LINE,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,dtype=np.float32)
i0=int(VO*SR);mix[i0:i0+len(v)]+=v[:N-i0]*.95
mix=np.clip(mix,-1,1);wav=OUT+'.wav'
with wave.open(wav,'wb') as w_:w_.setnchannels(1);w_.setsampwidth(2);w_.setframerate(SR);w_.writeframes((mix*32000).astype(np.int16).tobytes())
tmp=OUT+'.tmp.mp4'
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',wav,'-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-shortest',tmp],stdin=subprocess.PIPE)
for i in range(int(DUR*FPS)):p.stdin.write(render(i/FPS).tobytes())
p.stdin.close();p.wait()
if p.returncode==0:os.replace(tmp,OUT);os.remove(wav);print('ok',OUT)
