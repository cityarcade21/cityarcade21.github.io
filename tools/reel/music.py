import numpy as np,wave
SR=44100;D=16.5;n=int(SR*D);t=np.arange(n)/SR;L=np.zeros(n);R=np.zeros(n)
f=lambda m:440*2**((m-69)/12)
def pad(notes,s,e,amp=.05):
    i0,i1=int(s*SR),int(e*SR);tt=np.arange(i1-i0)/SR;env=np.minimum(1,tt/1.2)*np.minimum(1,(e-s-tt)/1.0)
    for k,m in enumerate(notes):
        for det,ch in((-.12,0),(.12,1)):
            w=np.sin(2*np.pi*f(m)*(1+det/100)*tt)+.3*np.sin(2*np.pi*2*f(m)*tt)
            (L if ch==0 else R)[i0:i1]+=amp*env*w
def piano(m,s,amp=.12,pan=.5):
    i0=int(s*SR);ln=min(int(3.5*SR),n-i0);tt=np.arange(ln)/SR
    env=np.exp(-tt*1.6)*np.minimum(1,tt/.005)
    w=sum(a*np.sin(2*np.pi*f(m)*h*tt)*np.exp(-tt*h*.6) for h,a in((1,1),(2,.45),(3,.18),(4,.08)))
    L[i0:i0+ln]+=amp*env*w*(1-pan);R[i0:i0+ln]+=amp*env*w*pan
ch=[(0,[48,55,64,71]),(4,[45,52,60,67]),(8,[41,48,57,64]),(12,[43,50,59,66])]
for s,nt in ch: pad(nt,s,min(s+4.6,D))
arp={0:[72,76,79,83],4:[69,72,76,79],8:[65,69,72,76],12:[67,71,74,79]}
for s,nt in arp.items():
    for k in range(8):
        piano(nt[k%4]+(12 if k==7 else 0),s+.25+k*.5,amp=.07+.03*(k==0),pan=.3+.4*(k%2))
# 2027 swell + chime at 2.7s
sw=(t>1.2)&(t<2.9);g=np.where(sw,np.clip((t-1.2)/1.5,0,1)**2,0)*np.where(t<2.7,1,np.clip(1-(t-2.7)/.2,0,1))
noise=np.random.default_rng(1).standard_normal(n);from numpy import convolve
k=np.ones(60)/60;wn=convolve(noise,k,'same')
L+=.25*g*wn;R+=.25*g*np.roll(wn,300)
for m in(84,88,91,96): piano(m,2.7,amp=.06,pan=.5)
# wind bed
k2=np.ones(400)/400;wind=convolve(np.random.default_rng(2).standard_normal(n),k2,'same')*6
mod=.6+.4*np.sin(2*np.pi*t/7);L+=.05*wind*mod;R+=.05*np.roll(wind,2000)*mod
fade=np.minimum(1,t/.8)*np.clip((D-t)/2.0,0,1);L*=fade;R*=fade
m=max(abs(L).max(),abs(R).max());L,R=L/m*.85,R/m*.85
x=(np.stack([L,R],1)*32767).astype(np.int16)
w=wave.open('music.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes(x.tobytes());w.close();print('ok')
