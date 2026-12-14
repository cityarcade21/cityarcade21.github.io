# 카지노 특별 손님(잭·블랙레드·요정) 목소리 만들기 (Kokoro-82M, Apache 2.0, 2026-12-11). 준비는 kay_lines.py 머리말과 같음
# 대사: casino/index.html의 SPECIAL(각자 sv 목소리, L 대사 전부) + HWORD(홀덤 짧은 말). node로 그 구역을 읽는다
# 실행: ./venv/bin/python casino_special.py casino/index.html 모델폴더 casino/voice  → <목소리>/<slug>.mp3 (있는 파일은 건너뜀, ffmpeg 필요)
import sys,re,json,os,subprocess,soundfile as sf
from kokoro_onnx import Kokoro
html,M,O=sys.argv[1:4];src=open(html,encoding='utf-8').read()
i=src.index('const SPECIAL=[');j=src.index('const SPECIAL_P=');h=src.index('const HWORD=');hj=src.index('};',h)+2
d=json.loads(subprocess.run(['node','-e',src[i:j]+src[h:hj]+'console.log(JSON.stringify({S:SPECIAL.map(s=>[s.sv,s.L]),W:Object.values(HWORD)}))'],capture_output=True,text=True,check=True).stdout)
def flat(x):
  if isinstance(x,str):return [x]
  if isinstance(x,list):return [t for y in x for t in flat(y)]
  return [t for y in x.values() for t in flat(y)]
slug=lambda t:re.sub(r'^_|_$','',re.sub(r'[^a-z0-9]+','_',t.lower()))
k=Kokoro(M+'/kokoro-v1.0.onnx',M+'/voices-v1.0.bin');n=0
# 섞은 목소리(폴더 이름 → (목소리, 속도)): 베스 = bf_isabella 5 : af_nicole 5, 속도 0.88(bess_lines.py와 같음, 2026-12-15 댄스게임4)
VX={'bess':(.5*k.get_voice_style('bf_isabella')+.5*k.get_voice_style('af_nicole'),.88)}
for v,L in d['S']:
  os.makedirs(f'{O}/{v}',exist_ok=True)
  for t in dict.fromkeys(flat(L)+d['W']):
    f=f'{O}/{v}/{slug(t)}.mp3'
    if os.path.exists(f):continue
    vv,sp=VX[v] if v in VX else (v,1.0)
    a,sr=k.create(t,voice=vv,speed=sp,lang='en-gb' if v[0]=='b' and v not in VX else 'en-us');w=f[:-4]+'.wav';sf.write(w,a,sr)
    subprocess.run(['ffmpeg','-loglevel','error','-y','-i',w,'-ac','1','-ar','24000','-b:a','40k',f],check=True);os.remove(w);n+=1
print('ok',n)
