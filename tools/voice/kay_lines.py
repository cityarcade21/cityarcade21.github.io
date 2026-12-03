# 케이 대사 목소리 만들기 (Kokoro-82M, Apache 2.0, 목소리 af_bella)
# 준비: python3 -m venv venv && ./venv/bin/pip install kokoro-onnx soundfile
#       모델 kokoro-v1.0.onnx, voices-v1.0.bin 은 github.com/thewh1teagle/kokoro-onnx 의 model-files-v1.0 릴리스에서 받는다
# 실행: ./venv/bin/python kay_lines.py 모델폴더 출력폴더  → 상황_번호.wav
# 변환: ffmpeg -i x.wav -ac 1 -ar 24000 -b:a 40k sfx/kay/x.mp3
# 대사 문구는 index.html의 LINES와 순서까지 같아야 한다(파일 이름이 상황_번호)
import sys,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
M,O=sys.argv[1],sys.argv[2]
k=Kokoro(M+'/kokoro-v1.0.onnx',M+'/voices-v1.0.bin')
L={'welcome':['Twenty thousand dollars gets me to the next city.',"New city, new jobs. Let's drive."],
 'cargo':['It says fragile. In capital letters.','Hold on back there, little box.','Speed limit is more of a suggestion, right?'],
 'door':['Back in a minute. Nobody touch my car.','On foot it is.'],
 'race':['Finally, something fun.','This was not in the plan. Good.','Count the checkpoints. One, two...'],
 'escape':['What red light?','Okay, maybe that light was red.','Mom can never hear about this.'],
 'done':["That's gas money.",'Easy.','Okay. That was actually good.'],
 'late':['Should have taken the avenue.',"Next one. I'm fine.",'Traffic one, Kay zero.','That clock is not my friend.','Okay. New plan: drive faster.',"They'll call someone slower. Their loss."],
 'lost':['Told you. No red lights.',"My heart can't do this every day.",'And... breathe.','Sirens? What sirens?','Lost them. Still got it.','Back to being a model citizen.'],
 'goal':['Bags packed. Next city.']}
ONLY=set(sys.argv[3:])
for key,arr in L.items():
  for i,t in enumerate(arr):
    if ONLY and f'{key}_{i}' not in ONLY: continue
    a,sr=k.create(t,voice='af_bella',speed=1.05,lang='en-us');sf.write(f'{O}/{key}_{i}.wav',np.concatenate([a,np.zeros(int(sr*.1),dtype=a.dtype)]),sr)
