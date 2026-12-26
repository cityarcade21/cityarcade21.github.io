# 롱폼 대사 소리: python voices.py tools/longform/ep1.json <kokoro모델폴더> <저장폴더>  (대본에 say가 있으면 그 글로 소리를 냄: 떡볶이 발음)
# 목소리는 게임과 같다: 케이 af_bella 1.05, 세리나 af_sarah 1.0, 베스 bf_isabella 5 : af_nicole 5, 0.88
import sys,json,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
J,M,O=sys.argv[1:4];k=Kokoro(M+'/kokoro-v1.0.onnx',M+'/voices-v1.0.bin')
V={'k':('af_bella',1.05),'s':('af_sarah',1.0),'b':(.5*k.get_voice_style('bf_isabella')+.5*k.get_voice_style('af_nicole'),.88),
   'j':('am_onyx',1.0),'o':('bm_george',.86),'p':('af_jessica',1.1),   # 2화: 잭·오크·픽시(게임과 같음)
   'r':(.5*k.get_voice_style('am_puck')+.5*k.get_voice_style('am_fenrir'),1.08),'n':('af_kore',.92),'d':('af_nicole',.9)}   # 4화: 블랙레이·네이비스·딥다크(3화 voices_c.py와 같음)
for i,x in enumerate(json.load(open(J))):
  if 'en' not in x: continue
  t=x.get('say',x['en']).replace('...','').replace('—',',')
  outs=[]
  for w in x['who']:
    v,sp=V[w];a,sr=k.create(t,voice=v,speed=sp,lang='en-us');outs.append(a)
  n=max(len(a) for a in outs);a=sum(np.pad(b,(0,n-len(b))) for b in outs)/ (1 if len(outs)==1 else 1.4)
  sf.write(f'{O}/{i:03d}.wav',a,sr)
print('ok')
