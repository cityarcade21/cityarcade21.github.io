# 케이 릴스 목소리(2026-12-19): 장면 표(json)의 say를 줄마다 Kokoro af_bella 속도 1.05로 읽어 wav 하나씩 + 길이 표(dur.json)
# 준비는 tools/voice/kay_lines.py 머리말과 같음. 실행: <venv>/bin/python voice.py <장면.json> <모델폴더> <출력폴더>
import sys,os,json,numpy as np,soundfile as sf
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','voice'));from frag import speak
from kokoro_onnx import Kokoro
F,M,O=sys.argv[1:4];os.makedirs(O,exist_ok=True);k=Kokoro(M+'/kokoro-v1.0.onnx',M+'/voices-v1.0.bin');D=[]
for i,s in enumerate(json.load(open(F))):
  a,sr=speak(k,s['say'],voice='af_bella',speed=1.05,lang='en-us');sf.write(f'{O}/{i:02d}.wav',a,sr);D.append(round(len(a)/sr,3))
json.dump(D,open(O+'/dur.json','w'));print('합계',round(sum(D),1),'초',D)
