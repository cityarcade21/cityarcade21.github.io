# 미도리 대사·목소리(2026-12-17 미도리4). 목소리 = Kokoro af_jessica 속도 0.9, 말씨 en-us(2026-12-19 사용자 선택 M, 예전 jf_alpha)
# 설정: 25세 패션 디자이너, 후쿠오카 출신(어머니 일본·아버지 이탈리아), 킥복싱 10년·필라테스. 자신만만, 옷 이야기를 좋아함
# Room1009 문 앞 대사(LINES 키별) → sfx/midori/<키>_<번호>.mp3
# 실행: <kokoro venv>/bin/python tools/voice/midori_lines.py <모델폴더>   (있는 파일은 건너뜀, ffmpeg 필요)
import sys,os,subprocess
R={
 'word':["Midori. Remember the name, bella.","I came straight from the studio. Excuse the pins.","Is it late? I lose track of time when I sew.",
         "Fukuoka girl in the big city. Still not tired.","Tonight I'm wearing my own design. Notice?","I was sketching. You interrupted a masterpiece.",
         "Ten years of kickboxing. Next time, knock gently.","Black goes with everything. Especially me.","My mother says rest. My father says espresso.",
         "New York never sleeps. Neither do I.","I measured the door. You'd fit.","Fashion week is coming. Pray for me."],
 'snap':["Careful. I kick harder than I look.","Don't touch the fabric.","You're wrinkling my mood.","Back off, cara.","That's not your size."],
 'come':["Come in. Don't step on the patterns.","Come here. Let me fix your collar.","Follow me. Quietly."],
 'spin':["Turn. Like this. See the line?","Every seam in place.","Runway walk. Don't blink.","Pretty, right? I made it."],
 'fortune':["My next collection? A secret.","Someday my name on a Paris label.","I dream in fabric.","Luck is just good tailoring."],
 'dance':["Watch the hips. Pilates, ne?","Rhythm is just another pattern.","Faster. I can keep up.","This is how we move in Fukuoka.",
          "Strong legs. Ten years of kicks.","Stop staring. Just dance with me.","Feel the beat in the seams.","One more song. Then I go back to work."],
}
SAYAS={"Watch the hips. Pilates, ne?":"Watch the hips. Pil-ah-tees, neh?","Midori. Remember the name, bella.":"Midori. Remember the name. Bella.","Runway walk. Don't blink.":"Runway walk. Don't blink!"}   # 글자는 그대로, 소리만 이 말로(af_jessica가 끝을 'blinky'로 늘임, 2026-12-19)
if __name__=='__main__':
  import soundfile as sf
  from kokoro_onnx import Kokoro
  M=sys.argv[1];k=Kokoro(M+'/kokoro-v1.0.onnx',M+'/voices-v1.0.bin');O='sfx/midori/';os.makedirs(O,exist_ok=True)
  for key,L in R.items():
    for i,t in enumerate(L):
      f=f'{O}{key}_{i}.mp3'
      if os.path.exists(f):continue
      a,sr=k.create(SAYAS.get(t,t),voice='af_jessica',speed=.9,lang='en-us');sf.write('/tmp/_m.wav',a,sr)
      subprocess.run(['ffmpeg','-loglevel','error','-y','-i','/tmp/_m.wav','-b:a','64k',f],check=True)
  print('done')
