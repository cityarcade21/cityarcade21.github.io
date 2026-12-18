# 메이파커 대사·목소리(2026-12-18 메이7, Room1009). 목소리 = Kokoro af_heart+af_bella 반반 속도 1.08(사용자 선택 D "밝고 경쾌하게"), 말씨 en-us
# Room1009 문 앞 대사(LINES 키별) → sfx/maypark/<키>_<번호>.mp3, 가슴 대사 BOOB → room1009/voice/boob_maypark_<번호>.mp3
# 실행: <kokoro venv>/bin/python tools/voice/may_lines.py <모델폴더>   (있는 파일은 건너뜀, ffmpeg 필요)
import sys,os,subprocess
VOICE=os.environ.get('MAYVOICE','af_heart+af_bella');SPEED=float(os.environ.get('MAYSPEED','1.08'))
R={
 'word':["Hi. I'm May. Nice to finally meet you.","Oh! You caught me reading again.","Sorry, my glasses fogged up. Hello.",
         "I was just about to make tea. Want some?","Is it late? I lost track of time.","You look like you need a good story.",
         "Don't laugh. I fell asleep on my book.","New York is loud. This room is quiet.","I was hoping you'd knock.",
         "May. Like the month. Easy to remember.","Shh. My neighbor sleeps early.","Come by more often. I mean it."],
 'snap':["Hey! Hands to yourself.","Not so fast, mister.","Easy. I bite back.","Excuse me?","Rude."],
 'come':["Come in. Mind the books.","This way. Follow me.","Come here. I want to show you something."],
 'spin':["Like it? I picked it myself.","One little spin.","Do I look okay?","Ta-da!"],
 'fortune':["I think today is lucky.","Make a wish. I won't tell.","Good things come in May.","Maybe tonight is special."],
 'dance':["I'm not a great dancer. Watch anyway.","Just follow my lead.","Don't look at my feet!","This is kind of fun.",
          "Faster? Okay, okay.","My glasses keep slipping.","One more song?","Dance with me, silly."],
}
BOOB=["Small? They're just right for me.","Hey! My eyes are up here, behind the glasses.","Not small. Perfectly fine, thank you.",
      "You're staring. I noticed.","Petite is cute. Admit it.","Size isn't everything, you know."]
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
