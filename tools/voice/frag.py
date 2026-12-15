# 자음 조각 바로 읽기(2026-12-15 사용자 선택 1: 발음 기호 + 더듬는 말은 잘라 붙이기). 스킬 .claude/skills/voice-fragment/SKILL.md
# Kokoro는 모음 없는 조각을 철자 이름으로 읽는다("Sh"→에스에이치, "W...wait"→더블유 웨이트). k.create 대신 speak(k,글,voice=,speed=,lang=)를 쓰면
#  ① 소리 조각(Sh·Shh·Psst·Hmm·Mm·Tsk·Pfft·Brr·Grr·Zzz·Ugh)은 FRAG의 발음 기호로 바꿔 읽고(is_phonemes)
#  ② 더듬는 말(W...wait, W-wait, I-I, S-sorry)은 그 낱말을 따로 만들어 앞소리만 잘라 앞에 붙인다(사람이 더듬는 소리)
# 대사 글자(자막)는 그대로 두고 목소리만 바뀐다. 시험: python frag.py 모델폴더 출력폴더 "W...wait." "Sh... quiet."
import re,sys,numpy as np
FRAG={'sh':'ʃːː','shh':'ʃːːː','shhh':'ʃːːːː','psst':'psːt','pst':'psːt','hm':'hmː','hmm':'hmːː','hmmm':'hmːːː','mm':'mːː','mmm':'mːːː',
      'tsk':'tsk','pfft':'pfːt','pff':'pfːː','brr':'bɹːː','grr':'ɡɹːː','zzz':'zːːː','ugh':'ʌɡ','hmph':'hmːf','shush':'ʃˈʊʃ'}
V=re.compile(r'[aeiouy]',re.I)
# 더듬기: 1~3글자 조각 + (... … - --) + 그 조각으로 시작하는 낱말
STUT=re.compile(r"(?<![A-Za-z'])([A-Za-z]{1,3})(\.\.\.|…|--|-)\s*([A-Za-z][A-Za-z']*)")
FRG=re.compile(r"(?<![A-Za-z'])("+'|'.join(sorted(FRAG,key=len,reverse=True))+r")(?![A-Za-z'])",re.I)
GAP={'...':.28,'…':.28,'--':.12,'-':.06}

def _stutters(t):
  for m in STUT.finditer(t):
    a,w=m.group(1),m.group(3)
    if w.lower().startswith(a.lower()) and (not V.search(a) or len(a)<=2) and a.lower() not in FRAG: yield m

def _ph(k,t,lang):   # 소리 조각만 발음 기호로 바꾸고 나머지는 평소대로
  out,i=[],0
  for m in FRG.finditer(t):
    if t[i:m.start()].strip():out.append(k.tokenizer.phonemize(t[i:m.start()],lang))
    out.append(FRAG[m.group(1).lower()]);i=m.end()
  if t[i:].strip():out.append(k.tokenizer.phonemize(t[i:],lang))
  return re.sub(r' ([.,!?;:…])',r'\1',' '.join(x.strip() for x in out if x.strip()))

def _say(k,t,voice,speed,lang):
  if not t.strip():return None,24000
  if FRG.search(t):return k.create(_ph(k,t,lang),voice=voice,speed=speed,lang=lang,is_phonemes=True)
  return k.create(t,voice=voice,speed=speed,lang=lang)

def _onset(a,sr,frag):   # 낱말 앞소리만: 자음 하나면 약 0.12초, 두세 글자면 조금 길게. 끝은 30ms로 줄여 딱 소리 없게
  n=int(sr*(.10+.04*(len(frag)-1)));n=min(n,len(a));c=a[:n].copy();f=int(sr*.03)
  if n>f:c[-f:]*=np.linspace(1,0,f,dtype=c.dtype)
  return c

def speak(k,t,voice,speed=1.0,lang='en-us'):
  m=next(_stutters(t),None)
  if not m:return _say(k,t,voice,speed,lang)
  pre,(a1,sr)=t[:m.start()],_say(k,m.group(3),voice,speed,lang)
  parts=[]
  if pre.strip():
    p,_=speak(k,pre,voice,speed,lang)
    if p is not None:parts+= [p,np.zeros(int(sr*.08),dtype=p.dtype)]
  parts+=[_onset(a1,sr,m.group(1)),np.zeros(int(sr*GAP[m.group(2)]),dtype=a1.dtype)]
  r,_=speak(k,t[m.start(3):],voice,speed,lang);parts.append(r)
  return np.concatenate(parts),sr

if __name__=='__main__':
  import soundfile as sf
  from kokoro_onnx import Kokoro
  M,O=sys.argv[1:3];k=Kokoro(M+'/kokoro-v1.0.onnx',M+'/voices-v1.0.bin');vo=__import__('os').environ.get('VOICE','af_bella')
  for i,t in enumerate(sys.argv[3:]):
    a,sr=speak(k,t,voice=vo);b,_=k.create(t,voice=vo)
    sf.write(f'{O}/fix_{i}.wav',a,sr);sf.write(f'{O}/old_{i}.wav',b,sr);print(i,t,'|',_ph(k,t,'en-us') if FRG.search(t) else '', '| stutter' if next(_stutters(t),None) else '')
