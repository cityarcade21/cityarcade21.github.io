# 세리나 EP.1 소리: 목소리 4줄 + 휙·불타는 소리·유성 소리를 만들어 audio.wav로 합친다. 실행: WORK=<작업폴더> python3 audio.py  (작업폴더에 timeline.json, voice/v1~4.wav)
import os,json,numpy as np,soundfile as sf
S=os.environ['WORK'];V=S+'/voice'
TL=json.load(open(S+'/timeline.json'));R=44100;N=int(TL['total']*R)+R;out=np.zeros(N);rng=np.random.default_rng(1)
def lp(x,a):
    y=np.zeros_like(x);s=0
    for i in range(len(x)):s+=a*(x[i]-s);y[i]=s
    return y
def lpf(x,a):  # 빠른 1차 저역 통과(벡터)
    from scipy.signal import lfilter
    return lfilter([a],[1,a-1],x)
def add(t,x,g=1):
    i=int(t*R);x=x[:max(0,N-i)];out[i:i+len(x)]+=x*g
def whoosh(d=0.45):
    n=int(d*R);t=np.arange(n)/R;x=rng.standard_normal(n)
    hi=x-lpf(x,0.02);env=np.sin(np.pi*t/d)**2;return lpf(hi,0.25)*env*0.9
def roar(d,rise=0.3):
    n=int(d*R);t=np.arange(n)/R;x=rng.standard_normal(n);y=lpf(x,0.03)*3
    fl=1+0.35*np.sin(2*np.pi*7*t+rng.random()*6)*np.sin(2*np.pi*3.1*t)
    cr=(rng.random(n)<0.0009)*rng.standard_normal(n)*3;cr=lpf(cr,0.5)
    env=np.minimum(1,t/rise)*np.minimum(1,(d-t)/0.3);return (y*fl+cr)*env
def boom():
    n=int(0.7*R);t=np.arange(n)/R;x=lpf(rng.standard_normal(n),0.02)*5*np.exp(-t*6)
    th=np.sin(2*np.pi*(70-30*t)*t)*np.exp(-t*8)*0.8;return x+th
def whistle(d=0.45):
    n=int(d*R);t=np.arange(n)/R;f=1300-900*t/d;ph=2*np.pi*np.cumsum(f)/R
    return np.sin(ph)*0.12*np.sin(np.pi*t/d)+lpf(rng.standard_normal(n),0.1)*0.25*(t/d)
st=TL['starts'];m0=TL['m0'];MD=0.5;D=[st[1]-st[0],st[2]-st[1],st[3]-st[2],TL['total']-st[3]]
# 목소리
for i in range(4):
    v,sr=sf.read(f'{V}/v{i+1}.wav')
    if v.ndim>1:v=v.mean(1)
    v=np.interp(np.arange(int(len(v)*R/sr))/R*sr,np.arange(len(v)),v)
    add(st[i]+0.15,v/np.abs(v).max()*0.85,1.0)
fx=np.zeros(N);o=out;out=fx
add(st[0]+m0[0],whoosh(0.4),0.25)
for i in (1,2,3): add(st[i]+m0[i],whoosh(),0.55)
me=[st[i]+m0[i]+MD for i in range(4)]
add(me[1]-0.15,roar(st[2]-me[1]+0.15),0.35)
MET=[0.0,0.2,0.38,0.55,0.7,0.85,1.0,1.15]
for dl in MET:
    t0=me[2]-0.1+dl;add(t0,whistle(),0.5);add(t0+0.45,boom(),0.45)
add(me[3]-0.15,roar(TL['total']-me[3]+0.15,0.5),0.32)
fx=fx/ max(1e-6,np.abs(fx).max())*0.5
mix=o+fx;mix=mix/max(1,np.abs(mix).max()/0.95)
sf.write(S+'/audio.wav',mix[:int(TL['total']*R)],R);print('ok',len(mix)/R)
