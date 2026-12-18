# 유진 대사·목소리(2026-12-19 룸1009호14, Room1009). 설정: 22세 주연급 여배우, 말투 D "지친 촬영 끝 배우"(사용자 선택).
# 목소리 = 환경변수 YJVOICE·YJSPEED(사용자가 후보 중 고른 값으로 아래 기본값을 바꿀 것). 말씨 en-us
# Room1009 문 앞 대사(LINES 키별) → sfx/yujin/<키>_<번호>.mp3, 가슴 대사 BOOB → room1009/voice/boob_yujin_<번호>.mp3
# 실행: <kokoro venv>/bin/python tools/voice/yujin_lines.py <모델폴더>   (있는 파일은 건너뜀, ffmpeg 필요)
import sys,os,subprocess
VOICE=os.environ.get('YJVOICE','af_nicole');SPEED=float(os.environ.get('YJSPEED','1.0'))
R={
 "word": [
  "Fourteen hours on set. Make it worth it.",
  "Hi. I'm Yujin. And no, I'm not signing anything tonight.",
  "Still in my stage makeup. Don't tell my manager.",
  "Twelve takes of one kiss scene. I need a real one.",
  "My phone's off. For once, nobody can find me.",
  "Wrap party was boring. You're not.",
  "I cried on cue all day. Make me smile instead.",
  "Twenty-two and already tired of red carpets.",
  "Shh. If the paparazzi see you, you're my cousin.",
  "I memorized forty pages today. Say something easy.",
  "The director yelled cut. Nobody yelled at you yet.",
  "Late? Darling, I call it fashionably exhausted."
 ],
 "snap": [
  "Hands off. My stunt double isn't here.",
  "That's not in the script.",
  "Careful. My contract says no touching.",
  "Excuse me? I didn't say action.",
  "Back up. I get enough of that from fans."
 ],
 "come": [
  "Come in. Quickly, before someone takes a picture.",
  "This way. No cameras inside.",
  "Come here. Off the record."
 ],
 "spin": [
  "Costume department let me keep it. Like it?",
  "One turn. That's all you get for free.",
  "Is the back okay? Wardrobe always fixes it.",
  "Red carpet walk. Private screening."
 ],
 "fortune": [
  "Next year, my face on every billboard. Watch.",
  "I can feel an award coming. Maybe tonight.",
  "Luck? I trust my agent more.",
  "Your future? A small part in my story."
 ],
 "dance": [
  "I learned this for a music video. Keep up.",
  "Don't film this. I mean it.",
  "My choreographer would kill me. Faster.",
  "Finally, a scene with no retakes.",
  "Eyes on me. It's what I'm paid for.",
  "One more song. Then I'm sleeping for a week.",
  "Mm. This beat is better than the set music.",
  "Closer. The lighting is better here."
 ]
}
BOOB=["Fourteen hours in a corset. They deserve some air.",
 "No body double tonight. These are real.",
 "My agent says never. My agent isn't here.",
 "Small? The camera says otherwise.",
 "This scene is uncut. Look carefully.",
 "Don't tell the tabloids. Just look."]
if __name__=='__main__':
  import soundfile as sf,numpy as np
  from kokoro_onnx import Kokoro
  sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from frag import speak   # Shh 같은 조각 소리(voice-fragment)
  M=sys.argv[1];k=Kokoro(M+'/kokoro-v1.0.onnx',M+'/voices-v1.0.bin')
  def say(t,f):
    if os.path.exists(f):return
    v=VOICE
    if '+' in v:a,b=v.split('+');v=np.add(k.get_voice_style(a)*.5,k.get_voice_style(b)*.5)
    a,sr=speak(k,t,voice=v,speed=SPEED,lang='en-us');sf.write('/tmp/_y.wav',a,sr)
    subprocess.run(['ffmpeg','-loglevel','error','-y','-i','/tmp/_y.wav','-b:a','64k',f],check=True)
  os.makedirs('sfx/yujin',exist_ok=True)
  for key,L in R.items():
    for i,t in enumerate(L):say(t,f'sfx/yujin/{key}_{i}.mp3')
  for i,t in enumerate(BOOB):say(t,f'room1009/voice/boob_yujin_{i}.mp3')
  print('done')
