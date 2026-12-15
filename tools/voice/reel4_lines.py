# 릴스4(세리나·K·블랙레이, 2026-12-15 사용자 "대본 마지막 부분 수정") 대사 목소리 만들기(kokoro-onnx). 준비는 jack_lines.py 머리말과 같음
# 릴스3의 kay3 "No way!"까지는 그대로, kay4 대신 K 뒤에서 당황한 블랙레이가 "아무것도 못 봤어" → 세리나 화염 마법 → 블랙레이 도망
# 블랙레이 목소리는 blackred_lines.py와 같음(am_puck 50% + am_fenrir 50%, 속도 1.08)
# 실행: ./venv/bin/python reel4_lines.py 모델폴더 출력폴더
import sys,os
import soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro(sys.argv[1]+'/kokoro-v1.0.onnx',sys.argv[1]+'/voices-v1.0.bin')
BR=k.get_voice_style('am_puck')*.5+k.get_voice_style('am_fenrir')*.5
L=[('ember1',"Were you just looking at my boobs? My boobs aren't small.",'af_sarah',1.0),('kay1',"I didn't look. What are you talking about?",'af_bella',1.05),
('ember2',"Wanna see?",'af_sarah',1.0),('kay2',"Oh my God! Don't! Put it back on, quick!",'af_bella',1.1),('ember3',"Your turn! Show me yours!",'af_sarah',1.1),('kay3',"No way!",'af_bella',1.1),
('br1',"Weh... wait! I didn't see anything! Nothing! I swear!",BR,1.08)]   # 블랙레이. 목소리는 소리 나는 대로(W-·Wh-는 알파벳으로 읽힘, voice-check 스킬), 자막은 W-wait!
for n,t,v,s in L:
  a,sr=k.create(t,voice=v,speed=s,lang='en-us');sf.write(os.path.join(sys.argv[2],n+'.wav'),a,sr);print(n,round(len(a)/sr,2))
