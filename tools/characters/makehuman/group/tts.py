import json,sys,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro('kokoro-v1.0.onnx','voices-v1.0.bin')
V={'jack':('am_michael',0.95),'pix':('af_sky',1.05),'vo':('bf_emma',0.78),'kw':('af_bella',0.8),'kay':('af_bella',0.95),'dd':('af_nicole',0.9),'se':('af_sarah',1.0),'bess':(None,0.88)}
bess=0.5*k.get_voice_style('bf_isabella')+0.5*k.get_voice_style('af_nicole')
L=json.load(open('lines.json'))
for n,(who,lang,txt) in enumerate(L):
  w=who.split('_')[-1]; v,sp=V[w]; st=bess if w=='bess' else v
  a,sr=k.create(txt,voice=st,speed=sp,lang=lang)
  sf.write(f'l{n:02d}_{who}.wav',a,sr); print(n,who,lang,round(len(a)/sr,2))
