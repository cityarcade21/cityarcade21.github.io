# 대본(ep1.json)+대사 소리(wav)로 시간표·소리 만들기: python timeline.py tools/longform/ep1.json <wav폴더> <저장폴더>
# 결과: timeline.json(줄마다 시작·길이·화면), voice.wav(48kHz)
import sys,json,numpy as np,soundfile as sf
J,W,O=sys.argv[1:4];L=json.load(open(J));SR=24000
def bands(a,sr):   # tools/characters/mouth_talk.js feats()와 같은 다섯 띠(Mouth.track 입력)
  SRb=16000;x=np.interp(np.arange(0,len(a)/sr,1/SRb),np.arange(len(a))/sr,a).astype(np.float64);N=512;hop=SRb/60;w=.5-.5*np.cos(2*np.pi*np.arange(N)/N)
  f=np.fft.rfftfreq(N,1/SRb);ed=[150,500,900,1800,3200,7500];out=[];p=0.0
  while p<len(x):
    s0=int(round(p))-N//2;seg=np.zeros(N);lo=max(0,s0);hi=min(len(x),s0+N)
    if hi>lo: seg[lo-s0:hi-s0]=x[lo:hi]
    e=np.abs(np.fft.rfft(seg*w))**2;out.append([float(e[(f>=ed[i])&(f<ed[i+1])&(np.arange(len(f))>0)].sum()) for i in range(5)]);p+=hop
  return out
t=1.2;out=[];mix=np.zeros(SR*600,dtype=np.float32);prev=None;sec=0
for i,x in enumerate(L):
  if 'sec' in x: sec=x['sec'];t+=0.6 if sec>1 else 0;out.append({'sec':sec,'title':x['title'],'t':t});continue
  if 'en' not in x:  # 행동만(가위바위보)
    d=4.4 if '엉덩이' in x['act'] else 2.6;out.append({'n':x['n'],'act':x['act'],'t':t,'d':d});t+=d;continue
  a,sr=sf.read(f'{W}/{i:03d}.wav',dtype='float32');d=len(a)/SR
  if x.get('sim') and prev and prev.get('sim'): st=prev['t']+.12
  else:
    gap=.28
    if '한참' in x.get('act',''): gap=1.6
    if '동시에' in x.get('act','') and len(x['who'])>1: gap=.12
    if x['en'].startswith('...'): gap+=.4
    st=t+gap
  s0=int(st*SR);mix[s0:s0+len(a)]+=a*.9
  fr=int(SR/30);env=[float(np.sqrt(np.mean(a[i:i+fr]**2))) for i in range(0,len(a),fr)];mx=max(env) or 1
  e={'F':[[float('%.4g'%v) for v in b] for b in bands(a,SR)],'env':[round(min(1,v/mx*1.3),2) for v in env],'n':x['n'],'who':x['who'],'en':x['en'],'ko':x['ko'],'act':x.get('act',''),'sim':x.get('sim',0),'t':round(st,3),'d':round(d,3)}
  out.append(e);prev=e;t=max(t,st+d)
end=t+2.0;mix=mix[:int(end*SR)]
sf.write(O+'/voice.wav',np.clip(mix,-1,1),SR)
json.dump({'end':round(end,2),'L':out},open(O+'/timeline.json','w'),ensure_ascii=False,indent=0)
print('길이',round(end,1),'초')
