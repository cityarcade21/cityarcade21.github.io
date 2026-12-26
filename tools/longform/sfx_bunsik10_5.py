# 분식집 10분 5 효과음·배경음: python sfx_bunsik10_5.py tools/longform/ep_bunsik10_5.json <tl폴더>/timeline.json <저장.wav>
# 전부 숫자로 만든 소리(받아 온 음원 없음): 잔잔한 밤 배경음, 문 종, 마법 소리, 간판 켜짐·꺼짐, 전등 지직, 밥솥 노래, 장 카드 시계 종
import sys,json,numpy as np,soundfile as sf
J,TL,O=sys.argv[1:4];SR=24000;S=json.load(open(J));T=json.load(open(TL));SM={x['n']:x for x in S if 'n' in x}
N=int(T['end']*SR)+SR;mix=np.zeros(N,np.float32);rng=np.random.default_rng(5)
def put(t,a,g=1.0):
    i=int(t*SR);a=a[:max(0,N-i)];mix[i:i+len(a)]+=a*g
def tone(f,d,dec=4.0,h=(1,.3,.1),att=.005):
    t=np.arange(int(d*SR))/SR;a=sum(w*np.sin(2*np.pi*f*(k+1)*t) for k,w in enumerate(h));return (a*np.exp(-dec*t)*np.minimum(1,t/att)).astype(np.float32)
note=lambda m:440*2**((m-69)/12)
# 배경음: 느린 화음 네 개가 도는 전기 피아노 느낌 + 낮은 음
bpm=66;beat=60/bpm;CH=[[53,57,60,64],[52,55,59,62],[50,53,57,60],[48,52,55,59]];t=0;k=0
while t<T['end']:
    c=CH[k%4]
    for j,m in enumerate(c):put(t+j*.03,tone(note(m),beat*4,.9,(1,.25,.06),.02),.05)
    put(t,tone(note(c[0]-12),beat*4,1.2,(1,.15),.02),.07)
    for b2 in (1,2,2.5,3):put(t+b2*beat,tone(note(c[(int(b2*2)+k)%4]+12),beat*1.5,3.5,(1,.2),.01),.03)
    t+=beat*4;k+=1
bell=lambda:np.concatenate([tone(note(88),.35,7,(1,.4,.2)),tone(note(84),.9,4,(1,.4,.2))])
def magic():
    a=np.zeros(int(1.1*SR),np.float32)
    for j,m in enumerate([72,76,79,84,88,91]):
        x=tone(note(m),.5,8,(1,.5,.25));i=int(j*.09*SR);a[i:i+len(x)]+=x[:len(a)-i]
    return a
def ding():return tone(note(96),1.2,3.5,(1,.5,.3))+tone(note(91),1.2,3.5,(1,.3))
def womp():
    t=np.arange(int(.7*SR))/SR;f=220*np.exp(-1.6*t);return (np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))*.35*np.exp(-2.5*t)).astype(np.float32)
def buzz(d):
    t=np.arange(int(d*SR))/SR;g=(rng.random(int(d*14)+1)<.5).repeat(SR//14+1)[:len(t)];return (np.sign(np.sin(2*np.pi*100*t))*.5*g*np.minimum(1,(d-t)/.1)).astype(np.float32)
def song(d):   # 밥솥 노래(이 영상용으로 지은 가락)
    mel=[76,79,81,79,76,72,74,76,79,76,74,72,76,79,84,81];a=np.zeros(int(d*SR),np.float32);i=0;t=0
    while t<d-.3:
        x=tone(note(mel[i%16]),.26,6,(1,.6,.35,.2));p=int(t*SR);a[p:p+len(x)]+=x[:len(a)-p];t+=.22;i+=1
    return a*np.minimum(1,(d-np.arange(len(a))/SR)/.4)
prev=None;sing0=None;sing1=None;sg='0000'
for e in T['L']:
    if 'sec' in e:continue
    x=SM.get(e['n'],{})
    if x.get('act')=='card':
        for j in range(2):put(e['t']+.25+j*.5,tone(1800,.06,40,(1,.5)),.25)
        put(e['t']+1.3,tone(note(81),1.6,2.2,(1,.4,.2)),.18)
    if x.get('cam')=='door' and prev!='door':put(e['t']-.15,bell(),.22)
    if x.get('ps','').find('s:cast')>=0:put(e['t']+e['d']-.1,magic(),.2)
    if 'sign' in x:
        put(e['t']-.05,womp() if x['sign']=='0000' else ding(),.2 if x['sign']!='1111' else .3)
        if x['sign']=='1111':put(e['t']+.25,magic(),.2)
    if x.get('fx')=='flicker':put(e['t'],buzz(min(e['d'],1.6)),.07)
    if x.get('fx')=='sing':
        if sing0 is None:sing0=e['t']
        sing1=e['t']+e['d']
    if x.get('fx')=='dawn' and x.get('act')=='beat':
        for j,m in enumerate([60,64,67,72,76]):put(e['t']+j*.45,tone(note(m),2.5,1.2,(1,.3,.1),.05),.12)
    prev=x.get('cam')
if sing0 is not None:put(sing0,song(sing1-sing0+.6),.16)
end=int(T['end']*SR);mix=mix[:end];mix[-SR*2:]*=np.linspace(1,0,SR*2)
sf.write(O,np.clip(mix,-1,1),SR);print('효과음 길이',round(end/SR,1))
