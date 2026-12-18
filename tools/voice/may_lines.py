# 메이파커 대사·목소리(2026-12-18 메이7, Room1009). 목소리 = Kokoro af_heart+af_bella 반반 속도 1.08(사용자 선택 D "밝고 경쾌하게"), 말씨 en-us
# Room1009 문 앞 대사(LINES 키별) → sfx/maypark/<키>_<번호>.mp3, 가슴 대사 BOOB → room1009/voice/boob_maypark_<번호>.mp3
# 실행: <kokoro venv>/bin/python tools/voice/may_lines.py <모델폴더>   (있는 파일은 건너뜀, ffmpeg 필요)
import sys,os,subprocess
VOICE=os.environ.get('MAYVOICE','af_heart+af_bella');SPEED=float(os.environ.get('MAYSPEED','1.08'))
R={
 "word": [
  "Hi. I'm May. I was hoping it'd be you.",
  "Oh. You caught me in my comfy clothes.",
  "My glasses fogged up. You're warmer than you look.",
  "I just made tea. Or we could skip the tea.",
  "Late? Mm. The best things happen late.",
  "You look like you need someone to talk to. Closely.",
  "I fell asleep reading. Now I'm wide awake.",
  "This room is quiet. Want to make it less quiet?",
  "I was hoping you'd knock. Twice.",
  "May. Like the month. Warm and a little wild.",
  "Shh. My neighbor's a light sleeper.",
  "Come by more often. I'll leave the door unlocked."
 ],
 "snap": [
  "Hey. Not yet.",
  "Patience, mister.",
  "Easy. I'll bite. Softly.",
  "Excuse me? Buy me dinner first.",
  "Naughty."
 ],
 "come": [
  "Come in. Close the door behind you.",
  "This way. Don't be shy.",
  "Come here. Closer. I won't bite."
 ],
 "spin": [
  "Like the view?",
  "One slow spin. Just for you.",
  "Do I look good from behind?",
  "Ta-da. Admit it, you looked."
 ],
 "fortune": [
  "I think tonight's your lucky night.",
  "Make a wish. Maybe I'll grant it.",
  "Good things come in May. Ask anyone.",
  "Tonight feels special. Don't you think?"
 ],
 "dance": [
  "Watch me. Just me.",
  "Follow my hips. Slowly.",
  "Don't look at my feet. Look higher.",
  "Mm. I like this song.",
  "Faster? You're greedy. I like that.",
  "My glasses keep slipping. Hold them?",
  "One more song. Then we'll see.",
  "Dance closer. I don't bite."
 ]
}
BOOB=["Small? Come closer and say that again.", "My eyes are up here. But I don't mind.", "Not small. Just perfect for your hands.", "You're staring. Keep going.", "Petite and cute. And all mine.", "Size isn't everything. Ask anyone who knows."]   # 2026-12-18 메이7 사용자 "대사 은근히 섹시하게"
if __name__=='__main__':
  import soundfile as sf,numpy as np
  from kokoro_onnx import Kokoro
  sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from frag import speak   # Shh 같은 조각 소리(voice-fragment)
  M=sys.argv[1];k=Kokoro(M+'/kokoro-v1.0.onnx',M+'/voices-v1.0.bin')
  def say(t,f):
    if os.path.exists(f):return
    v=VOICE
    if '+' in v:a,b=v.split('+');v=np.add(k.get_voice_style(a)*.5,k.get_voice_style(b)*.5)
    a,sr=speak(k,t,voice=v,speed=SPEED,lang='en-us');sf.write('/tmp/_m.wav',a,sr)
    subprocess.run(['ffmpeg','-loglevel','error','-y','-i','/tmp/_m.wav','-b:a','64k',f],check=True)
  os.makedirs('sfx/maypark',exist_ok=True)
  for key,L in R.items():
    for i,t in enumerate(L):say(t,f'sfx/maypark/{key}_{i}.mp3')
  for i,t in enumerate(BOOB):say(t,f'room1009/voice/boob_maypark_{i}.mp3')
  print('done')
