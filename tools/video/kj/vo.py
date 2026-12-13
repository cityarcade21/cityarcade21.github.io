import numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro('km/kokoro-v1.0.onnx','km/voices-v1.0.bin')
V={'kay':('af_bella',1.05),'jack':('am_onyx',1.0)}
L=[('jack',"Ramen tomorrow? My treat."),('kay',"Last time your ramen set off the smoke alarm."),('jack',"That's a feature. Built-in timer."),
   ('kay',"Fine. But I'm bringing real coffee."),('jack',"Your coffee is basically motor oil."),('kay',"And you'd still drink it."),('jack',"Yeah... I would."),('kay',"Night, Jack."),('jack',"Night, K.")]
for i,(w,t) in enumerate(L):
  a,sr=k.create(t,voice=V[w][0],speed=V[w][1],lang='en-us');sf.write(f'vo/{i}_{w}.wav',a,sr);print(i,w,round(len(a)/sr,2))
