# 카지노 블랙잭 1점 차 대사(casino/index.html CLOSE) 목소리 만들기 (Kokoro-82M). 준비는 kay_lines.py 머리말과 같음
#  딜러 대사 dl·dw → 블랙잭 딜러(미도리·미진·로라, 예전 딜러 메이 — casino_special.py VX와 같은 목소리), 케이 대사 kw·kl → af_bella
# 실행: ./venv/bin/python casino_close.py casino/index.html 모델폴더 casino/voice  → casino/voice/<sv>/<slug>.mp3 (있는 파일은 건너뜀)
import sys,re,json,os,subprocess,soundfile as sf
from kokoro_onnx import Kokoro
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from frag import speak
html,M,O=sys.argv[1:4];src=open(html,encoding='utf-8').read()
i=src.index('const CLOSE=');j=src.index('};',i)+1
C=json.loads(subprocess.run(['node','-e',src[i:j+1]+';console.log(JSON.stringify(CLOSE))'],capture_output=True,text=True,check=True).stdout)
slug=lambda t:re.sub(r'^_|_$','',re.sub(r'[^a-z0-9]+','_',t.lower()))
k=Kokoro(M+'/kokoro-v1.0.onnx',M+'/voices-v1.0.bin');n=0
VX={'midori':('af_jessica',.9),'mayparker':(.5*k.get_voice_style('af_heart')+.5*k.get_voice_style('af_bella'),1.08),'af_bella':('af_bella',1.0),
 'mijin':(.5*k.get_voice_style('af_nova')+.5*k.get_voice_style('af_aoede'),1.05),'laura':(.5*k.get_voice_style('af_heart')+.5*k.get_voice_style('af_nicole'),.9)}   # 2026-12-29 블랙잭 딜러에 미진·로라
# 미도리(af_jessica)가 다르게 읽은 줄은 소리만 바꿔 읽힘(음성 인식으로 확인, 2026-12-24). 'mine.'은 인식기가 'mines'로 적지만 여러 번 바꿔도 같아 그대로 둠
SAYAS={'midori':{'You beat me by a hair, Kay.':'You beat me by a hair. Kay.','By one? Really?':'By one. Really?'}}
for v,L in (('midori',C['dl']+C['dw']),('mayparker',C['dl']+C['dw']),('mijin',C['dl']+C['dw']),('laura',C['dl']+C['dw']),('af_bella',C['kw']+C['kl'])):
  os.makedirs(f'{O}/{v}',exist_ok=True);vv,sp=VX[v]
  for t in L:
    f=f'{O}/{v}/{slug(t)}.mp3'
    if os.path.exists(f):continue
    a,sr=speak(k,SAYAS.get(v,{}).get(t,t),voice=vv,speed=sp,lang='en-us');w=f[:-4]+'.wav';sf.write(w,a,sr)
    subprocess.run(['ffmpeg','-loglevel','error','-y','-i',w,'-ac','1','-ar','24000','-b:a','40k',f],check=True);os.remove(w);n+=1
print('ok',n)
