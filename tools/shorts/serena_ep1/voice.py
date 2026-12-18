# 세리나 EP.1 목소리(Kokoro af_sarah, 속도 1.0 — tools/voice/serena_lines.py와 같은 목소리). 준비는 tools/voice/jack_lines.py 머리말
# 실행: ./venv/bin/python voice.py <모델폴더> <작업폴더>/voice
import sys,os,soundfile as sf
from kokoro_onnx import Kokoro
M,O=sys.argv[1:3];os.makedirs(O,exist_ok=True);k=Kokoro(M+'/kokoro-v1.0.onnx',M+'/voices-v1.0.bin')
L=["Hi, I'm Serena. Three fire spells, coming up.","One. Fire Wall! Nobody gets past.","Two. Meteor Shower! Look up.","Three. Ring of Fire! Step back."]
for i,t in enumerate(L,1):
    a,sr=k.create(t,voice='af_sarah',speed=1.0,lang='en-us');sf.write(f'{O}/v{i}.wav',a,sr);print(i,round(len(a)/sr,2))
