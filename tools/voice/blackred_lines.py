# 블랙레드 대사 목소리 만들기 (Kokoro-82M, 목소리 = am_puck 50% + am_fenrir 50% 섞기, 속도 1.08, 2026-12-11 사용자 선택)
# 대사 원본은 docs/BLACKRED_LINES.md (영어 원문 "N. 문장 (뜻)"). 준비는 jack_lines.py 머리말과 같다
# 실행: ./venv/bin/python blackred_lines.py docs/BLACKRED_LINES.md 모델폴더 출력폴더
# 파일 이름: <상황키>_<번호0부터>.wav (제4의 벽 전용은 meta_N). 변환은 jack_lines.py 머리말의 ffmpeg 명령
import sys,re,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
import os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from frag import speak   # 자음 조각(Sh·W...wait) 바로 읽기, frag.py
md,M,O=sys.argv[1:4]
k=Kokoro(M+'/kokoro-v1.0.onnx',M+'/voices-v1.0.bin')
v=k.get_voice_style('am_puck')*.5+k.get_voice_style('am_fenrir')*.5
key=None;n=0
for ln in open(md,encoding='utf-8'):
  h=re.match(r'## .*? (\w+)\s*$',ln)
  if h: key=h.group(1)
  elif ln.startswith('## 제4의 벽'): key='meta'
  m=re.match(r'(\d+)\. (.*?) \(',ln)
  if m and key:
    a,sr=speak(k,m.group(2),voice=v,speed=1.08,lang='en-us')
    sf.write(f'{O}/{key}_{int(m.group(1))-1}.wav',np.concatenate([a,np.zeros(int(sr*.1),dtype=a.dtype)]),sr);n+=1
print('made',n)
