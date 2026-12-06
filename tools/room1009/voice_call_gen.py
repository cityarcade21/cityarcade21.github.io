# Room1009 음성 만들기(Kokoro-82M kokoro-onnx, af_bella). 2026-12-06 Room1009 5
# Kokoro는 "Mm"·"Hm"·"Shh"를 글자(엠엠·에이치엠)로 읽으므로 그 부분만 발음 기호로 바꿔 넣는다(FIX)
# 준비: python3 -m venv venv && ./venv/bin/pip install kokoro-onnx soundfile, 모델은 kokoro-onnx model-files-v1.0 릴리스
# 실행: ./venv/bin/python voice_call_gen.py <모델폴더> <출력폴더> <json> <키> <속도> [번호 ...]
#   예) 통화: ... voice_lines_call.json call 0.92 → call_N.wav
#   wav → mp3: ffmpeg -i x.wav -ac 1 -ar 24000 -b:a 32k(통화)/40k(대사) room1009/voice/<키>_<N>.mp3
import sys,re,json,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
M,O,J,KEY,SP=sys.argv[1:6];ONLY=set(sys.argv[6:])
FIX=[(r'\bShh+\b','ʃːː'),(r'\bMm-hm\b','mˈhmː'),(r'\bMm\b','mːː'),(r'\bHm\b','hmː')]
import os;VO=os.environ.get('VOICE','af_bella')   # 다른 목소리: VOICE=am_michael 등
k=Kokoro(M+'/kokoro-v1.0.onnx',M+'/voices-v1.0.bin')
def ph(t):
  pat='|'.join(f'(?:{p})' for p,_ in FIX);out=[];pos=0
  for m in re.finditer(pat,t):
    if t[pos:m.start()].strip():out.append(k.tokenizer.phonemize(t[pos:m.start()],'en-us'))
    out.append(next(r for p,r in FIX if re.fullmatch(p,m.group(0))));pos=m.end()
  if t[pos:].strip():out.append(k.tokenizer.phonemize(t[pos:],'en-us'))
  return ' '.join(out)
L=json.load(open(J))[KEY]
for i,t in enumerate(L):
  if ONLY and str(i) not in ONLY:continue
  if re.search(r'\b(Mm|Hm|Shh)',t):a,sr=k.create(ph(t),voice=VO,speed=float(SP),is_phonemes=True);print(i,ph(t))
  else:a,sr=k.create(t,voice=VO,speed=float(SP),lang='en-us')
  sf.write(f'{O}/{KEY}_{i}.wav',np.concatenate([a,np.zeros(int(sr*.1),dtype=a.dtype)]),sr)
print('ok')
