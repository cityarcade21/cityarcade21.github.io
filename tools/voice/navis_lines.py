# NAVIS 대사 목소리 만들기 (Kokoro-82M, 목소리 af_kore, 속도 0.92, 효과 없음. 2026-12-11 사용자 선택 A)
# 대사 원본은 docs/NAVIS_LINES.md 이다(게임에 연결되기 전). 이 스크립트가 거기서 읽어 상황_번호.wav 를 만든다(번호는 0부터, 잭과 같음)
# 준비·모델은 jack_lines.py 와 같다
# 실행: ./venv/bin/python navis_lines.py docs/NAVIS_LINES.md 모델폴더 출력폴더 [late_2 ...]
# 변환: for f in 출력폴더/*.wav; do ffmpeg -i $f -ac 1 -ar 24000 -b:a 40k sfx/navis/$(basename ${f%.wav}).mp3; done
import sys,re,json,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
import os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from frag import speak   # 자음 조각(Sh·W...wait) 바로 읽기, frag.py
md,M,O=sys.argv[1:4];ONLY=set(sys.argv[4:]);L={};key=None
for ln in open(md,encoding='utf-8'):
  m=re.match(r'^## .* (\w+) \(\d+\)',ln)
  if m: key=m.group(1);L[key]=[];continue
  m=re.match(r'^\d+\. (.*?)(?: \(.*\))?\s*$',ln)
  if m and key: L[key].append(m.group(1))
json.dump(L,open(O+'/navis_lines.json','w'),ensure_ascii=False,indent=0)
k=Kokoro(M+'/kokoro-v1.0.onnx',M+'/voices-v1.0.bin');n=0
for key,arr in L.items():
  for idx,t in enumerate(arr):
    name=f'{key}_{idx}'
    if ONLY and name not in ONLY: continue
    a,sr=speak(k,t,voice='af_kore',speed=0.92,lang='en-us')
    sf.write(f'{O}/{name}.wav',np.concatenate([a,np.zeros(int(sr*.1),dtype=a.dtype)]),sr);n+=1
print('made',n,{k_:len(v) for k_,v in L.items()})
