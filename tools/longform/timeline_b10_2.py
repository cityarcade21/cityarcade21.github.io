# 분식집 10분 2 시간표: python timeline_b10_2.py <대본.json> <wav폴더> <저장폴더>
# timeline_c.py와 같은 방식 + 줄마다 gap(앞에 쉬는 시간, 음수면 말 끊기), 장 제목 카드 2.4초, 효과음(종·딩·계산대·박수·분홍 자막 뿅)을 voice.wav에 섞음
import sys,json,subprocess,numpy as np,soundfile as sf
def feats(f):
  x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,dtype=np.float32);N=512;hop=16000/60;F=[];w=.5-.5*np.cos(2*np.pi*np.arange(N)/N);fr=np.arange(N//2)*16000/N
  ed=[150,500,900,1800,3200,7500];p=0.0
  while p<len(x):
    s=int(round(p))-N//2;seg=np.zeros(N,np.float32);a,b=max(0,s),min(len(x),s+N)
    if b>a:seg[a-s:b-s]=x[a:b]
    e=np.abs(np.fft.rfft(seg*w))[:N//2]**2;e[0]=0
    F.append([float('%.4g'%e[(fr>=ed[k])&(fr<ed[k+1])].sum()) for k in range(5)]);p+=hop
  return F
J,W,O=sys.argv[1:4];L=json.load(open(J));SR=24000
rng=np.random.default_rng(7)
def tone(fs,dur,dec,amps=None):
  t=np.arange(int(dur*SR))/SR;a=np.zeros_like(t)
  for i,f in enumerate(fs):a+=(amps[i] if amps else 1/(i+1))*np.sin(2*np.pi*f*t)*np.exp(-t*dec*(1+.4*i))
  a[:48]*=np.linspace(0,1,48);return a.astype(np.float32)
def at(parts,dur):
  o=np.zeros(int(dur*SR),np.float32)
  for t0,a in parts:
    s=int(t0*SR);n=min(len(a),len(o)-s);o[s:s+n]+=a[:n]
  return o
def noise(dur,dec,lo=900,hi=5000):
  n=int(dur*SR);x=rng.standard_normal(n);X=np.fft.rfft(x);f=np.fft.rfftfreq(n,1/SR);X[(f<lo)|(f>hi)]=0;t=np.arange(n)/SR
  return (np.fft.irfft(X,n)*np.exp(-t*dec)).astype(np.float32)
strike=lambda:tone([2093,3140,4710,6280],.7,7,[1,.6,.35,.2])
SFX={'bell':at([(0,strike()),(.13,strike()*.8),(.27,strike()*.9)],1.1)*.16,
     'ding':tone([1318.5,1975.5,2637],.9,5,[1,.5,.25])*.13,
     'reg':at([(0,noise(.06,60)*.6),(.07,tone([2217,3322],.7,6)),(.16,tone([2794,4186],.8,5))],1.1)*.14,
     'clap':at([(i*.34,noise(.11,38,700,3800)) for i in range(3)],1.0)*.5,
     'pop':(lambda t:(np.sin(2*np.pi*(520*t+900*t*t))*np.exp(-t*26)).astype(np.float32))(np.arange(int(.14*SR))/SR)*.08}
t=1.6;out=[];mix=np.zeros(SR*900,dtype=np.float32);prev=None;sec=0
def put(name,ts):
  a=SFX[name];s0=int(ts*SR);mix[s0:s0+len(a)]+=a
for i,x in enumerate(L):
  if 'sec' in x:
    sec=x['sec'];t+=2.4 if sec>1 else 0;out.append({**x,'t':round(t,3)});continue
  a,sr=sf.read(f'{W}/{i:03d}.wav',dtype='float32');d=len(a)/SR
  st=t+.28+x.get('gap',0)
  s0=int(st*SR);mix[s0:s0+len(a)]+=a*.9
  for f in x.get('fx',[]):
    nm,_,off=f.partition('@');off=float(off.split(':')[0]) if off else 0;nm,_,who=nm.partition(':')
    if nm in ('bell','ding','reg') or (nm=='clap' and who=='k'):put(nm,st+off)
  if x.get('cap'):put('pop',st+.15)
  e={**x,'t':round(st,3),'d':round(d,3),'F':feats(f'{W}/{i:03d}.wav')}
  out.append(e);prev=e;t=max(t,st+d)
end=t+2.6;mix=mix[:int(end*SR)]
sf.write(O+'/voice.wav',np.clip(mix,-1,1),SR)
json.dump({'end':round(end,2),'L':out},open(O+'/timeline.json','w'),ensure_ascii=False,indent=0)
print('길이',round(end,1),'초',[(e['sec'],e['t']) for e in out if 'sec' in e])
