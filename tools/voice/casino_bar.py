# 카지노 음료바 목소리(2026-12-06 사용자 선택: MIA af_nova(후보 7번), Kay af_bella, 바 손님은 GUESTS의 v)
# 대사는 casino/index.html의 DRINKS·BAR_HI·TOPICS·BARG와 아래 BAR_EXTRA. node로 그 구역을 읽어 JSON으로 받는다
# 준비는 tools/voice/kay_lines.py 머리말과 같음. 실행: ./venv/bin/python casino_bar.py casino/index.html 모델폴더 casino/voice  (있는 파일은 건너뜀)
import sys,re,json,os,subprocess,soundfile as sf
from kokoro_onnx import Kokoro
import os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from frag import speak   # 자음 조각(Sh·W...wait) 바로 읽기, frag.py
html,M,O=sys.argv[1:4];src=open(html,encoding='utf-8').read()
i=src.index('const DRINKS=[');j=src.index('let barTop=')
js='const CAST={};'+src[i:j]+'console.log(JSON.stringify({DRINKS,BAR_HI,TOPICS,BARG,BAR_EXTRA}))'
d=json.loads(subprocess.run(['node','-e',js],capture_output=True,text=True,check=True).stdout)
MIA=[x['s'] for x in d['DRINKS']]+d['BAR_HI']+[t[1] for t in d['TOPICS']]+d['BAR_EXTRA']['mia']
KAY=[x['k'] for x in d['DRINKS']]+[t[0] for t in d['TOPICS']]+d['BAR_EXTRA']['kay']
G=d['BARG']+d['BAR_EXTRA']['guest']
slug=lambda t:re.sub(r'^_|_$','',re.sub(r'[^a-z0-9]+','_',t.lower()))
k=Kokoro(M+'/kokoro-v1.0.onnx',M+'/voices-v1.0.bin')
jobs=[('af_nova',MIA),('af_bella',KAY)]+[(v,G) for v in re.findall(r"v:'([ab][fm]_\w+)'",src)]
for v,L in jobs:
  os.makedirs(f'{O}/{v}',exist_ok=True)
  for t in dict.fromkeys(L):
    f=f'{O}/{v}/{slug(t)}.mp3'
    if os.path.exists(f):continue
    a,sr=speak(k,t,voice=v,speed=1.0,lang='en-gb' if v[0]=='b' else 'en-us');w=f[:-4]+'.wav';sf.write(w,a,sr)
    subprocess.run(['ffmpeg','-loglevel','error','-y','-i',w,'-ac','1','-ar','24000','-b:a','40k',f],check=True);os.remove(w)
print('ok')
