# 분식집 10분 2 목소리: python voices_b10_2.py <대본.json> <kokoro모델폴더> <저장폴더>  (voices.py와 같은 목소리. 'say'가 있으면 그것을 읽고, 한국 음식 이름은 소리 나는 대로 바꿔 읽음)
import sys,json,re,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
J,M,O=sys.argv[1:4];k=Kokoro(M+'/kokoro-v1.0.onnx',M+'/voices-v1.0.bin')
V={'k':('af_bella',1.05),'s':('af_sarah',1.0),'b':(.5*k.get_voice_style('bf_isabella')+.5*k.get_voice_style('af_nicole'),.88),
   'p':('af_jessica',1.1),'r':(.5*k.get_voice_style('am_puck')+.5*k.get_voice_style('am_fenrir'),1.08),'d':('af_nicole',.9)}
SUB=[('tteokbokki','tokbokki'),('Tteokbokki','Tokbokki')]   # kokoro가 'tteokbokki'를 '티디악보키'로 읽음 → 'tokbokki'(탁보키)
ONLY=set(sys.argv[4].split(',')) if len(sys.argv)>4 else None
for i,x in enumerate(json.load(open(J))):
  if 'en' not in x: continue
  if ONLY and str(x['n']) not in ONLY: continue
  t=x.get('say',x['en']).replace('...','').replace('—',',')
  for a,b in SUB:t=t.replace(a,b)
  v,sp=V[x['who']];a,sr=k.create(t,voice=v,speed=sp,lang='en-us')
  sf.write(f'{O}/{i:03d}.wav',a,sr)
print('ok')
