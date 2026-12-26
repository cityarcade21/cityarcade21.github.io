# 하루 분식집 10분 1편 시간표: python timeline_b10_1.py tools/longform/ep_bunsik10_1.json <wav폴더> <저장폴더>
# timeline_c.py와 같은 결과(timeline.json·voice.wav)에 더한 것: 장 이름 화면(sec) 시간, gap(앞 쉼 더하기), cut(앞 줄을 끊고 들어옴), 효과음(sfx, 분홍 자막 '뽁'), 10분 넘는 길이
import sys,json,subprocess,numpy as np,soundfile as sf
SR=24000
def feats(f):
  x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,dtype=np.float32);N=512;hop=16000/60;F=[];w=.5-.5*np.cos(2*np.pi*np.arange(N)/N);fr=np.arange(N//2)*16000/N
  ed=[150,500,900,1800,3200,7500];p=0.0
  while p<len(x):
    s=int(round(p))-N//2;seg=np.zeros(N,np.float32);a,b=max(0,s),min(len(x),s+N)
    if b>a:seg[a-s:b-s]=x[a:b]
    e=np.abs(np.fft.rfft(seg*w))[:N//2]**2;e[0]=0
    F.append([float('%.4g'%e[(fr>=ed[k])&(fr<ed[k+1])].sum()) for k in range(5)]);p+=hop
  return F
# 효과음(직접 만든 소리)
def tone(f,d,dec=6,amp=1.0,h=(1,)):
  t=np.arange(int(d*SR))/SR;return amp*sum(np.sin(2*np.pi*f*(i+1)*t)*a for i,a in enumerate(h))*np.exp(-dec*t)
def at(buf,x,t):
  s=int(t*SR);n=min(len(x),len(buf)-s)
  if n>0 and s>=0:buf[s:s+n]+=x[:n].astype(np.float32)
def sfx(name):
  rs=np.random.RandomState(3);o=np.zeros(int(2.2*SR),np.float32)
  if name=='bell':at(o,tone(1568,.7,5,.2,(1,.4,.2)),0);at(o,tone(2093,.8,5,.2,(1,.4,.2)),.13);at(o,tone(1568,.6,6,.12,(1,.4)),.3)
  elif name=='pop':
    t=np.arange(int(.07*SR))/SR;at(o,.16*np.sin(2*np.pi*(420*t+3600*t*t))*np.exp(-25*t),0)
  elif name=='ding':at(o,tone(1760,.8,5,.2,(1,.3)),0);at(o,tone(2637,.7,6,.1),0)
  elif name=='kaching':
    at(o,.2*rs.randn(int(.03*SR))*np.exp(-np.arange(int(.03*SR))/SR*80),0);at(o,tone(1319,.5,7,.18,(1,.4)),.05);at(o,tone(1976,.9,5,.2,(1,.4)),.16)
  elif name=='boing':
    t=np.arange(int(.45*SR))/SR;f=220+380*np.sin(np.pi*t/.45)+30*np.sin(2*np.pi*14*t);at(o,.2*np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-3*t),0)
  elif name=='fail':
    for i,f in enumerate([311,294,277,196]):
      d=.22 if i<3 else .6;t=np.arange(int(d*SR))/SR;v=1+.02*np.sin(2*np.pi*6*t)*(i==3);at(o,.13*np.sign(np.sin(2*np.pi*f*v*t))*.5*np.exp(-2*t)+.13*np.sin(2*np.pi*f*v*t)*np.exp(-2*t),i*.24)
  elif name=='whoosh':
    n=int(.4*SR);x=rs.randn(n);x=np.convolve(x,np.ones(24)/24,'same');t=np.arange(n)/n;at(o,.5*x*np.sin(np.pi*t)**2,0)
  elif name=='tick':
    for i in range(4):at(o,.1*rs.randn(int(.012*SR))*np.exp(-np.arange(int(.012*SR))/SR*300),i*.5);at(o,tone(2400 if i%2 else 2000,.03,90,.07),i*.5)
  elif name=='drum':
    t=np.arange(int(.35*SR))/SR;at(o,.5*np.sin(2*np.pi*(95*t-60*t*t))*np.exp(-9*t),0)
  elif name=='jingle':
    for i,f in enumerate([523,659,784,1047]):at(o,tone(f,.6,6,.17,(1,.5,.15)),i*.11)
  elif name=='chop':
    for i in range(16):at(o,.16*rs.randn(int(.015*SR))*np.exp(-np.arange(int(.015*SR))/SR*220),i*.085);at(o,tone(700,.03,80,.08),i*.085)
  return o
J,W,O=sys.argv[1:4];L=json.load(open(J))
t=.5;out=[];mix=np.zeros(SR*800,dtype=np.float32);prev=None
for x in L:
  if 'sec' in x:
    if x['sec']>1:t+=.6
    d=3.6 if x['sec']==1 else 2.9
    out.append({'sec':x['sec'],'t':round(t,3),'d':d});at(mix,sfx('jingle'),t+.1);t+=d-.35;continue
  gap=.26+x.get('gap',0)
  if 'en' not in x:
    st=t+.1;d=x.get('dur',1.5);out.append({'n':x['n'],'t':round(st,3),'d':d});t=st+d
  else:
    a,sr=sf.read(f"{W}/{x['n']:03d}.wav",dtype='float32');d=len(a)/SR
    if x['en'].startswith('...'):gap+=.35
    st=t+gap-x.get('cut',0)-(.12 if 'cut' in x else 0)
    at(mix,a*.9*x.get('gain',1),st)
    e={'n':x['n'],'who':x['who'],'t':round(st,3),'d':round(d,3),'F':feats(f"{W}/{x['n']:03d}.wav")}
    out.append(e);t=max(t,st+d)
  if x.get('sfx'):at(mix,sfx(x['sfx']),st+x.get('sfxd',0))
  if x.get('cap'):at(mix,sfx('pop'),st+x.get('capd',.15))
end=t+2.2;mix=mix[:int(end*SR)]
sf.write(O+'/voice.wav',np.clip(mix,-1,1),SR)
json.dump({'end':round(end,2),'L':out},open(O+'/timeline.json','w'),ensure_ascii=False,indent=0)
secs=[e for e in out if 'sec' in e]
print('길이',round(end,1),'초 =',int(end//60),'분',round(end%60),'초 / 장 시작',[(e['sec'],e['t']) for e in secs])
