# 카지노 블랙잭 1점 차 대사(casino/index.html CLOSE) 목소리 만들기 (Kokoro-82M). 준비는 kay_lines.py 머리말과 같음
#  딜러 대사 dl·dw → 블랙잭 딜러 두 명(메이 mayparker, 미도리 midori — casino_special.py VX와 같은 목소리), 케이 대사 kw·kl → af_bella
# 실행: ./venv/bin/python casino_close.py casino/index.html 모델폴더 casino/voice  → casino/voice/<sv>/<slug>.mp3 (있는 파일은 건너뜀)
import sys,re,json,os,subprocess,soundfile as sf
from kokoro_onnx import Kokoro
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from frag import speak
html,M,O=sys.argv[1:4];src=open(html,encoding='utf-8').read()
i=src.index('const CLOSE=');j=src.index('};',i)+1
C=json.loads(subprocess.run(['node','-e',src[i:j+1]+';console.log(JSON.stringify(CLOSE))'],capture_output=True,text=True,check=True).stdout)
slug=lambda t:re.sub(r'^_|_$','',re.sub(r'[^a-z0-9]+','_',t.lower()))
k=Kokoro(M+'/kokoro-v1.0.onnx',M+'/voices-v1.0.bin');n=0
VX={'midori':('af_jessica',.9),'mayparker':(.5*k.get_voice_style('af_heart')+.5*k.get_voice_style('af_bella'),1.08),'af_bella':('af_bella',1.0)}
for v,L in (('midori',C['dl']+C['dw']),('mayparker',C['dl']+C['dw']),('af_bella',C['kw']+C['kl'])):
  os.makedirs(f'{O}/{v}',exist_ok=True);vv,sp=VX[v]
  for t in L:
    f=f'{O}/{v}/{slug(t)}.mp3'
    if os.path.exists(f):continue
    a,sr=speak(k,t,voice=vv,speed=sp,lang='en-us');w=f[:-4]+'.wav';sf.write(w,a,sr)
    subprocess.run(['ffmpeg','-loglevel','error','-y','-i',w,'-ac','1','-ar','24000','-b:a','40k',f],check=True);os.remove(w);n+=1
print('ok',n)
