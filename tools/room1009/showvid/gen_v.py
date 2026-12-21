import sys,os,subprocess,json,numpy as np,soundfile as sf
sys.path.insert(0,'/home/user/cityarcade21.github.io/tools/voice');from frag import speak
from kokoro_onnx import Kokoro
import os;M=os.environ.get('KOKORO','kk');k=Kokoro(M+'/kokoro-v1.0.onnx',M+'/voices-v1.0.bin')
L=json.load(open(sys.argv[1]))
mix=lambda a,b:np.add(k.get_voice_style(a)*.5,k.get_voice_style(b)*.5)
V={'kay':('af_bella',1.05),'midori':('af_jessica',.9),'mayparker':(mix('af_heart','af_bella'),1.08)}
for c in L:
  v,sp=V[c['char']];a,sr=speak(k,c.get('sayas',c['line']),voice=v,speed=sp,lang='en-us');w='v/'+c['id']+'.wav';sf.write(w,a,sr)
  subprocess.run(['ffmpeg','-loglevel','error','-y','-i',w,'-b:a','64k',w[:-4]+'.mp3'],check=True);print(c['id'],round(len(a)/sr,2))
