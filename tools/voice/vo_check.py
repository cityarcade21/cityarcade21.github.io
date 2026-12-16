# 대사 목소리 자동 검사(2026-12-15 재발 방지). 목소리 wav를 음성 인식으로 받아 적어 대본과 맞춰 본다.
# python vo_check.py <대본.py(L=[('이름',"대사",...)])> <wav폴더>   → 결과 JSON 한 줄, 틀리면 끝 코드 1
# 틀림: 알파벳 이름으로 읽힘(W·WH·double u 등 한 글자 낱말), 또는 받아 적은 말이 대본과 많이 다름(낱말 일치 0.6 미만)
# 준비: faster-whisper가 깔린 파이썬으로 돌린다(pip install faster-whisper, small.en 모델은 처음에 받음)
import sys,re,json,difflib,os,soundfile as sf,numpy as np
from faster_whisper import WhisperModel
src,vd=sys.argv[1],sys.argv[2]
L=re.findall(r"\('(\w+)',\"((?:[^\"\\]|\\.)*)\"",open(src,encoding='utf-8').read())
m=WhisperModel('small.en',device='cpu',compute_type='int8')
W=lambda s:re.findall(r"[a-z']+",s.lower().replace('...',' '))
OK1={'i','a'};BAD={'wh','double','dbl'}
res=[];fail=0
for n,t in L:
  f=os.path.join(vd,n+'.wav')
  if not os.path.exists(f):continue
  a,sr=sf.read(f);a=a if a.ndim==1 else a.mean(1);x=np.interp(np.arange(0,len(a),sr/16000),np.arange(len(a)),a).astype(np.float32)
  h=' '.join(s.text.strip() for s in m.transcribe(x,language='en',beam_size=5)[0])
  hw,tw=W(h),W(t);letters=[w for w in hw if (len(w)==1 and w not in OK1) or w in BAD]
  r=difflib.SequenceMatcher(None,tw,hw).ratio();bad=bool(letters) or r<0.6;fail+=bad
  res.append({'name':n,'script':t,'heard':h,'match':round(r,2),'letters':letters,'ok':not bad})
print(json.dumps({'ok':fail==0 and len(res)>0,'lines':res},ensure_ascii=False))
sys.exit(0 if fail==0 and res else 1)
