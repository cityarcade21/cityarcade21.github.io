# 화염 마법 소리(릴스4, 2026-12-15): 모으기(쉬익 커짐) → 불길(화르르 2초) → 터짐(쿵). python3 fire_sfx.py <in.wav> <out.wav> <FIRE초>
import sys,wave,numpy as np
src,out,F=sys.argv[1],sys.argv[2],float(sys.argv[3])
w=wave.open(src);SR=w.getframerate();x=np.frombuffer(w.readframes(w.getnframes()),np.int16).reshape(-1,2).astype(np.float32)/32768;w.close()
rng=np.random.default_rng(3);n=len(x)
def lp(s,a):   # 한 줄 저역 통과(a 작을수록 낮은 소리)
    y=np.empty_like(s);v=0.
    for i in range(len(s)):v+=a*(s[i]-v);y[i]=v
    return y
def add(s,at,g):
    i=int(at*SR);s=s[:max(0,n-i)];x[i:i+len(s)]+=(s*g)[:,None]
def seg(d):return rng.standard_normal(int(d*SR))
tt=lambda d:np.arange(int(d*SR))/SR
c=.55;e=tt(c)/c;add(lp(seg(c),.05+.25*e[-1])*e**2*1.6,F-c,.5)                       # 모으기
d=2.2;a=tt(d);roar=lp(seg(d),.12)*np.minimum(1,a/.06)*np.exp(-a/1.1)*(1+.35*np.sin(2*np.pi*9*a+rng.random()*6));add(roar*2.2,F,.55)   # 불길
b=1.6;bb=tt(b);boom=np.sin(2*np.pi*np.cumsum(38+60*np.exp(-bb*8))/SR)*np.exp(-bb*3)+lp(seg(b),.08)*np.exp(-bb*2.2)*1.5;add(boom,F+.45,.7)   # 터짐
m=np.abs(x).max();x=x/max(1,m/.98)
o=wave.open(out,'wb');o.setnchannels(2);o.setsampwidth(2);o.setframerate(SR);o.writeframes((x*32767).astype(np.int16).tobytes());o.close()
