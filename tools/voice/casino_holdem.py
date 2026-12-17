# 카지노 홀덤 목소리 만들기 (Kokoro-82M, Apache 2.0). 준비는 tools/voice/kay_lines.py 머리말과 같음
# 대사는 casino/index.html의 LNH(케이, af_bella)·GLH(손님)·HWORD(짧은 말)·LOBBY_LINES(로비 손님), 손님 목소리는 GUESTS의 v
# 실행: ./venv/bin/python casino_holdem.py casino/index.html 모델폴더 casino/voice   → <목소리>/<slug>.mp3 (ffmpeg 필요)
import sys,re,json,os,subprocess,soundfile as sf
from kokoro_onnx import Kokoro
import os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from frag import speak   # 자음 조각(Sh·W...wait) 바로 읽기, frag.py
html,M,O=sys.argv[1:4];src=open(html,encoding='utf-8').read()
def obj(name):
  i=src.index('const '+name+'={');j=src.index('};',i);return {m.group(1):m.group(2) for m in re.finditer(r'(\w+):(\[[^\]]*\]|"[^"]*")',src[i:j])}
lines=lambda d:[t for v in d.values() for t in (json.loads(v) if v.startswith('[') else [json.loads(v)])]
W=lines(obj('HWORD'));K=W+lines(obj('LNH'));G=W+lines(obj('GLH'))
i=src.index('const LOBBY_LINES=');G+=json.loads(src[src.index('[',i):src.index('];',i)+1])   # 로비 손님 말풍선(2026-12-07, 가끔 소리로)
slug=lambda t:re.sub(r'^_|_$','',re.sub(r'[^a-z0-9]+','_',t.lower()))
k=Kokoro(M+'/kokoro-v1.0.onnx',M+'/voices-v1.0.bin')
jobs=[('af_bella',K)]+[(v,G) for v in re.findall(r"v:'([ab][fm]_\w+)'",src)]
for v,L in jobs:
  os.makedirs(f'{O}/{v}',exist_ok=True)
  for t in dict.fromkeys(L):
    f=f'{O}/{v}/{slug(t)}.mp3'
    if os.path.exists(f):continue
    a,sr=speak(k,t,voice=v,speed=1.0,lang='en-gb' if v[0]=='b' else 'en-us');w=f[:-4]+'.wav';sf.write(w,a,sr)
    subprocess.run(['ffmpeg','-loglevel','error','-y','-i',w,'-ac','1','-ar','24000','-b:a','40k',f],check=True);os.remove(w)
print('ok')
