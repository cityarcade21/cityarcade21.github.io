# 장면 넘김 효과음 후보(쉭 대신, 2026-12-08 사용자 요청). 직접 합성. 실행(저장소 맨 위): python3 tools/reels/music/sfx_trans.py
# → tools/reels/vox/tr_1~6.mp3 + 모아 듣기 tools/reels/vox/tr_all.mp3(1초 간격)
import numpy as np,subprocess,wave,os
SR=44100;rng=np.random.default_rng(5)
def tt(d):return np.arange(int(SR*d))/SR
def hz(m):return 440*2**((m-69)/12)
def lp(x,fc):
  a=np.exp(-2*np.pi*fc/SR);y=np.empty_like(x);v=0.0
  for i in range(len(x)):v=(1-a)*x[i]+a*v;y[i]=v
  return y
def hp(x,fc):return x-lp(x,fc)
def bell(m,d,a=1):t=tt(d);f=hz(m);return a*np.exp(-t*4)*np.minimum(1,t*300)*(np.sin(2*np.pi*f*t)+0.3*np.sin(2*np.pi*2.01*f*t)*np.exp(-t*6))
def place(L,parts):
  o=np.zeros(int(SR*L))
  for t0,s in parts:i=int(t0*SR);j=min(len(o),i+len(s));o[i:j]+=s[:j-i]
  return o
S={}
# 1 띵동 종소리: 두 음이 올라감(맑고 가벼움)
S[1]=place(1.2,[(0,bell(79,1.1)),(0.11,bell(86,1.1,0.8))])
# 2 카메라 찰칵: 짧은 딸깍 두 번 + 셔터 바람
t=tt(0.05);clk=hp(rng.standard_normal(len(t)),2500)*np.exp(-t*160)
t2=tt(0.12);air=lp(hp(rng.standard_normal(len(t2)),1500),6000)*np.exp(-t2*35)*0.4
S[2]=place(0.4,[(0,clk),(0.0,air),(0.075,clk*0.8)])
# 3 엽서·종이 넘기기: 종이 스치는 잡음 세 번
t=tt(0.09);fl=lambda a:a*lp(hp(rng.standard_normal(len(t)),1200),4500)*np.sin(np.pi*t/0.09)**2
S[3]=place(0.4,[(0,fl(0.6)),(0.06,fl(1)),(0.14,fl(0.5))])
# 4 낮은 붐: 무겁게 떨어지는 저음(영화 예고편 느낌)
t=tt(1.1);f=38+70*np.exp(-t*6);S[4]=np.tanh(1.5*np.sin(2*np.pi*np.cumsum(f)/SR))*np.exp(-t*3)*np.minimum(1,t*200)
# 5 반짝: 높은 음이 빠르게 올라가는 반짝임
S[5]=place(1.0,[(k*0.045,bell(m,0.6,0.5)) for k,m in enumerate([84,88,91,96,100])])
# 6 거꾸로 심벌: 점점 커지다 뚝 끊김(다음 장면에서 터짐)
t=tt(0.7);S[6]=hp(rng.standard_normal(len(t)),3000)*(t/0.7)**3*np.minimum(1,(0.7-t)/0.01)
def save(x,path):
  x=x/abs(x).max()*0.8;st=np.stack([x,x],1);w_=path+'.wav'
  with wave.open(w_,'wb') as w:w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((st*32767).astype('<i2').tobytes())
  subprocess.run(['ffmpeg','-loglevel','error','-y','-i',w_,'-b:a','160k',path+'.mp3'],check=True);os.remove(w_)
allp=[]
for k,x in S.items():save(x,f'tools/reels/vox/tr_{k}');allp+=[x/abs(x).max()*0.8,np.zeros(SR)]
save(np.concatenate(allp),'tools/reels/vox/tr_all');print('ok')
