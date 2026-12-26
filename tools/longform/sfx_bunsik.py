# 분식집 34초 릴스 소리(2026-12-27 사용자 "문소리 발소리", "배경음향도 조금"): python sfx_bunsik.py <timeline.json> <voice.wav> <저장.wav>
# 모두 numpy로 직접 만든 소리. 발소리는 render5b34.js의 WALK 길과 같은 식으로 발이 닿는 순간을 계산한다(값을 바꾸면 여기도 맞춘다)
import sys,json,numpy as np,soundfile as sf
TL,VO,OUT=sys.argv[1:4];SR=48000;rng=np.random.default_rng(7)
tl=json.load(open(TL));END=tl['end'];N=int(END*SR);L=np.zeros(N);R=np.zeros(N)
FX=2.0   # 문·발소리 크기 배수
def put(x,t,g,pan=0.):g*=FX;_put(x,t,g,pan)
def _put(x,t,g,pan):   # pan -1(왼쪽)~1(오른쪽)
  i=int(t*SR);x=x[:max(0,N-i)];L[i:i+len(x)]+=x*g*np.sqrt((1-pan)/2);R[i:i+len(x)]+=x*g*np.sqrt((1+pan)/2)
def band(x,lo,hi):
  F=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/SR);F*=(1/(1+(lo/np.maximum(f,1))**4))*(1/(1+(f/hi)**4));return np.fft.irfft(F,len(x))
tt=lambda d:np.arange(int(d*SR))/SR
T=next(e for e in tl['L'] if e.get('act') and not e.get('who'))['t']
# 문: 손잡이 딸깍 → 살짝 삐걱 → 딸랑 종
def click():t=tt(.09);return band(rng.standard_normal(len(t)),700,5000)*np.exp(-t*70)
def creak():
  t=tt(.75);f=210+70*np.sin(2*np.pi*.9*t)+25*np.sin(2*np.pi*7*t);ph=2*np.pi*np.cumsum(f)/SR
  return band(sum(np.sin(k*ph)/k for k in range(1,9))*(.6+.4*np.sin(2*np.pi*23*t)),300,2600)*np.sin(np.pi*t/.75)**1.5
def bell(f0):t=tt(1.3);return sum(a*np.sin(2*np.pi*f0*m*t)*np.exp(-t*d) for m,a,d in [(1,1,3.2),(2.76,.5,5),(5.4,.22,9)])
put(click(),T-.42,.30,.6);put(creak(),T-.36,.05,.6)
for dt,f,g in [(-.10,2093,.055),(.06,2637,.045),(.25,2093,.03),(.42,2637,.02)]:put(bell(f),T+dt,g,.55)
# 발소리
POS={'k':(-.5,1.8),'r':(.62,1.85)};W={'k':(T-.2,T+4.75,4.75,1.9),'r':(T-.2,T+4.9,5.7,1.95)}
def step(soft):
  t=tt(.16);th=np.sin(2*np.pi*(95 if soft else 72)*t*(1-.8*t))*np.exp(-t*42);tk=band(rng.standard_normal(len(t)),500 if soft else 300,3600 if soft else 2200)*np.exp(-t*85)
  return th*.8+tk*.75
hits=[]
for w,(t0,t1,x0,z0) in W.items():
  px,pz=POS[w];D=np.hypot(px-x0,pz-z0);T1=t1-t0;a=.5;v=D/(T1-a/2);u=np.arange(0,T1,1/400)
  d=np.where(u<T1-a,v*u,v*(T1-a)+v*(u-T1+a)-v*(u-T1+a)**2/(2*a));ph=d/1.5*2*np.pi;n=np.floor((ph-np.pi/2)/np.pi)
  for i in np.nonzero(np.diff(n)>0)[0]:
    x=x0+(px-x0)*d[i]/D;t=t0+u[i];near=1-.55*np.clip((x+.5)/5.2,0,1);hits.append((round(t,2),w));put(step(w=='k'),t,(.17 if w=='k' else .20)*near*rng.uniform(.85,1.1),np.clip(x/5,-.2,.8))
  put(step(w=='k'),t1+.02,.09,.1)   # 멈춰 서는 발
print('발소리',len(hits),sorted(hits)[:6],'...')
# 배경: 가게 안 공기 소리 + 떡볶이 보글보글 + 라디오처럼 작은 음악
air=band(rng.standard_normal(N),90,700);air/=np.abs(air).max()
bub=np.zeros(N)
for t in np.cumsum(rng.exponential(.085,int(END/.085*1.2))):
  if t>END-.2:break
  q=tt(rng.uniform(.03,.07));f=rng.uniform(260,620);x=np.sin(2*np.pi*(f*q+f*4*q*q))*np.sin(np.pi*q/q[-1])**2;i=int(t*SR);bub[i:i+len(x)]+=x*rng.uniform(.2,1)
mus=np.zeros(N);BPM=104;b=60/BPM
def pluck(f,d=.9):t=tt(d);return sum(np.sin(2*np.pi*f*k*t)*np.exp(-t*(4.5+2.2*k))/k**1.5 for k in range(1,6))*np.minimum(1,t/.004)
C=[(261.6,329.6,392.0),(220.0,261.6,329.6),(174.6,220.0,261.6),(196.0,246.9,293.7)];MEL=[659.3,0,784,0,659.3,587.3,523.3,0, 523.3,0,659.3,0,587.3,523.3,440,0, 440,0,523.3,0,587.3,523.3,440,0, 493.9,0,587.3,0,493.9,440,392,0]
k=0
while k*b/2<END-1.2:
  t=k*b/2;c=C[(k//8)%4]
  def m(x,g,t=t):
    i=int(t*SR);x=x[:N-i];mus[i:i+len(x)]+=x*g
  if k%8==0:m(pluck(c[0]/2,1.4),.9)
  if k%8==4:m(pluck(c[2]/2,1.2),.7)
  if k%2==1:
    for f in c[1:]:m(pluck(f,.5),.28)
  if MEL[k%32]:m(pluck(MEL[k%32]),.55)
  k+=1
mus=band(mus,180,3800);mus/=np.abs(mus).max();bub/=np.abs(bub).max()
tm=np.arange(N)/SR;fade=np.minimum(1,tm/.6)*np.clip((END-tm)/1.3,0,1)
vo,sr=sf.read(VO,dtype='float64');vo=np.interp(np.arange(N)/SR,np.arange(len(vo))/sr,vo,right=0)
env=np.abs(vo);w=int(.12*SR);env=np.convolve(env,np.ones(w)/w,'same');duck=1-.45*np.clip(env/.05,0,1);w=int(.25*SR);duck=np.convolve(duck,np.ones(w)/w,'same')   # 말할 때는 배경을 낮춤
bg=(air*.020+bub*.028)*fade;mu=mus*.075*fade*duck
o=np.stack([L+vo+bg+mu,R+vo+np.roll(bg,700)+mu],1);print('목소리 rms %.4f 배경 rms %.4f 최고 %.2f'%(np.sqrt((vo[vo!=0]**2).mean()),np.sqrt(((bg+mu)**2).mean()),np.abs(o).max()))
sf.write(OUT,np.clip(o,-1,1),SR)
