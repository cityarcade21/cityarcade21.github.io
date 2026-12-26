# 공주(베스) 대사 소리 만들기. 목소리 = bf_isabella 5 : af_nicole 5, 속도 0.88 (2026-12-11 사용자 선택, 섹시 버전 2번)
# 준비: kay_lines.py와 같음(kokoro-onnx, 모델 두 파일)
# 사용: python bess_lines.py docs/BESS_LINES.md <모델폴더> <저장폴더> [이름...]   이름 예: welcome_0
import sys,re,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
import os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from frag import speak   # 자음 조각(Sh·W...wait) 바로 읽기, frag.py
md,M,O=sys.argv[1:4];ONLY=set(sys.argv[4:])
k=Kokoro(M+'/kokoro-v1.0.onnx',M+'/voices-v1.0.bin')
V=.5*k.get_voice_style('bf_isabella')+.5*k.get_voice_style('af_nicole')
key=None;n=0
for ln in open(md,encoding='utf-8'):
  m=re.match(r'^### .* (\w+) \(\d+\)',ln)
  if m: key=m.group(1);continue
  if ln.startswith('## '): key=None
  m=re.match(r'^(\d+)\. (.+?)(?: ★P)? \(',ln)
  if not key or not m: continue
  name=f'{key}_{int(m.group(1))-1}'
  if ONLY and name not in ONLY: continue
  a,sr=speak(k,m.group(2),voice=V,speed=.88,lang='en-us')
  sf.write(f'{O}/{name}.wav',np.concatenate([a,np.zeros(int(sr*.1),dtype=a.dtype)]),sr);n+=1
print('made',n)
