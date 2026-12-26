# 하루 분식집 10분 1편 목소리: python voices_b10_1.py tools/longform/ep_bunsik10_1.json <kokoro모델폴더> <wav폴더>
# voices.py와 목소리는 같다. 다른 점: 낯선 낱말을 소리 나는 대로 바꿔 읽힘(SAY), 줄에 say가 있으면 그 글을 읽음, 글이 그대로면 다시 만들지 않음, 줄 번호(n)로 파일 이름
import sys,json,os,re,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
J,M,O=sys.argv[1:4];k=Kokoro(M+'/kokoro-v1.0.onnx',M+'/voices-v1.0.bin')
V={'k':('af_bella',1.05),'s':('af_sarah',1.0),'b':(.5*k.get_voice_style('bf_isabella')+.5*k.get_voice_style('af_nicole'),.88),
   'p':('af_jessica',1.1),'r':(.5*k.get_voice_style('am_puck')+.5*k.get_voice_style('am_fenrir'),1.08),'d':('af_nicole',.9)}
SAY=[('tteokbokki','tuck-bo-kee'),('tteok','tuck'),('kimbap','keem-bahp'),('Onigiri','Oh-nee-ghee-ree'),('onigiri','oh-nee-ghee-ree'),('Bokki','Bo-kee'),('bokki','bo-kee'),('bap','bahp'),('Hiii','Hi'),('a.m.','A M')]
def say(x):
  t=x.get('say') or x['en']
  for a,b in SAY:t=re.sub(r'\b'+re.escape(a)+r'(?![a-z])',b,t) if a[-1]!='.' else t.replace(a,b)
  return t.replace('...','').replace('—',',').replace("'",'’').replace('’',"'")
made=0
for x in json.load(open(J)):
  if 'en' not in x: continue
  t=say(x);f=f"{O}/{x['n']:03d}.wav";key=x['who']+'|'+t
  if os.path.exists(f) and os.path.exists(f+'.txt') and open(f+'.txt').read()==key: continue
  outs=[]
  for w in x['who']:
    v,sp=V[w];a,sr=k.create(t,voice=v,speed=sp,lang='en-us');outs.append(a)
  n=max(len(a) for a in outs);a=sum(np.pad(b,(0,n-len(b))) for b in outs)/(1 if len(outs)==1 else 1.25+.12*len(outs))
  sf.write(f,a,sr);open(f+'.txt','w').write(key);made+=1
print('새로 만든 줄',made)
