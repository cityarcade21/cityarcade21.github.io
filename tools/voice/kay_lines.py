# 케이 대사 목소리 만들기 (Kokoro-82M, Apache 2.0, 목소리 af_bella, 사용자 선택)
# 대사 원본은 index.html의 LINES 하나뿐이다. 이 스크립트가 거기서 읽어 상황_번호.wav 를 만든다
# 준비: python3 -m venv venv && ./venv/bin/pip install kokoro-onnx soundfile
#       모델 kokoro-v1.0.onnx, voices-v1.0.bin 은 github.com/thewh1teagle/kokoro-onnx 의 model-files-v1.0 릴리스에서 받는다
# 실행: ./venv/bin/python kay_lines.py index.html 모델폴더 출력폴더 [late_2 lost_3 ...]   (이름을 주면 그것만)
# 변환: for f in 출력폴더/*.wav; do ffmpeg -i $f -ac 1 -ar 24000 -b:a 40k sfx/kay/$(basename ${f%.wav}).mp3; done
import sys,re,json,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
html,M,O=sys.argv[1:4];ONLY=set(sys.argv[4:])
src=open(html,encoding='utf-8').read();i=src.index('const LINES={');j=src.index('};',i)
L={m.group(1):json.loads(m.group(2)) for m in re.finditer(r'^\s*(\w+):(\[.*\]),?$',src[i:j],re.M)}
SAY={'Ka-ching.':'Ka-ching!','Wheee!':'Wheee!','Hamnøy to Reine. Five minutes, tops.':'Hamnoy to Rayneh. Five minutes, tops.','Reinebringen? Your knees must hate you.':'Rayne-bringen? Your knees must hate you.'}   # 읽기 어려운 말은 여기서 바꿔 읽힌다
k=Kokoro(M+'/kokoro-v1.0.onnx',M+'/voices-v1.0.bin');n=0
for key,arr in L.items():
  for idx,t in enumerate(arr):
    name=f'{key}_{idx}'
    if ONLY and name not in ONLY: continue
    t=t.split(': ',1)[1];t=SAY.get(t,t).replace('FRAGILE','fragile')
    a,sr=k.create(t,voice='af_bella',speed=1.05,lang='en-us')
    sf.write(f'{O}/{name}.wav',np.concatenate([a,np.zeros(int(sr*.1),dtype=a.dtype)]),sr);n+=1
print('made',n)
