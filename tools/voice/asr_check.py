# 목소리 파일을 음성 인식(faster-whisper small.en)으로 받아 적어 실제 발음 확인. python asr_check.py a.wav [b.wav ...]  (0.6초 넘는 무음으로 나뉜 조각마다 한 줄)
import sys,soundfile as sf,numpy as np
from faster_whisper import WhisperModel
m=WhisperModel('small.en',device='cpu',compute_type='int8')
def rs(p,sr):x=np.arange(0,len(p),sr/16000);return np.interp(x,np.arange(len(p)),p).astype(np.float32)
for f in sys.argv[1:]:
  a,sr=sf.read(f);a=a if a.ndim==1 else a.mean(1);z=np.abs(a)<1e-4;win=int(sr*.6);run=0;cut=[0]
  for j in range(len(a)):
    run=run+1 if z[j] else 0
    if run==win:cut.append(j)
  parts=[a[s:e] for s,e in zip(cut,cut[1:]+[len(a)]) if np.abs(a[s:e]).max()>.01]
  for i,p in enumerate(parts):print(f.split('/')[-1],chr(65+i) if len(parts)>1 else '',':',' '.join(x.text.strip() for x in m.transcribe(rs(p,sr),language='en',beam_size=5)[0]))
