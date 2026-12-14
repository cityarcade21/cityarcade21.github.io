# 수영장 릴스 대사 목소리(2026-12-13 비키니6). 인물별 게임 목소리 설정 그대로(tools/voice/<이름>_lines.py).
# python3 tools/voice/pool_reel_voice.py tools/characters/pool_reel_lines.json <모델폴더 kokoro-v1.0.onnx·voices-v1.0.bin> <출력폴더>  → <출력>/<컷>.wav
import sys,json,soundfile as sf
from kokoro_onnx import Kokoro
L,M,O=sys.argv[1:4];k=Kokoro(M+'/kokoro-v1.0.onnx',M+'/voices-v1.0.bin')
V={'kay':('af_bella',1.05),'bess':(.5*k.get_voice_style('bf_isabella')+.5*k.get_voice_style('af_nicole'),.88),'ember':('af_sarah',1.0),
   'pixie':('af_jessica',1.1),'deepdark':('af_nicole',.9),'jack':('am_onyx',1.0),'oak':('bm_george',.86),'navis':('af_kore',.92)}
import os;os.makedirs(O,exist_ok=True)
for c,who,en,ko,*_ in json.load(open(L)):
    v,s=V[who];a,sr=k.create(en,voice=v,speed=s,lang='en-us');sf.write(f'{O}/{c}.wav',a,sr);print(c,who,round(len(a)/sr,2))
