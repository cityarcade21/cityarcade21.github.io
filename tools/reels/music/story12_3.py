# 시나리오 1+2 30초 릴스 배경 음악 후보 3개(직접 합성, 저작권 걱정 없음). 구간: 0~12 대화, 12~22.5 기다림, 22.5~24 부풀기, 24~ 오로라, 28.2~ 사라짐
# 실행(저장소 맨 위): python3 tools/reels/music/story12_3.py → tools/reels/music/m1_lofi.mp3, m2_synth.mp3, m3_cine.mp3
import numpy as np,subprocess,wave,os
SR=44100;T=30.2;N=int(SR*T);rng=np.random.default_rng(3)
def hz(m):return 440*2**((m-69)/12)
def tt(d):return np.arange(int(SR*d))/SR
def lp(x,fc):   # 한 극 저역 통과
  a=np.exp(-2*np.pi*fc/SR);y=np.empty_like(x);v=0.0
  for i in range(len(x)):v=(1-a)*x[i]+a*v;y[i]=v
  return y
def hp(x,fc):return x-lp(x,fc)
NZ=rng.standard_normal(SR);NZ_HP=hp(NZ,6000);NZ_SN=lp(hp(NZ,900),5000)
def kick(a=0.5):t=tt(0.35);f=45+80*np.exp(-t*25);return a*np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*9)
def snare(a=0.18):t=tt(0.25);return a*(NZ_SN[:len(t)]*np.exp(-t*18)+0.4*np.sin(2*np.pi*190*t)*np.exp(-t*25))
def hat(a=0.05):t=tt(0.06);return a*NZ_HP[:len(t)]*np.exp(-t*70)
def keys(ms,d,a=0.06,trem=0):   # 전자 피아노 비슷하게(사인 + 약한 배음, 빠르게 줄어듦)
  t=tt(d);s=0
  for m in ms:f=hz(m);s=s+np.sin(2*np.pi*f*t+0.6*np.sin(2*np.pi*f*t)*np.exp(-t*3))
  e=np.exp(-t*1.2)*np.minimum(1,t*300)*np.minimum(1,(d-t)/0.05)
  if trem:e=e*(1+0.25*np.sin(2*np.pi*trem*t))
  return a*s*e/len(ms)
def saw(f,t,n=10):return sum(np.sin(2*np.pi*f*k*t)/k for k in range(1,n+1))
def pad(ms,d,a=0.05,att=0.5,rel=0.8,n=6):
  t=tt(d);s=0
  for m in ms:
    for dt in (-0.15,0.15):s=s+saw(hz(m)*(1+dt/100),t,n)
  return a*s*np.minimum(1,t/att)*np.minimum(1,np.maximum(0,(d-t))/rel)/len(ms)
def bell(m,d=1.4,a=0.05):t=tt(d);f=hz(m);return a*np.exp(-t*3.5)*np.minimum(1,t*200)*(np.sin(2*np.pi*f*t)+0.3*np.sin(2*np.pi*2.01*f*t)*np.exp(-t*5))
def bass(m,d,a=0.12):t=tt(d);return a*np.tanh(2*np.sin(2*np.pi*hz(m)*t))*np.minimum(1,t*200)*np.minimum(1,np.maximum(0,d-t)/0.03)
def save(out,name):
  fade=np.ones(N);fs=int(SR*28.2);fade[fs:]=np.linspace(1,0,N-fs);out=np.tanh(out*fade*1.3);out*=0.3/abs(out).max()
  st=np.stack([out,np.roll(out,int(SR*0.011))*0.96],1);w_='tools/reels/music/_t.wav'
  with wave.open(w_,'wb') as w:w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((st*32767).astype('<i2').tobytes())
  subprocess.run(['ffmpeg','-loglevel','error','-y','-i',w_,'-b:a','160k',f'tools/reels/music/{name}.mp3'],check=True);os.remove(w_);print('ok',name)
def mk():
  o=np.zeros(N)
  def add(t0,s):i=int(t0*SR);j=min(N,i+len(s));o[i:j]+=s[:j-i]
  return o,add
# 1) 로파이: 80 BPM(1박 0.75초), 느긋한 북 + 전자 피아노. 기다림에서는 북이 빠지고 오로라에서 돌아옴
o,add=mk();B=0.75
P=[[57,60,64,67],[50,57,60,65],[55,59,62,65],[48,55,59,64]]   # Am7 Dm7 G7 Cmaj7
for bar in range(10):
  t0=bar*4*B;ch=P[bar%4];big=bar>=8
  if bar<4 or big:
    for b in range(4):
      add(t0+b*B,kick(0.45) if b in (0,2) else snare(0.16))
      for h in range(2):add(t0+b*B+h*B/2+(0.04 if h else 0),hat(0.04))
  add(t0,keys(ch,4*B,0.08 if big else 0.07,trem=4));add(t0,bass(ch[0]-12,3*B,0.09))
  if bar>=4 and not big:
    for k,m in enumerate([ch[3]+12,ch[2]+12]):add(t0+1.5+k*1.2,bell(m,1.6,0.035))
  if big:
    for k in range(6):add(t0+k*0.5,bell(ch[k%4]+12,1.0,0.035))
for t0 in (8.6,10.6):add(t0,kick(0.6))
add(22.5,pad([69,72,76],1.6,0.02,1.5,0.1))
save(o,'m1_lofi')
# 2) 신스 팝: 120 BPM(1박 0.5초), 8분음 베이스 + 손뼉 + 아르페지오. 기다림은 걸러진 패드, 오로라에서 다 같이
o,add=mk();B=0.5
P=[(45,[57,60,64,69]),(41,[57,60,65,69]),(48,[55,60,64,67]),(43,[55,59,62,67])]
for bar in range(15):
  t0=bar*4*B;root,ch=P[bar%4];wait=12.0<=t0<24.0;big=t0>=24.0
  if not wait:
    for b in range(4):
      add(t0+b*B,kick(0.5));add(t0+b*B+B/2,hat(0.06))
      if b in (1,3):add(t0+b*B,snare(0.2))
    for e in range(8):add(t0+e*B/2,bass(root-12+(12 if e%2 else 0),0.22,0.08))
    for e in range(16):add(t0+e*B/4,bell(ch[[0,1,2,3,2,1,2,3][e%8]]+12,0.35,0.03 if not big else 0.04))
  add(t0,pad(ch,4*B+0.3,0.05 if not wait else 0.035,0.05 if not wait else 0.8,0.3,n=8 if not wait else 3))
t=tt(1.5);add(22.5,0.06*hp(rng.standard_normal(len(t)),2000)*(t/1.5)**2)   # 쓸어 올리는 소리
for t0 in (8.6,10.6):add(t0,kick(0.7))
save(o,'m2_synth')
# 3) 시네마틱: 느린 현악 패드 + 피아노 한 음씩, 오로라에서 큰북과 넓은 화음
o,add=mk()
S=[(0,[48,55,64,67],4),(4,[45,52,60,64],4),(8,[41,53,57,60],4),(12,[45,52,57,60],5),(17,[41,48,57,64],5.5),(22.5,[43,50,59,62],1.6),(24,[41,53,60,65,69],6.2)]
for t0,ch,d in S:add(t0,pad(ch,d+0.4,0.07 if t0>=24 else 0.05,1.2 if t0<24 else 0.1,1.2,n=7))
for t0,m in [(0.5,72),(1.5,76),(2.5,79),(4.5,72),(5.5,76),(6.5,81),(8.6,77),(10.6,79),(12.8,76),(14.8,72),(16.8,74),(18.8,72),(20.8,71)]:add(t0,keys([m],2.5,0.07))
t=tt(1.5);sw=sum(np.sin(2*np.pi*hz(m)*t) for m in (67,71,74,79));add(22.5,0.03*sw*(t/1.5)**2)
def timp(a=0.6):t=tt(1.5);return a*np.sin(2*np.pi*(55+15*np.exp(-t*8))*t)*np.exp(-t*2.2)+0.1*a*lp(rng.standard_normal(len(t)),300)*np.exp(-t*6)
for t0 in (8.6,24.0):add(t0,timp(0.55 if t0<24 else 0.8))
for k in range(10):add(24.0+k*0.4,bell([77,81,84,79,77,72,76,79,81,84][k],1.8,0.035))
save(o,'m3_cine')
