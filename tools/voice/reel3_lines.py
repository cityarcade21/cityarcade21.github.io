# 릴스3(세리나·K) 대사 목소리 7개 만들기(kokoro-onnx). 준비는 jack_lines.py 머리말과 같음
# 실행: ./venv/bin/python reel3_lines.py 모델폴더 출력폴더
import sys,os
import soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro(sys.argv[1]+'/kokoro-v1.0.onnx',sys.argv[1]+'/voices-v1.0.bin')
L=[('ember1',"Were you just looking at my boobs? My boobs aren't small.",'af_sarah',1.0),('kay1',"I didn't look. What are you talking about?",'af_bella',1.05),
('ember2',"Wanna see?",'af_sarah',1.0),('kay2',"Oh my God! Don't! Put it back on, quick!",'af_bella',1.1),('ember3',"Your turn! Show me yours!",'af_sarah',1.1),('kay3',"No way!",'af_bella',1.1),
('kay4',"I'm gonna go fix my makeup real quick.",'af_bella',1.05)]   # K가 돌아서 가며(2026-12-13 사용자)
for n,t,v,s in L:
  a,sr=k.create(t,voice=v,speed=s,lang='en-us');sf.write(os.path.join(sys.argv[2],n+'.wav'),a,sr);print(n)
