# 카지노 소매치기·치한 목소리 (Kokoro-82M). 대사·목소리는 casino/crime.js의 CRL·CRV, 손님 목소리는 casino/index.html GUESTS의 v
# 실행: ./venv/bin/python casino_crime.py casino 모델폴더 casino/voice   (준비는 kay_lines.py 머리말과 같음, ffmpeg 필요)
import sys,re,json,os,subprocess,soundfile as sf
from kokoro_onnx import Kokoro
import os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from frag import speak   # 자음 조각(Sh·W...wait) 바로 읽기, frag.py
D,M,O=sys.argv[1:4];js=open(D+'/crime.js',encoding='utf-8').read();html=open(D+'/index.html',encoding='utf-8').read()
i=js.index('const CRL={');L={m.group(1):json.loads(m.group(2)) for m in re.finditer(r'(\w+):(\[[^\]]*\])',js[i:js.index('};',i)])}
i=js.index('const CRV={');V=dict(re.findall(r"(\w+):'(\w+)'",js[i:js.index('};',i)]))
G=re.findall(r"v:'([ab][fm]_\w+)'",html)
jobs=[(V['creep'],L['creep']+L['creepGo']),(V['guard'],L['guard']),('af_bella',L['kayHey']+L['gone'])]+[(v,L['robbed']+L['harassed']+L['thanks']+L['praise']) for v in G]
slug=lambda t:re.sub(r'^_|_$','',re.sub(r'[^a-z0-9]+','_',t.lower()))
k=Kokoro(M+'/kokoro-v1.0.onnx',M+'/voices-v1.0.bin')
for v,T in jobs:
  os.makedirs(f'{O}/{v}',exist_ok=True)
  for t in dict.fromkeys(T):
    f=f'{O}/{v}/{slug(t)}.mp3'
    if os.path.exists(f):continue
    a,sr=speak(k,t,voice=v,speed=1.0,lang='en-gb' if v[0]=='b' else 'en-us');w=f[:-4]+'.wav';sf.write(w,a,sr)
    subprocess.run(['ffmpeg','-loglevel','error','-y','-i',w,'-ac','1','-ar','24000','-b:a','40k',f],check=True);os.remove(w)
print('ok')
