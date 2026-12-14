# 잭 쉐도우 복싱 릴스 소리·합치기(2026-12-14 잭복싱2): python3 tools/tests/jack_shadow_reel_mix.py <프레임 폴더> <저장.mp4>
# 2026-12-15 사용자: 쉭(바람) 소리 10%로. 소리는 모두 직접 합성(기존 곡·효과음 안 씀): 주먹 바람 소리+짧은 숨, 피하기 바람 소리, 스텝 발소리, 거리 소음, 가벼운 박자(100bpm)
import sys,json,subprocess,numpy as np,wave,os
D,OUT=sys.argv[1],sys.argv[2];J=json.load(open(f'{D}/times.json'));SR=44100;T=J['frames']/J['fps'];n=int(T*SR);rng=np.random.default_rng(7)
L=np.zeros(n);R=np.zeros(n)
def bp(x,lo,hi):
  F=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/SR);F[(f<lo)|(f>hi)]=0;return np.fft.irfft(F,len(x))
def add(sig,t,pan=0.,g=1.):
  i=int(t*SR);j=min(n,i+len(sig));s=sig[:j-i]*g;L[i:j]+=s*(1-pan)/1;R[i:j]+=s*(1+pan)/1
def whoosh(d=.16,lo=700,hi=3500):
  m=int(d*SR);x=bp(rng.standard_normal(m),lo,hi);e=np.sin(np.pi*np.linspace(0,1,m))**2;return x*e/np.abs(x).max()
def huff(d=.12):
  m=int(d*SR);x=bp(rng.standard_normal(m),250,1400);e=np.exp(-np.linspace(0,6,m))*np.minimum(1,np.linspace(0,8,m));return x*e/np.abs(x).max()
def step():
  m=int(.09*SR);t=np.arange(m)/SR;x=np.sin(2*np.pi*90*t)*np.exp(-t*45)+.4*bp(rng.standard_normal(m),1500,5000)*np.exp(-t*60);return x/np.abs(x).max()
for k,e in enumerate(J['times']):
  pan=(-.25 if 'l' in e['n'][:2] or e['n'].startswith(('jab','bjab','lhook','lupper')) else .25)
  if e['strike'] is not None:
    add(whoosh(.15 if 'jab' in e['n'] else .2,600+60*(k%5),3800),e['strike']-.05,pan,.01375);add(huff(),e['strike']-.02,0,.055)   # 2026-12-15 사용자: 펀치 소리 50% → 다시 그 절반
  if e['weave']:add(whoosh(.35,300,1500),e['t']+e['d']*.2,0,.03)
# 발 디딤 소리는 뺌(2026-12-15 사용자 '걸을 때 나는 소리 삭제')
amb=bp(rng.standard_normal(n),60,900);amb=amb/np.abs(amb).max()*.06*(1+.3*np.sin(np.linspace(0,9,n)));L+=amb;R+=np.roll(amb,900)
bt=60/100;t=np.arange(int(.18*SR))/SR;kick=np.sin(2*np.pi*(55+90*np.exp(-t*30))*t)*np.exp(-t*18);hat=bp(rng.standard_normal(int(.05*SR)),6000,12000)*np.exp(-np.arange(int(.05*SR))/SR*80)
b=0.0
while b<T-.2:
  add(kick,b,0,.28);add(hat/np.abs(hat).max(),b+bt/2,.2,.07);b+=bt
fi=int(.3*SR);env=np.ones(n);env[:fi]=np.linspace(0,1,fi);env[-fi:]=np.linspace(1,0,fi);L*=env;R*=env
m=max(np.abs(L).max(),np.abs(R).max());st=(np.stack([L,R],1)/m*.85*32767).astype(np.int16)
w=wave.open(f'{D}/a.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes(st.tobytes());w.close()
tmp=OUT+'.tmp.mp4';subprocess.run(['ffmpeg','-loglevel','error','-y','-framerate',str(J['fps']),'-i',f'{D}/%04d.png','-i',f'{D}/a.wav','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-shortest','-movflags','+faststart',tmp],check=True);os.replace(tmp,OUT);print('saved',OUT,round(T,2),'s')
