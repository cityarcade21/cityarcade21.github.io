# 롱폼 3화(c팀) 시간표: python timeline_c.py tools/longform/ep3.json <wav폴더> <저장폴더> (timeline.py와 같고, 행동 줄 길이는 대본의 dur)
# 결과: timeline.json(줄마다 시작·길이·화면), voice.wav(48kHz)
import sys,json,numpy as np,soundfile as sf
J,W,O=sys.argv[1:4];L=json.load(open(J));SR=24000
t=1.2;out=[];mix=np.zeros(SR*600,dtype=np.float32);prev=None;sec=0
for i,x in enumerate(L):
  if 'sec' in x: sec=x['sec'];t+=0.6 if sec>1 else 0;out.append({'sec':sec,'title':x['title'],'t':t});continue
  if 'en' not in x:  # 행동만(가위바위보)
    d=x.get('dur',2.6);out.append({'n':x['n'],'act':x['act'],'t':t,'d':d});t+=d;continue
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
  N=768;hop=SR//60;ap=np.pad(a,(N//2,N));fq=np.fft.rfftfreq(N,1/SR);bd=[(150,500),(500,900),(900,1800),(1800,3200),(3200,7500)];F=[]   # 입 모양용 다섯 띠(60fps, tools/characters/mouth.js Mouth.track)
  for p0 in range(0,len(a),hop):
    sp=np.abs(np.fft.rfft(ap[p0:p0+N]*np.hanning(N)))**2;F.append([float('%.4g'%sp[(fq>=lo)&(fq<hi)].sum()) for lo,hi in bd])
  e={'env':[round(min(1,v/mx*1.3),2) for v in env],'n':x['n'],'who':x['who'],'en':x['en'],'ko':x['ko'],'act':x.get('act',''),'sim':x.get('sim',0),'t':round(st,3),'d':round(d,3),'F':F}
  out.append(e);prev=e;t=max(t,st+d)
end=t+2.0;mix=mix[:int(end*SR)]
sf.write(O+'/voice.wav',np.clip(mix,-1,1),SR)
json.dump({'end':round(end,2),'L':out},open(O+'/timeline.json','w'),ensure_ascii=False,indent=0)
print('길이',round(end,1),'초')
