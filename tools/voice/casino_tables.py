# 카지노 블랙잭·바카라 손님·케이 목소리와 세 테이블 딜러 한마디 만들기 (Kokoro-82M, Apache 2.0, 2026-12-09). 준비는 kay_lines.py 머리말과 같음
# 대사: casino/index.html의 GL·GLB(손님, GUESTS의 v), CK·LN·LNB(케이 af_bella, CK는 세 게임 공통), DLN_BJ·DLN_BAC·DLN_HOLD(딜러, DV)
# 실행: ./venv/bin/python casino_tables.py casino/index.html 모델폴더 casino/voice   → <목소리>/<slug>.mp3 (있는 파일은 건너뜀, ffmpeg 필요)
import sys,re,json,os,subprocess,soundfile as sf
from kokoro_onnx import Kokoro
import os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from frag import speak   # 자음 조각(Sh·W...wait) 바로 읽기, frag.py
html,M,O=sys.argv[1:4];src=open(html,encoding='utf-8').read()
def obj(name):
  i=src.index('const '+name+'={');j=src.index('};',i);return [t for m in re.finditer(r'(\w+):(\[[^\]]*\])',src[i:j]) for t in json.loads(m.group(2))]
i=src.index('const DV={');DV=dict(re.findall(r"(\w+):[^,]*?'(\w+)'",src[i:src.index('}',i)]))   # 2026-12-15부터 DV가 CAST?…:'기본' 꼴이라 기본 목소리를 읽음
slug=lambda t:re.sub(r'^_|_$','',re.sub(r'[^a-z0-9]+','_',t.lower()))
G=obj('GL')+obj('GLB')
jobs=[('af_bella',obj('CK')+obj('LN')+obj('LNB')),(DV['bj'],obj('DLN_BJ')),(DV['bac'],obj('DLN_BAC')),(DV['hold'],obj('DLN_HOLD'))]+[(v,G) for v in re.findall(r"v:'([ab][fm]_\w+)'",src[src.index('const GUESTS='):src.index('];',src.index('const GUESTS='))])]   # 손님 목소리만(GUESTS). 2026-12-19: 전체에서 찾으면 딜러·바텐더 목소리로도 손님 대사를 만들어 쓰지 않는 파일이 생겼음
k=Kokoro(M+'/kokoro-v1.0.onnx',M+'/voices-v1.0.bin');n=0
for v,L in jobs:
  os.makedirs(f'{O}/{v}',exist_ok=True)
  for t in dict.fromkeys(L):
    f=f'{O}/{v}/{slug(t)}.mp3'
    if os.path.exists(f):continue
    a,sr=speak(k,t,voice=v,speed=1.0,lang='en-gb' if v[0]=='b' else 'en-us');w=f[:-4]+'.wav';sf.write(w,a,sr)
    subprocess.run(['ffmpeg','-loglevel','error','-y','-i',w,'-ac','1','-ar','24000','-b:a','40k',f],check=True);os.remove(w);n+=1
print('ok',n)
