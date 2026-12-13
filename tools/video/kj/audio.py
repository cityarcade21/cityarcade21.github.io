import numpy as np,soundfile as sf,json,subprocess
SR=44100;D=54.4;N=int(SR*D);rng=np.random.default_rng(3)
out=np.zeros((N,2))
def lp(x,a):
  y=np.empty_like(x);s=0.
  for i in range(len(x)):s+=a*(x[i]-s);y[i]=s
  return y
# 거리 소리: 낮은 웅성임 + 가끔 차 지나감
from scipy.signal import lfilter
def lpf(x,a):return lfilter([a],[1,-(1-a)],x)
amb=lpf(rng.standard_normal(N),.02)*0.9+lpf(rng.standard_normal(N),.15)*.08
for tc in [3,11,17.5,24,31,39.5,45]:
  t=np.arange(N)/SR;g=np.exp(-((t-tc)/1.4)**2);amb+=lpf(rng.standard_normal(N),.05)*g*1.6
amb*=0.10/np.abs(amb).max()*3
env=np.ones(N);t=np.arange(N)/SR;env*=np.clip(1-(t-48.9)/3,0,1)*.6+.4*(t<48.9)
out+=np.stack([amb*env,np.roll(amb,300)*env],1)
def note(f,dur,amp,kind='pluck'):
  n=int(SR*dur);tt=np.arange(n)/SR
  if kind=='pluck':
    w=sum(np.sin(2*np.pi*f*k*tt)/k**1.6 for k in range(1,6))*np.exp(-tt*3.2)
  elif kind=='piano':
    w=sum(np.sin(2*np.pi*f*k*tt*(1+0.0004*k))/k**1.3*np.exp(-tt*(1.2+k*.5)) for k in range(1,7))
  else:
    a=np.minimum(1,tt/1.2)*np.minimum(1,(dur-tt)/1.5);w=(np.sin(2*np.pi*f*tt)+.5*np.sin(2*np.pi*f*1.003*tt)+.3*np.sin(2*np.pi*2*f*tt))*a
  att=np.minimum(1,tt/.005);return w*att*amp
def put(t0,w,pan=0):
  i=int(t0*SR);j=min(N,i+len(w));w=w[:j-i];out[i:j,0]+=w*(1-pan)*.5*2**.5;out[i:j,1]+=w*(1+pan)*.5*2**.5
M=lambda m:440*2**((m-69)/12)
# 1) 장난스러운 뜯는 소리(0~25초): C Am F G, 박자 0.65초
prog=[[60,64,67],[57,60,64],[53,57,60],[55,59,62]];bt=.65;tt0=.3;k=0
while tt0<24.6:
  ch=prog[(k//4)%4];
  put(tt0,note(M(ch[k%3]+12),1.0,.05),(-.3 if k%2 else .3))
  if k%4==0:put(tt0,note(M(ch[0]-12),1.6,.06))
  tt0+=bt;k+=1
# 2) 애틋한 부분(25.5~49): Am F C G 패드 + 피아노 한 음씩
pads=[(25.0,[57,60,64]),(29.0,[53,57,60]),(33.0,[48,55,64]),(37.0,[55,59,62]),(41.0,[57,60,64]),(45.0,[53,57,60]),(49.0,[57,60,64])]
for t1,ch in pads:
  for m in ch:put(t1,note(M(m),4.6,.035,'pad'))
mel=[(29.4,76),(30.6,74),(31.8,72),(33.3,72),(34.2,71),(35.0,69),(36.6,67),(37.8,64),(39.4,67),(41.3,69),(42.3,72),(43.4,71),(45.2,76),(46.8,74),(48.4,72),(50.0,69)]
for t1,m in mel:put(t1,note(M(m),3.5,.11,'piano'),.15)
# 끝으로 갈수록 음악 줄이기
fade=np.clip((D-t)/2.5,0,1)[:,None];out*=fade
# 목소리(대사 동안 배경 낮춤)
P=json.load(open(__import__("sys").argv[1] if len(__import__("sys").argv)>1 else "vo.json"))
duck=np.ones(N)
for v in P:
  i=int(v['t']*SR);duck[max(0,i-6000):i+int(v['d']*SR)+6000]=.55
duck=lpf(duck,.0005);out*=duck[:,None]
for v in P:
  a,sr=sf.read('vo/%d_%s.wav'%(v['i'],v['who']));
  if sr!=SR:
    a=np.interp(np.arange(int(len(a)*SR/sr))*sr/SR,np.arange(len(a)),a)
  i=int(v['t']*SR);j=min(N,i+len(a));out[i:j]+=a[:j-i,None]*.9
out[:,0]*=1;
sf.write('mix.wav',np.clip(out/ max(1,np.abs(out).max()/.95),-1,1),SR)
print('ok',np.abs(out).max())
