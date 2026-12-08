# 장면 넘김 효과음 후보 10개(2차, 2026-12-08). 잔향을 넣고 끝을 부드럽게. 직접 합성
# 실행(저장소 맨 위): python3 tools/reels/music/sfx_trans2.py → tools/reels/vox/tr2_1~10.mp3, 모아 듣기 docs/reels/story3/sfx_trans10.mp4(화면에 번호)
import numpy as np,subprocess,wave,os
from PIL import Image,ImageDraw,ImageFont
SR=44100;rng=np.random.default_rng(9)
def tt(d):return np.arange(int(SR*d))/SR
def hz(m):return 440*2**((m-69)/12)
def lp(x,fc):
  a=np.exp(-2*np.pi*fc/SR);y=np.empty_like(x);v=0.0
  for i in range(len(x)):v=(1-a)*x[i]+a*v;y[i]=v
  return y
def hp(x,fc):return x-lp(x,fc)
def place(L,parts):
  o=np.zeros(int(SR*L))
  for t0,s in parts:i=int(t0*SR);j=min(len(o),i+len(s));o[i:j]+=s[:j-i]
  return o
IR=lp(rng.standard_normal(int(SR*0.9)),5000)*np.exp(-tt(0.9)*6);IR/=np.sqrt((IR**2).sum())
def verb(x,mix=0.25):
  y=np.convolve(x,IR);x=np.concatenate([x,np.zeros(len(y)-len(x))]);return x+mix*y*0.5
def bell(m,d,a=1,dec=4):t=tt(d);f=hz(m);return a*np.exp(-t*dec)*np.minimum(1,t*300)*(np.sin(2*np.pi*f*t)+0.3*np.sin(2*np.pi*2.01*f*t)*np.exp(-t*6))
def pluck(m,d=0.8,a=1):   # 줄 튕기기(카플러스-스트롱)
  f=hz(m);n=int(SR/f);buf=rng.uniform(-1,1,n);o=np.zeros(int(SR*d))
  for i in range(len(o)):o[i]=buf[i%n];buf[i%n]=0.497*(buf[i%n]+buf[(i+1)%n])
  return a*o
S={};NAME={}
# 1 부드러운 바람: 낮게 걸러진 숨소리가 지나감(예전 쉭보다 훨씬 부드럽게)
t=tt(0.7);n=rng.standard_normal(len(t));env=np.sin(np.pi*t/0.7)**2
S[1]=lp(hp(n,300),1800)*env;NAME[1]='soft air'
# 2 종소리 두 음
S[2]=place(1.0,[(0,bell(79,1.0)),(0.12,bell(86,1.0,0.8))]);NAME[2]='chime'
# 3 카메라 셔터
t=tt(0.04);clk=lp(hp(rng.standard_normal(len(t)),1500),7000)*np.exp(-t*140)
t2=tt(0.1);mech=np.sin(2*np.pi*900*t2)*np.exp(-t2*60)*0.3
S[3]=place(0.35,[(0,clk),(0,mech),(0.08,clk*0.7)]);NAME[3]='shutter'
# 4 종이 넘김
t=tt(0.12);fl=lambda a:a*lp(hp(rng.standard_normal(len(t)),800),3500)*np.sin(np.pi*t/0.12)**2
S[4]=place(0.45,[(0,fl(0.5)),(0.07,fl(1)),(0.17,fl(0.4))]);NAME[4]='paper'
# 5 낮은 붐
t=tt(1.2);f=40+60*np.exp(-t*5);S[5]=np.tanh(1.3*np.sin(2*np.pi*np.cumsum(f)/SR))*np.exp(-t*2.5)*np.minimum(1,t*150);NAME[5]='boom'
# 6 반짝
S[6]=place(1.0,[(k*0.05,bell(m,0.7,0.6)) for k,m in enumerate([84,88,91,96])]);NAME[6]='sparkle'
# 7 거꾸로 심벌 → 작은 종으로 이어짐(뚝 끊기지 않게)
t=tt(0.6);sw=lp(hp(rng.standard_normal(len(t)),2500),9000)*(t/0.6)**3*np.minimum(1,(0.6-t)/0.03)
S[7]=place(1.4,[(0,sw*0.7),(0.6,bell(84,0.8,0.5))]);NAME[7]='rise'
# 8 물방울 뽁
t=tt(0.15);f=500+900*(t/0.15);S[8]=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*25)*np.minimum(1,t*500);NAME[8]='pop'
# 9 하프 올리기
S[9]=place(1.2,[(k*0.04,pluck(m,0.9,0.6)) for k,m in enumerate([60,64,67,72,76,79,84])]);NAME[9]='harp'
# 10 나무 톡 두 번(우드블록)
t=tt(0.12);wb=lambda f:np.sin(2*np.pi*f*t)*np.exp(-t*45)+0.3*np.sin(2*np.pi*f*2.7*t)*np.exp(-t*70)
S[10]=place(0.4,[(0,wb(900)),(0.11,wb(1200)*0.8)]);NAME[10]='wood tap'
def wav(x,path):
  st=np.stack([x,x],1)
  with wave.open(path,'wb') as w:w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((st*32767).astype('<i2').tobytes())
SEG=2.0;allx=[];tmp='tools/reels/music/_t'
os.makedirs(tmp,exist_ok=True)
fnt=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',260);fs=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',70)
lst=open(f'{tmp}/list.txt','w')
for k,x in S.items():
  x=verb(x*np.minimum(1,np.arange(len(x))/(SR*0.003)));fo=int(SR*0.02);x[-fo:]*=np.linspace(1,0,fo);x=x/abs(x).max()*0.8   # 앞뒤 잘림 소리 없게
  wav(x,f'{tmp}/{k}.wav');subprocess.run(['ffmpeg','-loglevel','error','-y','-i',f'{tmp}/{k}.wav','-b:a','160k',f'tools/reels/vox/tr2_{k}.mp3'],check=True)
  seg=np.zeros(int(SR*SEG));i=int(SR*0.4);seg[i:i+len(x)]+=x[:len(seg)-i];allx.append(seg)
  im=Image.new('RGB',(720,1280),(20,22,40));d=ImageDraw.Draw(im);d.text((360,560),str(k),font=fnt,fill=(255,204,0),anchor='mm');d.text((360,780),NAME[k],font=fs,fill=(220,220,235),anchor='mm')
  im.save(f'{tmp}/{k}.png');lst.write(f"file '{k}.png'\nduration {SEG}\n")
lst.write(f"file '10.png'\n");lst.close()
wav(np.concatenate(allx),f'{tmp}/all.wav')
subprocess.run(['ffmpeg','-loglevel','error','-y','-f','concat','-i',f'{tmp}/list.txt','-i',f'{tmp}/all.wav','-vf','fps=30,format=yuv420p','-c:v','libx264','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart','docs/reels/story3/sfx_trans10.mp4'],check=True)
import shutil;shutil.rmtree(tmp);print('ok')
