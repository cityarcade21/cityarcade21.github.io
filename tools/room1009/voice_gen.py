# Room1009 대사 음성 만들기(Kokoro-82M kokoro-onnx, af_bella, 속도 0.95). 준비는 tools/voice/kay_lines.py 머리말과 같음
# 실행: python gen.py <폴더>  (폴더에 kokoro-v1.0.onnx, voices-v1.0.bin, lines_new.json, wav/) → ffmpeg -ac 1 -ar 24000 -b:a 40k 로 room1009/voice/<종류>_<번호>.mp3
import json,sys,soundfile as sf
from kokoro_onnx import Kokoro
d=sys.argv[1];k=Kokoro(d+'/kokoro-v1.0.onnx',d+'/voices-v1.0.bin');L=json.load(open(d+'/lines_new.json'))
off={'word':15,'fortune':0,'and':0}
for kind,arr in L.items():
  for i,t in enumerate(arr):
    a,sr=k.create(t,voice='af_bella',speed=0.95,lang='en-us');sf.write(f'{d}/wav/{kind}_{i+off[kind]}.wav',a,sr)
print('ok')
