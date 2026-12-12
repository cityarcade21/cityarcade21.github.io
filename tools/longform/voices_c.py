# 롱폼 3화(c팀) 대사 소리: python voices_c.py tools/longform/ep3.json <kokoro모델폴더> <저장폴더>
# 목소리는 게임과 같다: 블랙레이 am_puck 5 : am_fenrir 5 속도 1.08, 네이비스 af_kore 0.92, 딥다크 af_nicole 0.9
import sys,json,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
J,M,O=sys.argv[1:4];k=Kokoro(M+'/kokoro-v1.0.onnx',M+'/voices-v1.0.bin')
V={'r':(.5*k.get_voice_style('am_puck')+.5*k.get_voice_style('am_fenrir'),1.08),'n':('af_kore',.92),'d':('af_nicole',.9)}
for i,x in enumerate(json.load(open(J))):
  if 'en' not in x: continue
  t=x['en'].replace('...','').replace('—',',')
  outs=[]
  for w in x['who']:
    v,sp=V[w];a,sr=k.create(t,voice=v,speed=sp,lang='en-us');outs.append(a)
  n=max(len(a) for a in outs);a=sum(np.pad(b,(0,n-len(b))) for b in outs)/ (1 if len(outs)==1 else 1.4)
  sf.write(f'{O}/{i:03d}.wav',a,sr)
print('ok')
