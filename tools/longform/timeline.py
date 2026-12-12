# 대본(ep1.json)+대사 소리(wav)로 시간표·소리 만들기: python timeline.py tools/longform/ep1.json <wav폴더> <저장폴더>
# 결과: timeline.json(줄마다 시작·길이·화면), voice.wav(48kHz)
import sys,json,numpy as np,soundfile as sf
J,W,O=sys.argv[1:4];L=json.load(open(J));SR=24000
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
  # 입 모양(2026-12-12 롱폼2, 공용 tools/characters/mouth.js Mouth.track): 60분의 1초마다 다섯 띠 세기
  N=768;hop=SR//60;win=np.hanning(N);fq=np.fft.rfftfreq(N,1/SR);bd=[(fq>=lo)&(fq<hi) for lo,hi in ((150,500),(500,900),(900,1800),(1800,3200),(3200,7500))];ap=np.pad(a if a.ndim==1 else a.mean(1),(N//2,N))
  F=[[float(f'{(sp[m].sum()):.3g}') for m in bd] for sp in (np.abs(np.fft.rfft(ap[q:q+N]*win))**2 for q in range(0,len(a),hop))]
  e={'F':F,'env':[round(min(1,v/mx*1.3),2) for v in env],'n':x['n'],'who':x['who'],'en':x['en'],'ko':x['ko'],'act':x.get('act',''),'sim':x.get('sim',0),'t':round(st,3),'d':round(d,3)}
  out.append(e);prev=e;t=max(t,st+d)
end=t+2.0;mix=mix[:int(end*SR)]
sf.write(O+'/voice.wav',np.clip(mix,-1,1),SR)
json.dump({'end':round(end,2),'L':out},open(O+'/timeline.json','w'),ensure_ascii=False,indent=0)
print('길이',round(end,1),'초')
