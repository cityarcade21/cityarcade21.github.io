# 롱폼 배경음악(2026-12-12 롱폼2, 사용자: 가벼운 예능풍·직접 만들어 저작권 걱정 없게): python3 bgm.py <저장.wav> <길이초> [bpm]
# 손으로 만든 소리만 씀(줄 뜯기 Karplus-Strong 아르페지오 + 낮은 베이스 + 실로폰 짧은 가락 + 작은 북·손뼉·셰이커). 8마디(F Dm Bb C / Bb C Am Dm-Gm C F F)를 되풀이하고 끝은 F로 맺는다
import sys,numpy as np,wave
OUT,DUR=sys.argv[1],float(sys.argv[2]);BPM=float(sys.argv[3]) if len(sys.argv)>3 else 112
SR=44100;bt=60/BPM;bar=4*bt;N=int((DUR+2)*SR);L=np.zeros(N);R=np.zeros(N);rng=np.random.default_rng(7)
f=lambda m:440*2**((m-69)/12)
def add(sig,t,pan=0.,g=1.):
    i=int(t*SR);j=min(N,i+len(sig))
    if i>=N:return
    L[i:j]+=sig[:j-i]*g*(1-pan)/1.0;R[i:j]+=sig[:j-i]*g*(1+pan)/1.0
def pluck(m,d=.6):
    p=int(SR/f(m));buf=rng.uniform(-1,1,p);n=int(d*SR);o=np.zeros(n)
    for k in range(n):o[k]=buf[k%p];buf[k%p]=.5*(buf[k%p]+buf[(k+1)%p])*.996
    return o*np.minimum(1,np.arange(n)/60)
PC={}
def pl(m):
    if m not in PC:PC[m]=pluck(m)
    return PC[m]
def bass(m,d):
    n=int(d*SR);t=np.arange(n)/SR;e=np.exp(-t*3.5)*np.minimum(1,t/.01)
    return (np.sin(2*np.pi*f(m)*t)+.25*np.sin(4*np.pi*f(m)*t))*e
def bell(m,d=.9):
    n=int(d*SR);t=np.arange(n)/SR;e=np.exp(-t*6)
    return (np.sin(2*np.pi*f(m)*t)+.35*np.sin(2*np.pi*f(m)*4*t)*np.exp(-t*12))*e
def kick():
    n=int(.18*SR);t=np.arange(n)/SR;fr=55+90*np.exp(-t*40);return np.sin(2*np.pi*np.cumsum(fr)/SR)*np.exp(-t*18)
def noise(d,dec,hp):
    n=int(d*SR);x=rng.uniform(-1,1,n);x=x-np.concatenate([[0]*hp,x[:-hp]])*.95 if hp else x;return x*np.exp(-np.arange(n)/SR*dec)
K,CL,SH=kick(),noise(.15,30,1),noise(.05,80,1)
# 코드: (뿌리 음, 화음 음들)
CH={'F':(41,[65,69,72]),'Dm':(38,[62,65,69]),'Bb':(46,[62,65,70]),'C':(36,[64,67,72]),'Am':(45,[64,69,72]),'Gm':(43,[62,67,70])}
PROG=['F','Dm','Bb','C','F','Dm','Bb','C','Bb','C','Am','Dm','Gm','C','F','F']
MEL={4:[(0,77),(1.5,76),(2,74),(3,72)],6:[(0,74),(1,72),(2,70),(2.5,69)],12:[(0,79),(1,77),(1.5,76),(2,74)],13:[(0,76),(2,79)],14:[(0,77),(1,81),(2,77)]}
ARP=[0,1,2,1,0,2,1,2]
nb=int(np.ceil(DUR/bar));end=nb*bar
for b in range(nb):
    t0=b*bar;last=b==nb-1;c='F' if last else PROG[b%len(PROG)];root,ns=CH[c];sec=(b%len(PROG))
    if last:
        add(bass(root,2.5),t0,0,.55);[add(pl(m),t0+.03*i,-.3+.3*i,.35) for i,m in enumerate(ns+[77])];add(bell(77,2),t0,0,.25);add(K,t0,0,.5);continue
    for k in range(8):add(pl(ns[ARP[k]]+(12 if k in (2,5) else 0)),t0+k*bt/2,-.35 if k%2 else .25,.22)
    for k,d in [(0,1.5),(1.5,.5),(2,1),(3,.5),(3.5,.5)]:add(bass(root+(12 if k==3.5 else 0),d*bt),t0+k*bt,0,.5)
    for k in (0,2):add(K,t0+k*bt,0,.55)
    for k in (1,3):add(CL,t0+k*bt,.1,.18)
    for k in range(16):add(SH,t0+k*bt/4,.4,.05 if k%2 else .08)
    if b>=len(PROG)//2 or b//len(PROG)>0:
        for (q,m) in MEL.get(sec,[]):add(bell(m),t0+q*bt,-.1,.16)
mx=np.stack([L,R],1)[:int((DUR)*SR)];n=len(mx);fi=int(1.5*SR);fo=int(2.5*SR)
mx[:fi]*=np.linspace(0,1,fi)[:,None];mx[-fo:]*=np.linspace(1,0,fo)[:,None]
mx=mx/np.max(np.abs(mx))*.89
with wave.open(OUT,'wb') as w:w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((mx*32767).astype('<i2').tobytes())
print('끝',OUT,round(n/SR,1),'초')
