# 엘 찰텐 릴스 영상(2026-12-04): python3 tools/patagonia/reel_video.py 장면폴더(s1~s5.png) 출력.mp4. 장면은 reel_scenes.js로 찍음
# 엘 찰텐 릴스 영상: 장면 배경(s1~s5.png)은 천천히 확대, 자막은 투명 그림으로 고정. 15초, 1080×1920 30fps, 바람 소리(합성)
import subprocess,os,sys
from PIL import Image,ImageDraw,ImageFont
D=sys.argv[1];OUT=sys.argv[2];FB='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
W,H=1080,1920;LEFT,RIGHT=60,190
# 순서: 첫 장면이 바로 눈길을 끌게(실시간 바람 숫자) → 자갈길 → 과나코 → 노을 마을 → 남십자성(끝 장면 다음 다시 처음)
S=[('s2.png','THE WIND IS LIVE','Real Patagonian wind pushes your car',600),
   ('s3.png','RIPIO','Gravel roads, dust behind you',360),
   ('s4.png','GUANACOS','They cross whenever they want',360),
   ('s1.png','EL CHALTÉN','Real streets at the end of the world',360),
   ('s5.png','SOUTHERN CROSS','Clear night, no city lights',770)]
def text(d,xy,t,f,fill):
  x,y=xy
  for dx,dy in [(-4,0),(4,0),(0,-4),(0,4),(-3,-3),(3,3),(-3,3),(3,-3)]: d.text((x+dx,y+dy),t,font=f,fill=(10,6,24,255))
  d.text((x,y),t,font=f,fill=fill)
def fit(d,t,size,maxw):
  while True:
    f=ImageFont.truetype(FB,size)
    if d.textlength(t,font=f)<=maxw or size<30: return f
    size-=4
for k,(fn,t1,t2,y) in enumerate(S):
  im=Image.new('RGBA',(W,H),(0,0,0,0));d=ImageDraw.Draw(im);mw=W-RIGHT-LEFT-20
  f1=fit(d,t1,96,mw);f2=fit(d,t2,44,mw)
  text(d,(LEFT+10,y),t1,f1,(255,255,255,255));text(d,(LEFT+14,y+f1.size+22),t2,f2,(255,207,110,255))
  if k==len(S)-1:   # 끝 장면: 게임 이름
    f3=ImageFont.truetype(FB,40);text(d,(LEFT+14,y+f1.size+90),'cityarcade21.github.io',f3,(157,255,200,255))
  im.save(os.path.join(D,f'cap{k}.png'))
DUR=3.2;XF=0.4;FPS=30;N=int(DUR*FPS)
args=['ffmpeg','-loglevel','error','-y']
for k,(fn,*_) in enumerate(S): args+=['-loop','1','-t',str(DUR),'-i',os.path.join(D,fn)]
for k in range(len(S)): args+=['-loop','1','-t',str(DUR),'-i',os.path.join(D,f'cap{k}.png')]
T=len(S)*DUR-(len(S)-1)*XF
args+=['-f','lavfi','-t',str(T),'-i','anoisesrc=color=brown:amplitude=0.5:sample_rate=44100']
fc=[]
for k in range(len(S)):
  z=f"zoompan=z='1+0.06*on/{N}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={N}:s={W}x{H}:fps={FPS}"
  fc.append(f"[{k}:v]scale={W*2}:{H*2},{z},setsar=1[b{k}]")
  fc.append(f"[{len(S)+k}:v]format=rgba,fade=t=in:st=0.25:d=0.35:alpha=1[c{k}]")
  fc.append(f"[b{k}][c{k}]overlay=0:0:shortest=1,format=yuv420p,trim=duration={DUR},setpts=PTS-STARTPTS[v{k}]")
prev='v0';off=0
for k in range(1,len(S)):
  off+=DUR-XF;fc.append(f"[{prev}][v{k}]xfade=transition=fade:duration={XF}:offset={off:.2f}[x{k}]");prev=f'x{k}'
a=2*len(S)
fc.append(f"[{a}:a]lowpass=f=700,highpass=f=80,volume=0.9,tremolo=f=0.35:d=0.5,afade=t=in:d=0.6,afade=t=out:st={T-0.8:.2f}:d=0.8[au]")
args+=['-filter_complex',';'.join(fc),'-map',f'[{prev}]','-map','[au]','-c:v','libx264','-preset','medium','-crf','20','-pix_fmt','yuv420p','-r',str(FPS),'-c:a','aac','-b:a','128k','-movflags','+faststart','-t',f'{T:.2f}',OUT]
subprocess.run(args,check=True);print('ok',round(T,2),'s')
