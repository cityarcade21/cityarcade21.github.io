# 메이파커 대사·목소리(2026-12-18 메이7, Room1009). 설정: 간호사 겸 카지노 딜러(docs/WORLD.md). 목소리 = Kokoro af_heart+af_bella 반반 속도 1.08(사용자 선택 D "밝고 경쾌하게"), 말씨 en-us
# Room1009 문 앞 대사(LINES 키별) → sfx/mayparker/<키>_<번호>.mp3, 가슴 대사 BOOB → room1009/voice/boob_mayparker_<번호>.mp3
# 실행: <kokoro venv>/bin/python tools/voice/may_lines.py <모델폴더>   (있는 파일은 건너뜀, ffmpeg 필요)
import sys,os,subprocess
VOICE=os.environ.get('MAYVOICE','af_heart+af_bella');SPEED=float(os.environ.get('MAYSPEED','1.08'))
R={
 "word": [
  "Hi. I'm May. Sorry, I just got off a night shift.",
  "Oh! I'm still in my scrubs. Don't look.",
  "My glasses fogged up. Is it hot in here, or is it you?",
  "I made tea. It helps me relax. Among other things.",
  "Late? Nurses don't sleep. We just rest our eyes.",
  "You look tired. Let me check your pulse. Oh, it's fast.",
  "I fell asleep reading. I'm a heavy sleeper. Usually.",
  "Tonight I'm dealing cards. I'm very good with my hands.",
  "I was hoping you'd knock. I mean, I wasn't busy.",
  "May. Like the month. Things bloom in May.",
  "Shh. My neighbor's a light sleeper.",
  "Come by anytime. For a checkup, I mean."
 ],
 "snap": [
  "Hey. Doctor's orders: hands where I can see them.",
  "Patience. I haven't washed my hands yet.",
  "Easy. I give shots for a living.",
  "Excuse me? That's not on the chart.",
  "Oh! Was that an accident?"
 ],
 "come": [
  "Come in. Take your shoes off. Just the shoes.",
  "This way. Don't worry, I'm a professional.",
  "Come here. Let me look at you. Medically."
 ],
 "spin": [
  "New dress. Too short? It shrank. Probably.",
  "One spin. For your blood pressure.",
  "Is the back okay? I can't see it.",
  "Ta-da. You looked. I saw that."
 ],
 "fortune": [
  "Lucky night. I can feel it in my pulse.",
  "Make a wish. I'm good at keeping secrets.",
  "Good things come in May. Just saying.",
  "The cards say you'll stay a while."
 ],
 "dance": [
  "I'm not a good dancer. I just move my hips.",
  "Follow my lead. I'm used to giving instructions.",
  "Don't look at my feet. Wait, where are you looking?",
  "Mm. This song makes me warm.",
  "Faster? Your heart rate can handle it.",
  "My glasses keep slipping. Hold them? Gently.",
  "One more song. For your health.",
  "Dance closer. It's good for circulation."
 ]
}
BOOB=["Small? As a nurse, I'd say they're perfectly healthy.", "My eyes are up here. Clinically speaking.", "Not small. Just the right size for a stethoscope.", "You're staring. Is that a medical question?", "Petite is cute. Ask any doctor.", "Size isn't everything. Trust me, I've seen a lot."]   # 2026-12-18 메이7 사용자 "대놓고 말고 은근하게 아닌 척 섹시", 직업 간호사 겸 카지노 딜러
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
  os.makedirs('sfx/mayparker',exist_ok=True)
  for key,L in R.items():
    for i,t in enumerate(L):say(t,f'sfx/mayparker/{key}_{i}.mp3')
  for i,t in enumerate(BOOB):say(t,f'room1009/voice/boob_mayparker_{i}.mp3')
  print('done')
