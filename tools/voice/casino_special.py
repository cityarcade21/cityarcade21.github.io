# 카지노 9명(잭·블랙레이·요정·네이비스·딥다크·세리나·오크·베스·올드킹) 목소리 만들기 (Kokoro-82M, Apache 2.0). 준비는 kay_lines.py 머리말과 같음
#  python3 -m venv venv && ./venv/bin/pip install kokoro-onnx soundfile, 모델 kokoro-v1.0.onnx·voices-v1.0.bin 은
#  github.com/thewh1teagle/kokoro-onnx 의 model-files-v1.0 릴리스에서 받아 저장소 밖 폴더에 둔다
# 2026-12-15 "8명 전원 게스트·VIP·딜러·바텐더로 등장": 방문마다 누가 어느 역할일지 모르므로 한 사람마다 아래 대사를 전부 만든다
#  손님 대사 SPECIAL L 전부 + HWORD(홀덤 짧은 말) + 'Mind if I sit?'(바 자리 앉을 때)
#  + 딜러 대사 DLN_BJ·DLN_BAC·DLN_HOLD 전부 + 바텐더 대사(BAR_HI, BAR_SOLO, BAR_EXTRA.mia, DRINKS s) 전부
#  VIP 대사(vip.js)는 원래 목소리가 없어 만들지 않는다
# 실행: ./venv/bin/python casino_special.py casino/index.html 모델폴더 casino/voice [ch ...]
#  → casino/voice/<sv>/<slug>.mp3 (slug 규칙은 index.html hVoice와 같음. 있는 파일은 건너뜀, ffmpeg·node 필요). ch를 주면 그 사람만
import sys,re,json,os,subprocess,soundfile as sf
from kokoro_onnx import Kokoro
import os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from frag import speak   # 자음 조각(Sh·W...wait) 바로 읽기, frag.py
html,M,O=sys.argv[1:4];ONLY=set(sys.argv[4:]);src=open(html,encoding='utf-8').read()
def cut(a,b):i=src.index(a);return src[i:src.index(b,i)]
js='const CAST={};'+(cut('const SPECIAL=[','// the guest-role friends')+cut('const DLN_BJ=','let lastV=0')+cut('const HWORD=','const hVC=')+cut('const DRINKS=','const MIA_V='))
d=json.loads(subprocess.run(['node','-e',js+'console.log(JSON.stringify({S:SPECIAL.map(s=>[s.ch,s.sv,s.L]),W:Object.values(HWORD),D:[DLN_BJ,DLN_BAC,DLN_HOLD],B:[BAR_HI,BAR_SOLO,BAR_EXTRA.mia,DRINKS.map(x=>x.s)]}))'],capture_output=True,text=True,check=True).stdout)
def flat(x):
  if isinstance(x,str):return [x]
  if isinstance(x,list):return [t for y in x for t in flat(y)]
  return [t for y in x.values() for t in flat(y)]
slug=lambda t:re.sub(r'^_|_$','',re.sub(r'[^a-z0-9]+','_',t.lower()))
k=Kokoro(M+'/kokoro-v1.0.onnx',M+'/voices-v1.0.bin');n=0
# 섞은 목소리·전용 폴더(폴더 이름 → (목소리, 속도, 말씨)). 다른 사람이 쓰는 af_kore·bm_george 폴더와 섞이지 않게 따로 둔다
#  베스 = bf_isabella 5 : af_nicole 5, 속도 0.88(bess_lines.py와 같음). 네이비스·딥다크·오크는 본편 navis/deepdark/oak_lines.py와 같은 목소리
VX={'bess':(.5*k.get_voice_style('bf_isabella')+.5*k.get_voice_style('af_nicole'),.88,'en-us'),
    'navis':('af_kore',.92,'en-us'),'deepdark':('af_nicole',.9,'en-us'),'oak':('bm_george',.86,'en-us'),'oldking':('bm_daniel',.78,'en-gb'),
    'midori':('af_jessica',.9,'en-us'),   # 2026-12-19 사용자 선택 M(Room1009 midori_lines.py와 같음, 예전 jf_alpha)
    'mijin':(.5*k.get_voice_style('af_nova')+.5*k.get_voice_style('af_aoede'),1.05,'en-us'),   # 미진(2026-12-25 미진3 사용자 선택 둘째 묶음 C)
    'eugene':('af_aoede',1.0,'en-us'),   # 유진(EUGENE, 2026-12-19 유진7 사용자 선택 A, Room1009 eugene_lines.py와 같음)
    'laura':(.5*k.get_voice_style('af_heart')+.5*k.get_voice_style('af_nicole'),.9,'en-us'),   # 로라(2026-12-20, docs/WORLD.md)
    'mayparker':(.5*k.get_voice_style('af_heart')+.5*k.get_voice_style('af_bella'),1.08,'en-us')}   # 메이(2026-12-18 메이7): Room1009 may_lines.py와 같은 목소리   # 미도리(2026-12-17): Room1009 midori_lines.py와 같은 목소리
# 올드킹(2026-12-15 카지노8): 본편 oldking_lines.py와 같은 할아버지 효과(낮춤·떨림)
FX={'oldking':'asetrate=24000*0.84,aresample=24000,atempo=1.08,highpass=f=120,lowpass=f=4200,vibrato=f=6.5:d=0.22,aformat=sample_fmts=s16'}   # 2026-12-19 카지노12: vibrato 뒤에 highpass를 두면 어떤 줄은 소리가 0이 되어(ffmpeg 6.1) 필터를 vibrato 앞으로
# 미도리 jf_alpha는 짧은 낱말(Fold·Raise·Call 등)이 다른 말로 들려(음성 인식으로 확인, 2026-12-17), 이 줄만 jf_alpha 6 : af_bella 4로 섞어 만듦
MIXT={}   # 예전: 미도리 jf_alpha 짧은 낱말을 jf_alpha+af_bella로 섞어 만들던 목록(2026-12-19 af_jessica로 바꾸며 뺌)
SAYAS={'mijin':{'Bet.':'I bet.'},   # 미진(2026-12-25 음성 인식으로 확인)
 'eugene':{'Bet.':'I bet.',"All gone. That's a wrap.":"All gone now. That's a wrap.",'Just juice. I have a shoot tomorrow.':'Just a juice. I have a shoot tomorrow.',"I won? Really? Nobody's filming?":"I won? Really?? Nobody's filming?",'One more. No cameras here, right?':'Just one more. No cameras here, right?','Oops! After you, Kay.':'Oops. After you, Kay.'},   # 유진 af_aoede: 음성 인식으로 틀리게 들린 줄(2026-12-19 유진7)
 'midori':{'Higher.':'Go higher.','Bet.':'I bet.','Check.':'I check.','Fold.':'I fold.',"I'll stay. Perfect fit.":"I'll stay. A perfect fit.",'Ha! Perfect fit.':'Ha! A perfect fit.','Mine. Pout for me.':'Mine. Pout. For me.','Hit me. Harder.':'Hit me. Harder!'}}   # 글자는 그대로, 소리만 이 말로(미도리 'Bet.'은 B-E-T로 읽힘. 2026-12-19 af_jessica: Check→'Jack', Fold→'Vold', perfect fit→'Finn'으로 들려 더함)
SAYAS.update({'oldking':{'Oops! After you, Kay.':'Oops. After you, Kay.','Whoa, careful!':'Whoa. Be careful.'},'navis':{"Oh! Didn't see you there.":"Oh. I didn't see you there.",'Sorry, Kay!':'Sorry, Kay.'}})   # 길 막기 대사 발음(2026-12-19 카지노12, 음성 인식으로 확인)
# 2026-12-29 바텐더 대사: 음성 인식으로 다르게 들린 줄(What'll → 'while'·'well')
for _v in ('mijin','eugene','mayparker'):SAYAS.setdefault(_v,{})["What'll it be, Kay?"]='What will it be, Kay?'
for _v in ('eugene',):SAYAS.setdefault(_v,{})["Water's on the house, Kay. Everything else costs a smile."]='Water is on the house, Kay. Everything else costs a smile.'
SAYAS['eugene']['Double bourbon. Long night, huh?']='Double bourbon. Long night. Huh?'
SAY_RE={'mijin':lambda x:x.replace('Mijin','Mee-jin'),'midori':lambda x:re.sub(r'\bne\?','neh?',x)}   # 2026-12-19 미도리 새 말씨: 말끝 'ne?'가 '니'로 읽혀 소리만 'neh?'로(발음 기호로 확인)
NO_DEAL={'midori','mayparker','eugene','mijin'}   # 바카라·홀덤 딜러 대사는 만들지 않는 사람(손님 + 바텐더, 2026-12-29 바텐더가 전원 무작위가 됨). 미도리·메이의 블랙잭 딜러 대사는 자기 것(L.dealer)
NO_GUEST={'laura'}   # 손님으로는 안 나옴: 바텐더·블랙잭 딜러 대사만(2026-12-29)
BJ_COMMON={'mijin','laura'}   # 자기 딜러 대사(L.dealer)가 없어 공통 대사 DLN_BJ를 말하는 블랙잭 딜러(2026-12-29). 1점 차 대사는 casino_close.py
COMMON=d['W']+['Mind if I sit?']+flat(d['D'])+flat(d['B'])
# 길 막기 대사(2026-12-19 카지노12): 로비 캐릭터가 케이 길을 막을 때 하는 말, 모든 캐릭터가 자기 목소리로
_i=src.index('const BLOCK_LINES=');BLOCK=json.loads(src[src.index('[',_i):src.index(']',_i)+1])
for ch,v,L in d['S']:
  if ONLY and ch not in ONLY:continue
  if not v:continue   # 유진은 목소리 없음(sv null)
  os.makedirs(f'{O}/{v}',exist_ok=True)
  for t in dict.fromkeys((flat(d['D'][0]) if ch in BJ_COMMON else [])+(flat(d['B']) if ch in NO_GUEST else flat(L)+BLOCK+(d['W']+['Mind if I sit?']+flat(d['B']) if ch in NO_DEAL else COMMON))):
    f=f'{O}/{v}/{slug(t)}.mp3'
    if os.path.exists(f):continue
    vv,sp,lg=VX[v] if v in VX else (v,1.0,'en-gb' if v[0]=='b' else 'en-us')
    if t in MIXT.get(v,()):vv=.6*k.get_voice_style('jf_alpha')+.4*k.get_voice_style('af_bella')
    a,sr=speak(k,SAY_RE.get(v,lambda x:x)(SAYAS.get(v,{}).get(t,t)),voice=vv,speed=sp,lang=lg);w=f[:-4]+'.wav';sf.write(w,a,sr)
    if v in FX:subprocess.run(['ffmpeg','-loglevel','error','-y','-i',w,'-af',FX[v],'-ac','1','-ar','24000',w[:-4]+'_fx.wav'],check=True);os.replace(w[:-4]+'_fx.wav',w)
    subprocess.run(['ffmpeg','-loglevel','error','-y','-i',w,'-ac','1','-ar','24000','-b:a','40k',f],check=True);os.remove(w);n+=1
print('ok',n)
