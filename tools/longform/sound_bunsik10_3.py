# '하루 분식집' 10분 3편 배경음악·효과음(2026-12-27 사용자 "배경음악이랑 효과음 넣어줘"). 모두 직접 합성(남의 음원 없음)
# python sound_bunsik10_3.py <timeline.json> <voice.wav> <저장 폴더>  →  mix.wav(48kHz 스테레오), bgm.wav, sfx.wav
# 배경음악은 장마다 빠르기·조·악기를 바꾸고, 말할 때 저절로 작아진다. 효과음은 줄 번호(SFX)와 분홍 자막(뾱)에 붙인다
import sys,json,os,numpy as np,soundfile as sf
TL,VO,OUT=sys.argv[1:4];tl=json.load(open(TL));SR=48000;N=int(tl['end']*SR)+SR
S={x['n']:x for x in json.load(open(os.path.dirname(os.path.abspath(__file__))+'/ep_bunsik10_3.json')) if 'n' in x}
E={e['n']:e for e in tl['L'] if 'n' in e};SEC=[e for e in tl['L'] if 'sec' in e]
rng=np.random.default_rng(3);T=lambda d:np.arange(int(d*SR))/SR;f=lambda m:440*2**((m-69)/12)
def lp(x,c):   # 부드럽게(주파수에서 깎음)
  X=np.fft.rfft(x);w=np.fft.rfftfreq(len(x),1/SR);return np.fft.irfft(X/(1+(w/c)**4),len(x))
def hp(x,c):
  X=np.fft.rfft(x);w=np.fft.rfftfreq(len(x),1/SR);r=(w/c)**4;return np.fft.irfft(X*r/(1+r),len(x))
def fade(x,a=.004,b=.02):
  x=x.copy();i,j=int(a*SR),int(b*SR);x[:i]*=np.linspace(0,1,i);x[-j:]*=np.linspace(1,0,j);return x
noise=lambda d:rng.standard_normal(int(d*SR))
# ── 악기 ──
def mar(m,d=.5): t=T(d);return fade((np.sin(2*np.pi*f(m)*t)+.35*np.sin(2*np.pi*f(m)*3.93*t)*np.exp(-t*30))*np.exp(-t*9))
def piz(m,d=.45): t=T(d);h=sum(np.sin(2*np.pi*f(m)*k*t)/k*np.exp(-t*(7+4*k)) for k in range(1,7));return fade(h*.7)
def bas(m,d=.35): t=T(d);return fade((np.sin(2*np.pi*f(m)*t)+.4*np.sin(4*np.pi*f(m)*t)+.15*np.sin(6*np.pi*f(m)*t))*np.exp(-t*6))
def clar(m,d): t=T(d);h=sum(np.sin(2*np.pi*f(m)*k*(t)+.02*np.sin(2*np.pi*5*t))/k**1.3 for k in (1,3,5,7));return fade(h*np.minimum(1,t/.03)*np.exp(-t*1.5),.02,.05)
def org(m,d): t=T(d);return fade(sum(np.sin(2*np.pi*f(m)*k*t)/k for k in (1,2,4))*(1+.1*np.sin(2*np.pi*6*t)),.02,.08)
def kick(): t=T(.18);return fade(np.sin(2*np.pi*(50*t+3.5*(1-np.exp(-t*35))))*np.exp(-t*18))
def snap(): return fade(hp(noise(.09),1500)*np.exp(-T(.09)*45))*.35
def shk(): return fade(hp(noise(.05),6000)*np.exp(-T(.05)*70))*.22
def add(buf,x,t,g=1):
  i=int(t*SR)
  if i<0 or i>=len(buf):return
  x=x[:len(buf)-i];buf[i:i+len(x)]+=x*g
# ── 배경음악: 장마다 (빠르기, 으뜸음, 단조, 가락 악기, 화음 진행(도수), 가락 씨앗) ──
MU={1:(118,60,0,mar,[0,5,3,4],11),2:(96,57,1,piz,[0,5,3,4],23),3:(132,62,0,piz,[0,3,4,0],37),4:(108,65,0,clar,[0,5,1,4],41),5:(100,57,1,org,[0,3,5,4],53),6:(124,67,0,mar,[0,4,5,3],67)}
bgm=np.zeros(N);cache={}
def C(fn,*a):
  k=(fn.__name__,)+a
  if k not in cache:cache[k]=fn(*a)
  return cache[k]
for i,s in enumerate(SEC):
  bpm,root,mn,lead,prog,seed=MU[s['sec']];b=60/bpm;t0=s['t'];t1=(SEC[i+1]['t'] if i+1<len(SEC) else tl['end']);sc=[0,2,3,5,7,8,10] if mn else [0,2,4,5,7,9,11]
  deg=lambda d:root+sc[d%7]+12*(d//7);part=np.zeros(int((t1-t0+1)*SR));r=np.random.default_rng(seed)
  mot=[[(int(r.choice([0,2,4,7,4,2,1])),x) for x in sorted(r.choice(8,int(r.integers(3,6)),replace=False)/2)] for _ in range(4)]
  bar=0;t=0
  while t<t1-t0:
    ch=prog[bar%4];ph=(bar//4)%4   # 네 마디씩 A A' B A로 바꿔 지루하지 않게
    for q in range(4):
      add(part,C(bas,deg(ch)-24 if q%2==0 else deg(ch+4)-24),t+q*b,.55)
      if q%2:
        for k in (0,2,4):add(part,C(piz,deg(ch+k)-(12 if root>62 else 0)),t+q*b,.2)
        add(part,C(snap),t+q*b,.7)
      else:add(part,C(kick),t+q*b,.55)
      for h in (0,.5):add(part,C(shk),t+(q+h)*b,.6 if h else .35)
    if not(ph==2 and bar%2==0):
      for d,x in mot[(bar+(2 if ph==2 else 0))%4]:
        n=deg(ch+d)+(12 if root<62 else 0);sw=x*b+(.08*b if x%1 else 0)
        add(part,C(lead,n,.42) if lead in(clar,org) else C(lead,n),t+sw,.3 if lead in(clar,org) else .42)
    t+=4*b;bar+=1
  j=int((t1-t0-.55)*SR);part=part[:int((t1-t0)*SR)];part[j:]*=np.linspace(1,0,len(part)-j)**2
  add(bgm,part,t0)
bgm=lp(bgm,7000)
add(bgm,sum(mar(60+k,1.5)*np.exp(-T(1.5)) for k in (0,4,7,12)),tl['end']-1.7,.4)
# ── 효과음 ──
def pop(): t=T(.09);return fade(np.sin(2*np.pi*(420*t+3800*t*t))*np.exp(-t*28))
def whoosh(d=.5): t=T(d);x=noise(d);a=lp(hp(x,500),1500);c=lp(hp(x,1500),5000);u=t/d;return fade((a*(1-u)+c*u)*np.sin(np.pi*u)**2)*1.2
def ding(): t=T(.9);return fade(sum(np.sin(2*np.pi*f0*t)*np.exp(-t*q)*g for f0,q,g in((1568,5,1),(3136,8,.4),(4710,12,.2))))*.6
def dingdong(): x=np.zeros(int(1.2*SR));add(x,ding(),0);add(x,np.interp(np.arange(0,int(.9*SR),.75),np.arange(int(.9*SR)),ding())[:int(.8*SR)],.18);return x
def buzz(): t=T(.55);return fade(lp(np.sign(np.sin(2*np.pi*155*t))+np.sign(np.sin(2*np.pi*164*t)),1400))*.4
def boing(): t=T(.6);return fade(np.sin(2*np.pi*(180*t+14*np.sin(2*np.pi*9*t)*np.exp(-t*5)/9))*np.exp(-t*5))*.9
def slideu(d=1.0): t=T(d);return fade(np.sin(2*np.pi*(250*t+450*t*t/d))*.6*np.minimum(1,t/.05))
def slided(d=.7): t=T(d);return fade(np.sin(2*np.pi*(800*t-300*t*t/d))*.5)
def boom(): t=T(1.1);return fade(np.sin(2*np.pi*(42*t+4*(1-np.exp(-t*14))))*np.exp(-t*4)+.5*lp(noise(1.1),900)*np.exp(-t*7))*1.1
def dun(): x=np.zeros(int(1.5*SR));[add(x,lp(sum(np.sign(np.sin(2*np.pi*f(m)*T(d)))for m in (38,45,50))*np.exp(-T(d)*2.5),900),q,.35) for q,d in((0,.25),(.28,1.1))];return fade(x)
def chop(d): x=np.zeros(int(d*SR));[add(x,fade(hp(noise(.05),900)*np.exp(-T(.05)*90))*.8+0*T(.05),q) or add(x,fade(np.sin(2*np.pi*190*T(.05))*np.exp(-T(.05)*60)),q,.7) for q in np.arange(.05,d-.1,.125)];return x
def shing(): t=T(.7);return fade(sum(np.sin(2*np.pi*q*t) for q in(3100,4270,5630,7010))*np.exp(-t*7))*.18
def munch(d=1.0): x=np.zeros(int(d*SR));[add(x,fade(lp(hp(noise(.09),350),2600)*np.exp(-T(.09)*30)),q,.8) for q in np.arange(.05,d-.1,.24)];return x
def cricket(d=1.4): t=T(d);return fade(np.sin(2*np.pi*4300*t)*(np.sin(2*np.pi*32*t)>0)*((t%.7)<.32))*.22
def roll(d): t=T(d);x=np.zeros(len(t));[add(x,snap()*2.2,q,.5+.5*q/d) for q in np.arange(0,d-.05,.045)];return x
def fan(): x=np.zeros(int(1.8*SR));[add(x,lp(sum(np.sin(2*np.pi*f(m+k)*n*T(d))/n for n in range(1,8) for k in(0,4,7))*np.minimum(1,T(d)/.02),4000),q,.16) for m,q,d in((60,0,.14),(60,.16,.14),(60,.32,.14),(65,.48,.35),(67,.86,.8))];return fade(x,.004,.3)
def heart(): x=np.zeros(int(1.5*SR));[add(x,kick(),q,g) for q,g in((0,1.2),(.2,.8),(.7,1.2),(.9,.8))];return x
def wah(): x=np.zeros(int(1.5*SR));[add(x,lp(sum(np.sin(2*np.pi*f(m)*n*(T(d)-.0008*np.sin(2*np.pi*6*T(d))))/n for n in range(1,7)),1300)*np.exp(-T(d)*2),q,.45) for m,q,d in((58,0,.28),(57,.3,.28),(56,.6,.28),(55,.9,.55))];return fade(x)
def sparkle(): x=np.zeros(int(.9*SR));[add(x,mar(84+k,.4),i*.07,.4) for i,k in enumerate((0,4,7,12,16,19))];return x
def bubble(): x=np.zeros(int(1.1*SR));[add(x,fade(np.sin(2*np.pi*(q*T(.08)+1500*T(.08)**2))*np.exp(-T(.08)*20)),i*.13,.6) for i,q in enumerate((210,300,240,350,260,320,230))];return x
def tick(): return fade(np.sin(2*np.pi*1900*T(.04))*np.exp(-T(.04)*90))*.7
def cash(): x=np.zeros(int(.9*SR));add(x,tick(),0);add(x,ding(),.09,.8);return x
sfx=np.zeros(N);LOG=[]
def P(n,x,g=.5,at='s',o=0): e=E[n];add(sfx,x,e['t']+(e['d'] if at=='e' else 0)+o,g);LOG.append(n)
for s in SEC:add(sfx,whoosh(),s['t']-.12,.5);add(sfx,sparkle(),s['t']+.12,.4)
for n in (19,23,28,31,36,37):P(n,tick(),.6,o=-.05)
for n in (19,23,36):P(n,wah(),.32,'e',-.05)
for n in (28,31,37):P(n,sparkle(),.45,'e',-.05)
P(14,dun(),.5,o=-.15);P(8,ding(),.35,'e');P(45,shing(),.6,'e',-.1)
for n in (50,52,54,69,74,76,80,88):P(n,dingdong(),.36,'e',-.05)      # 딥다크 "통과"
for n in (61,206):P(n,buzz(),.5,'e',-.05)                          # 탈락·실격
for n in (63,177,230):P(n,dun(),.6)                                  # 쏘아봄(세 번)
P(84,bubble(),.5,'e',-.3);P(86,bubble(),.45,'e',-.1);P(67,sparkle(),.5,'e')
P(98,munch(.8),.5,'e',-.05)
for n in (100,102,109,123):P(n,buzz(),.28,'e',-.05)                  # 베스 감점
P(107,sparkle(),.45,o=.3);P(121,sparkle(),.4,'e')
P(106,shing(),.7);P(106,chop(E[106]['d']),.5,o=.15)
P(113,boom(),.75,'e',-.2);P(114,slideu(.6),.45);P(114,boing(),.5,o=.55);P(125,cricket(1.5),.7);P(135,slided(),.4,'e',-.1)
P(140,munch(.6),.45,o=-.1)
for n in (148,152,162):P(n,munch(E[n]['d']-.1),.6)
P(161,wah(),.3,'e');P(163,sparkle(),.45,'e');P(167,munch(.5),.4,o=-.4);P(168,heart(),.6,'e',-.2);P(172,cricket(1.0),.5,'e');P(174,fan(),.4,'e',-.1);P(176,cash(),.5,'e')
for n in (91,130,178):P(n,ding(),.45,'e')                            # 점수
for n in (185,189):P(n,cash(),.45,'e',-.05)
P(190,dun(),.45,'e');P(188,buzz(),.32,'e');P(195,wah(),.35,'e');P(198,boing(),.45,'e')
P(203,roll(E[203]['d']),.4);P(203,munch(E[203]['d']-.3),.4);P(210,fan(),.55,'e',-.1);P(213,wah(),.3,'e')
P(225,slided(.45),.45);P(225,boing(),.6,o=.45);P(232,sparkle(),.4,'e');P(238,boing(),.35,'e');P(239,cash(),.35,'e')
P(248,dun(),.4,'e');P(249,cricket(1.0),.5,'e');P(250,boom(),.35,'e',-.3);P(251,cricket(1.5),.75);P(253,munch(.9),.45,'e',-.05);P(256,fan(),.45,'e',-.05)
for n,x in S.items():                                                # 분홍 자막 뾱(다른 효과음이 줄 머리에 있으면 작게)
  if x.get('cap'):P(n,pop(),.34,o=.15)
# ── 섞기: 말할 때 배경음악을 낮춤 ──
v,sr=sf.read(VO);v=np.interp(np.arange(N)/SR,np.arange(len(v))/sr,v,right=0)
env=np.zeros(N)
for e in tl['L']:
  if e.get('F'):env[int((e['t']-.08)*SR):int((e['t']+e['d']+.12)*SR)]=1
k=int(.18*SR);cs=np.cumsum(np.concatenate([np.zeros(k),env]));env=(cs[k:]-cs[:-k])/k
rms=lambda x:np.sqrt(np.mean(x[np.abs(x)>1e-4]**2));vr=rms(v)
bgm*=vr/rms(bgm)*10**(-11/20)*(1-.5*env[:N])          # 말 없을 때 목소리보다 -11dB, 말할 때 -17dB
sfx=np.tanh(sfx*vr/.13*.62);pan=int(.011*SR)
sf.write(OUT+'/bgm.wav',np.clip(bgm,-1,1),SR);sf.write(OUT+'/sfx.wav',sfx,SR)
R=np.concatenate([np.zeros(pan),bgm[:-pan]]);mid=v+sfx
m=np.stack([mid+bgm*.85+R*.15,mid+bgm*.6+R*.4],1);p=np.abs(m).max();m=m/max(1,p/.97)
sf.write(OUT+'/mix.wav',m[:int(tl['end']*SR)],SR)
db=lambda x:round(20*np.log10(rms(x)/vr),1);print('효과음',len(LOG)+12,'개, 목소리 대비 배경음악',db(bgm),'dB, 효과음',db(sfx),'dB, 최고',round(p,2))
