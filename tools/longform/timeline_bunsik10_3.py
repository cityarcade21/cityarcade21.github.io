# '하루 분식집' 10분 3편 시간표: python timeline_bunsik10_3.py tools/longform/ep_bunsik10_3.json <wav폴더> <저장폴더>
# timeline_c.py와 같고 다른 점: 10분 넘는 길이, 장 제목 뒤 쉬는 시간(첫 장 2.2초·다음 장 2.8초), 행동 줄도 who '-'로 남김, 줄마다 gap(초)을 줄 수 있음
# 결과: timeline.json(줄마다 시작·길이·화면), voice.wav(48kHz)
import sys,json,subprocess,numpy as np,soundfile as sf
# 입 모양용 소리 분석(4화, 공용 입 모듈 tools/characters/mouth.js의 Mouth.track과 같은 입력): 60분의 1초마다 다섯 띠(150~500, 500~900, 900~1800, 1800~3200, 3200~7500Hz) 세기, 16kHz·512점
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
t=1.2;out=[];mix=np.zeros(SR*900,dtype=np.float32);prev=None;sec=0
for i,x in enumerate(L):
  if 'sec' in x: sec=x['sec'];t+=0.9 if sec>1 else 0;out.append({'sec':sec,'title':x['title'],'t':round(t,3)});t+=2.8 if sec>1 else 2.2;continue
  if 'en' not in x:  # 행동만(가위바위보)
    d=x.get('dur',2.6);t+=.25;out.append({'n':x['n'],'who':'-','act':x['act'],'t':round(t,3),'d':d});t+=d;continue
  a,sr=sf.read(f'{W}/{i:03d}.wav',dtype='float32');d=len(a)/SR
  if x.get('sim') and prev and prev.get('sim'): st=prev['t']+.12
  else:
    gap=x.get('gap',.28)
    if '한참' in x.get('act',''): gap=1.6
    if '동시에' in x.get('act','') and len(x['who'])>1: gap=.12
    if x['en'].startswith('...'): gap+=.4
    st=t+gap
  s0=int(st*SR);mix[s0:s0+len(a)]+=a*(.45 if x.get('sim') else .9)   # 4화: 아홉이 동시에 말할 때 소리가 깨지지 않게 줄임
  fr=int(SR/30);env=[float(np.sqrt(np.mean(a[i:i+fr]**2))) for i in range(0,len(a),fr)];mx=max(env) or 1
  e={'env':[round(min(1,v/mx*1.3),2) for v in env],'n':x['n'],'who':x['who'],'en':x['en'],'ko':x['ko'],'act':x.get('act',''),'sim':x.get('sim',0),'t':round(st,3),'d':round(d,3),'F':feats(f'{W}/{i:03d}.wav')}
  out.append(e);prev=e;t=max(t,st+d)
end=t+2.0;mix=mix[:int(end*SR)]
sf.write(O+'/voice.wav',np.clip(mix,-1,1),SR)
json.dump({'end':round(end,2),'L':out},open(O+'/timeline.json','w'),ensure_ascii=False,indent=0)
print('길이',round(end,1),'초')
