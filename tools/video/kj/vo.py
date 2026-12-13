import numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro('km/kokoro-v1.0.onnx','km/voices-v1.0.bin')
V={'kay':('af_bella',1.05),'jack':('am_onyx',1.0)}
# 대본 C 차 수리 핑계(케이잭2 사용자 선택)
L=[('kay',"So. When's my car ready?"),('jack',"Honestly? It was ready Tuesday."),('kay',"It's Saturday."),('jack',"I'm a slow mechanic."),
   ('kay',"You're a terrible liar."),('jack',"And you keep coming back to check."),('kay',"...Shut up. Night, Jack."),('jack',"Night, K.")]
import glob,os
for f in glob.glob('vo/*.wav'):os.remove(f)
for i,(w,t) in enumerate(L):
  a,sr=k.create(t,voice=V[w][0],speed=V[w][1],lang='en-us');sf.write(f'vo/{i}_{w}.wav',a,sr);print(i,w,round(len(a)/sr,2))
