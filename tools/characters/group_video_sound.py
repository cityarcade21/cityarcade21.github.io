# 단체 영상 소리(2026-12-12): 120BPM 짧은 비트 + 흔들기 시작 반짝 소리 + 3초 전환 휙 + 끝 화음. python3 group_video_sound.py <저장.wav> [초] [목소리.json]
# 목소리.json: [[시작초, wav경로], ...]가 있으면 대사를 얹고 음악을 낮추며(.35), 전환 휙 소리는 뺀다(대사와 겹치지 않게)
import sys,wave,json,numpy as np
out=sys.argv[1];D=float(sys.argv[2]) if len(sys.argv)>2 else 6.0;SR=44100;n=int(SR*D);x=np.zeros((n,2));t=np.arange(n)/SR;rng=np.random.default_rng(7);VO=json.load(open(sys.argv[3])) if len(sys.argv)>3 else None
def add(sig,at,pan=0.0,g=1.0):
    i=int(at*SR);sig=sig[:max(0,n-i)];x[i:i+len(sig),0]+=sig*g*(1-pan);x[i:i+len(sig),1]+=sig*g*(1+pan)
def env(d,a=.005,r=None):
    m=int(d*SR);e=np.ones(m);ai=max(1,int(a*SR));e[:ai]=np.linspace(0,1,ai);e*=np.exp(-np.arange(m)/SR/(r or d/4));return e
def tone(f,d,a=.005,r=None,kind='saw'):
    tt=np.arange(int(d*SR))/SR;ph=(f*tt)%1
    w={'sin':np.sin(2*np.pi*f*tt),'saw':2*ph-1,'sq':np.sign(np.sin(2*np.pi*f*tt))*.6,'tri':2*abs(2*ph-1)-1}[kind];return w*env(d,a,r)
def kick():
    d=.35;tt=np.arange(int(d*SR))/SR;f=50+110*np.exp(-tt*28);return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-tt*9)
def hat(d=.06):return rng.standard_normal(int(d*SR))*env(d,.001,.012)*.5
def clap():
    d=.25;s=rng.standard_normal(int(d*SR))*env(d,.002,.05);return np.convolve(s,[1,-1],'same')*.6
B=.5;hz=lambda m:440*2**((m-69)/12)
prog=[[60,64,67,71],[57,60,64,67],[53,57,60,64],[55,59,62,67]]   # Cmaj7 Am7 Fmaj7 G
bass=[36,33,29,31]
import os
CALM=os.environ.get('CALM')=='1'   # 차분한 판(2026-12-12 사용자: "배경음향이 정신없음"): 북·박수·하이햇 없이 느린 화음 깔개 + 드문 종소리
if CALM:
    for k in range(int(D/2)+1):
        at=k*2.0;c=prog[k%4]
        for m in c:
            d=2.6;tt=np.arange(int(d*SR))/SR;e=np.minimum(1,tt/.6)*np.exp(-tt/2.2);add((np.sin(2*np.pi*hz(m)*tt)+.3*np.sin(2*np.pi*hz(m)*2*tt))*e*.06,at)
        add(tone(hz(bass[k%4]+12),2.2,.08,.9,'sin')*.18,at)
        for i,m in enumerate([c[0]+24,c[2]+12,c[1]+24]):add(tone(hz(m),1.0,.003,.35,'sin')*.07,at+.5+i*.5,(i-1)*.3)
for k in (range(0) if CALM else range(int(D/B)+1)):
    at=k*B
    if at>=D:break
    add(kick(),at,0,.9)
    if k%2==1:add(clap(),at,0,.45)
    add(hat(),at+B/2,.3,.5);add(hat(.03),at+B*.75,-.3,.3)
    c=prog[(k//2)%4]
    if k%2==0:
        for m in c:add(tone(hz(m),.42,.01,.12,'saw')*.07,at,0,1);add(tone(hz(m+12),.3,.005,.07,'tri')*.05,at+B*.5,.2)
    add(tone(hz(bass[(k//2)%4]),.45,.005,.18,'sq')*.28,at);add(tone(hz(bass[(k//2)%4]+12),.2,.005,.06,'sq')*.12,at+B*.5)
# 흔들기 시작: 반짝 아르페지오
for i,m in (enumerate([84,88,91,96]) if CALM else enumerate([84,88,91,96,100])):add(tone(hz(m),.25,.002,.08,'sin')*.18,.25+i*.06,(i-2)*.2)
# 3초 전환: 위로 휙
d=.55;tt=np.arange(int(d*SR))/SR;f=300+2400*(tt/d)**2;sw=rng.standard_normal(len(tt));sw=np.convolve(sw,np.ones(6)/6,'same')*np.sin(np.pi*tt/d)*.35+np.sin(2*np.pi*np.cumsum(f)/SR)*np.sin(np.pi*tt/d)*.08
if not VO:
    add(sw,2.45);add(tone(hz(96),.6,.002,.25,'sin')*.2,2.98);add(tone(hz(103),.6,.002,.25,'sin')*.15,3.02)
# 끝: 화음 울림
for m in [72,76,79,84]:add(tone(hz(m),1.2,.01,.5,'tri')*.08,D-1.1)
x=np.tanh(x*1.2);x/=max(1e-9,np.abs(x).max())/.89
if os.environ.get('NOBGM')=='1':x*=0   # 배경음악 빼기(2026-12-14 비키니9 사용자 "배경음악빼기"), 목소리만
if VO:
    x*=.3 if CALM else .33;v=np.zeros_like(x)
    for at,f in VO:
        w=wave.open(f);a=np.frombuffer(w.readframes(w.getnframes()),'<i2').astype(float).reshape(-1,w.getnchannels())/32767;w.close()
        if a.shape[1]==1:a=np.repeat(a,2,1)
        a/=max(1e-9,np.abs(a).max())/.8;i=int(at*SR);a=a[:max(0,n-i)];v[i:i+len(a)]+=a
    x=np.tanh((x+v)*1.1);x/=max(1e-9,np.abs(x).max())/.9
fo=int(.03*SR);x[-fo:]*=np.linspace(1,0,fo)[:,None]
w=wave.open(out,'wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((x*32767).astype('<i2').tobytes());w.close()
