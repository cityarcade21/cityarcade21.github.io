
import numpy as np, wave
sr=44100;D=15.0;n=int(sr*D);T=np.arange(n)/sr;bpm=104;beat=60/bpm;HIT=12.0
rng=np.random.default_rng(7)
def lp(x,fc,order=2):
    X=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/sr);return np.fft.irfft(X/(1+(f/fc)**(2*order)),len(x))
def hp(x,fc):
    X=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/sr);return np.fft.irfft(X*(f/fc)**2/(1+(f/fc)**2),len(x))
def saw(f,t):return 2*((t*f)%1)-1
def note(m):return 440*2**((m-69)/12)
def place(buf,sig,at):
    i=int(at*sr)
    if i>=len(buf) or i<0:return
    m=min(len(sig),len(buf)-i);buf[i:i+m]+=sig[:m]
def env(L,a,d,s=0):
    x=np.arange(int(L*sr))/sr;return np.minimum(1,x/a)*(s+(1-s)*np.exp(-x/d))
# 화음 진행 (두 마디씩): Am - F - C - G
chords=[[57,60,64,67],[53,57,60,64],[48,55,60,64],[55,59,62,67]];bar=beat*4;clen=bar*2
pad=np.zeros(n);bass=np.zeros(n);arp=np.zeros(n);lead=np.zeros(n);drums=np.zeros(n);kickenv=np.zeros(n)
nch=int(D/clen)+1
for c in range(nch):
    t0=c*clen;ch=chords[c%4];L=clen+.6;x=np.arange(int(L*sr))/sr
    e=np.minimum(1,x/.7)*np.minimum(1,(L-x)/.6)
    s=sum(saw(note(m)*d,x) for m in ch for d in (.996,1.004,.5))/len(ch)
    place(pad,s*e,t0)
pad=lp(pad,1100)*.16
for b in range(int(D/beat)*2):
    t0=b*beat/2;c=int(t0/clen)%4;ch=chords[c]
    if 1.5<=t0<HIT-1.4 or t0>=HIT:
        m=ch[[0,2,1,3,2,1,3,2][b%8]]+12;L=beat*.9;x=np.arange(int(L*sr))/sr
        g=.5 if t0>=HIT else 1.0
        place(arp,(saw(note(m),x)*.5+np.sin(2*np.pi*note(m)*x))*np.exp(-x/.16)*np.minimum(1,x/.004)*g,t0)
        place(arp,(np.sin(2*np.pi*note(m)*x))*np.exp(-x/.16)*.35*g,t0+beat*.75)
    if 4.5<=t0<HIT-1.4 and b%2==0:
        m=ch[0]-24+(12 if (b//2)%4==3 else 0);L=beat*.95;x=np.arange(int(L*sr))/sr
        place(bass,(np.sin(2*np.pi*note(m)*x)+.4*saw(note(m),x))*np.minimum(1,x/.006)*np.exp(-x/.5),t0)
arp=lp(arp,3200)*.085;bass=lp(bass,260)*.34
melody=[76,74,72,74,76,79,76,72,69,72,74,72,71,67,69,69]
for i,m in enumerate(melody):
    t0=7.4+i*beat*.75
    if t0>HIT-1.5:break
    L=beat*.9;x=np.arange(int(L*sr))/sr
    place(lead,(saw(note(m),x)+saw(note(m)*1.006,x))*np.minimum(1,x/.03)*np.exp(-x/.5),t0)
lead=lp(lead,2400)*.075
def kick():
    x=np.arange(int(.4*sr))/sr;f=42+95*np.exp(-x*26);return np.sin(2*np.pi*np.cumsum(f)/sr)*np.exp(-x*8)
def clap():
    L=int(.25*sr);x=np.arange(L)/sr;return rng.standard_normal(L)*np.exp(-x*20)
def hat():
    L=int(.06*sr);x=np.arange(L)/sr;return rng.standard_normal(L)*np.exp(-x*70)
hats=np.zeros(n);claps=np.zeros(n)
for b in range(int(D/beat)):
    t0=b*beat
    if 3<=t0<HIT-1.4 and (t0>=4.5 or b%2==0):
        place(drums,kick(),t0);x=np.arange(int(.3*sr))/sr;place(kickenv,np.exp(-x/.09),t0)
    if 4.5<=t0<HIT-1.4:
        if b%2==1:place(claps,clap(),t0)
        place(hats,hat(),t0+beat/2)
        if t0>=7.4:place(hats,hat()*.6,t0+beat/4);place(hats,hat()*.6,t0+beat*3/4)
drums=drums*.5+hp(claps,900)*.11+hp(hats,6000)*.07
duck=1-.55*np.clip(kickenv,0,1)
# 상승음과 제목에서의 울림
L=int(1.4*sr);x=np.arange(L)/sr;riser=np.zeros(n);place(riser,rng.standard_normal(L)*(x/1.4)**2.4,HIT-1.4);riser=hp(riser,1500)*.16
L=int(2.95*sr);x=np.arange(L)/sr;hit=np.zeros(n)
place(hit,np.sin(2*np.pi*np.cumsum(36+80*np.exp(-x*12))/sr)*np.exp(-x*2.2)*.9,HIT)
bell=sum(np.sin(2*np.pi*note(m)*x)*np.exp(-x/(1.6-.1*i)) for i,m in enumerate((69,76,81,84,88)))*.05
place(hit,bell,HIT)
L2=int(.5*sr);x2=np.arange(L2)/sr;sw=np.zeros(n);place(sw,rng.standard_normal(L2)*np.exp(-x2*9),HIT);hit+=hp(sw,2500)*.2
mix=(pad+arp+lead)*duck+bass*(1-.3*np.clip(kickenv,0,1))+drums+riser+hit
fade=np.minimum(1,T/.6)*np.minimum(1,(D-T)/1.0);mix*=fade
mix=np.tanh(mix*1.5);mix*=.9/np.max(np.abs(mix))
d=int(.013*sr);R=np.concatenate([np.zeros(d),mix[:-d]])*.92+mix*.08;Lc=mix
st=np.stack([Lc,R],1)
w=wave.open('trailer/music15.wav','w');w.setnchannels(2);w.setsampwidth(2);w.setframerate(sr);w.writeframes((st*32767).astype('<i2').tobytes());w.close();print('music ok',np.abs(mix).mean())
