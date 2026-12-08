# 시나리오 1+2 이어 붙인 30초 릴스 배경 음악(직접 합성, 저작권 걱정 없음)
# 0~12초 밝은 아르페지오(C장조, 파리 아침·서울 노을), 12~22.5초 조용한 기다림(A단조, 종소리 드문드문), 22.5~24초 부풀다가 오로라에서 크게 펼침
# 실행(저장소 맨 위): python3 tools/reels/music/story12.py → tools/reels/music/story12.mp3
import numpy as np,subprocess,wave
SR=44100;T=30.2;N=int(SR*T);out=np.zeros(N)
def hz(m):return 440*2**((m-69)/12)
def add(t0,sig):
  i=int(t0*SR);j=min(N,i+len(sig));out[i:j]+=sig[:j-i]
def bell(m,d=1.6,a=0.12):
  t=np.arange(int(SR*d))/SR;f=hz(m);e=np.exp(-t*3.2)*np.minimum(1,t*200)
  return a*e*(np.sin(2*np.pi*f*t)+0.35*np.sin(2*np.pi*2*f*t)*np.exp(-t*4)+0.12*np.sin(2*np.pi*3.01*f*t)*np.exp(-t*6))
def pad(ms,d,a=0.05,att=0.6,rel=0.8):
  t=np.arange(int(SR*d))/SR;s=np.zeros_like(t)
  for m in ms:
    f=hz(m)
    for dt in (-0.12,0.12):s+=np.sin(2*np.pi*f*(1+dt/100)*t)+0.25*np.sin(2*np.pi*2*f*(1+dt/100)*t)
  env=np.minimum(1,t/att)*np.minimum(1,(d-t)/rel);return a*s*env/len(ms)
def sub(m,d,a=0.14):
  t=np.arange(int(SR*d))/SR;return a*np.sin(2*np.pi*hz(m)*t)*np.exp(-t*2.5)*np.minimum(1,t*80)
# 1부: C Am F G 를 2초씩(8분음 아르페지오)
CH=[(48,[60,64,67,72]),(45,[57,60,64,69]),(41,[57,60,65,69]),(43,[59,62,67,71])]
for k in range(6):
  t0=k*2.0;root,ns=CH[k%4];add(t0,pad([n-12 for n in ns[:3]],2.3,0.045));add(t0,sub(root,1.8,0.10))
  for j in range(8):add(t0+j*0.25,bell(ns[[0,1,2,3,2,1,2,3][j]]+12,0.9,0.05))
for t0 in (8.6,10.6):add(t0,sub(36,1.2,0.22))   # 'SAME MOMENT' 쾅
# 2부: 기다림 Am Fmaj7 Am Em (2.6초씩), 종소리 드문드문
CH2=[[57,60,64],[53,57,60,64],[57,60,64],[52,55,59]]
for k in range(4):
  t0=12.0+k*2.63;add(t0,pad(CH2[k],3.2,0.05,1.0,1.2))
for t0,m in [(12.4,76),(13.7,72),(15.2,74),(16.9,71),(18.3,76),(20.1,69),(21.5,72)]:add(t0,bell(m,2.2,0.045))
# 부풀기(22.5~24): 높은 음들이 점점 커짐
t=np.arange(int(SR*1.6))/SR;sw=np.zeros_like(t)
for m in (69,72,76,81):sw+=np.sin(2*np.pi*hz(m)*t)
add(22.45,0.03*sw*(t/1.6)**2)
# 3부: 오로라(24~) F C Am G 넓은 화음 + 반짝이는 종소리, 끝 화면에서 사라짐
CH3=[(41,[53,57,60,65,69]),(36,[52,55,60,64,67]),(45,[52,57,60,64,69]),(43,[50,55,59,62,67])]
for k in range(3):
  t0=24.0+k*2.1;root,ns=CH3[k];add(t0,pad(ns,2.6 if k<2 else 6.2,0.075,0.15,2.0));add(t0,sub(root,2.0,0.16))
  for j in range(6):add(t0+j*0.35,bell(ns[(j*2)%5]+12,1.4,0.04))
add(24.0,sub(29,2.5,0.25))
fade=np.ones(N);fs=int(SR*28.2);fade[fs:]=np.linspace(1,0,N-fs);out*=fade
out=np.tanh(out*1.4);out*=0.3/abs(out).max();st=np.stack([out,np.roll(out,int(SR*0.012))*0.97],1)   # 살짝 넓게
with wave.open('tools/reels/music/_tmp.wav','wb') as w:w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((st*32767).astype('<i2').tobytes())
subprocess.run(['ffmpeg','-loglevel','error','-y','-i','tools/reels/music/_tmp.wav','-b:a','160k','tools/reels/music/story12.mp3'],check=True);import os;os.remove('tools/reels/music/_tmp.wav');print('ok',abs(out).max())
