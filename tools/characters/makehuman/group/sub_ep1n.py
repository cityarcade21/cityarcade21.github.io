# 1화 새판 "깨어남" 세로 영상 합치기(2026-12-13 감독11, sub_ep9.py에서 소리만 바꿈) · 옛 머리말: 9화 "불의 주인" 세로 영상 합치기(2026-12-13 감독10, sub_ep8.py를 늘림. 불 속 소녀·불이 돌아옴)(sub_ep2.py를 늘림) (2026-12-12 촬영5): 그림 1080×1400 + 아래 검은 칸(자막은 쇼츠 글자 안전 영역 y 1420~1550, x 60~890)
# 자막: 말하는 만큼만 몇 단어씩, 이름 없음, 프랑스어는 영어 해석만(사용자 선택). 소리: 목소리 + 불길·연기·전구 지직(직접 합성), 끝 2초 정적
# python3 sub_ep1.py frames <그림 접두어> <목소리 폴더> <meta.json> <출력 폴더>   → <출력>/f_00000.png… + audio.wav
# python3 sub_ep1.py board <meta.json> <출력.jpg> <그림1.png>:<초> ...            → 시안(세로 화면 그대로 줄여 나란히)
import json,sys,glob,os,math
import numpy as np, soundfile as sf
from PIL import Image,ImageDraw,ImageFont
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import subsafe
SHEET=len(sys.argv)>1 and sys.argv[1]!='frames'
W,H,PH=1080,1920,int(os.environ.get('PH',1700))   # 그림 세로(2026-12-13 감독12: 1400→1700, 자막은 그림 위에 테두리 글씨)
CH={0:['Where are we?'],1:['Where are','our clothes?'],2:['Eyes up, Kay.'],3:['They are up.'],4:['Up there.','Something laughed.'],5:['A fairy.','A tiny little thief.'],6:['So she took','our clothes.'],7:['Fire!'],8:['You missed.'],9:['The wall ate it.'],10:["Walls don't eat."],11:["She's drawing","a door."],12:['Or a trap.'],13:['Both.'],14:["Something's","in there."],15:['Kay.'],16:['...It knows','my name.']}
WH0,WH1=99,100   # 9화는 흰빛으로 덮지 않음
FB=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',66)
def chunks(meta):
  out=[]
  LS=sorted(meta['lines'])
  for q,(t0,t1,n) in enumerate(LS):
    nx=LS[q+1][0]-0.03 if q+1<len(LS) else 1e9   # 다음 대사와 겹치지 않게
    c=CH[n]; tot=sum(len(x) for x in c); a=t0
    for k,x in enumerate(c):
      b=a+(t1-t0)*len(x)/tot; out.append((a-0.05,(b-0.06 if k<len(c)-1 else min(t1+0.35,nx)),x)); a=b
  return out
def compose(pic,t,CK):
  p=Image.open(pic).convert('RGB').resize((W,PH)); w=min(1,max(0,(t-WH0)/(WH1-WH0)))**1.5
  if w>0: p=Image.blend(p,Image.new('RGB',(W,PH),(236,246,255)),w)
  im=Image.new('RGB',(W,H),'black'); im.paste(p,(0,0)); d=ImageDraw.Draw(im)
  for a,b,x in CK:
    if a<=t<b:
      f=FB
      while d.textlength(x,font=f)>820: f=ImageFont.truetype(f.path,f.size-4)
      y=subsafe.pick(p,d.textlength(x,font=f),PH,(a,x,pic if SHEET else None))   # 자막은 얼굴·가슴을 가리지 않음(2026-12-13 사용자 규칙)
      d.text((475,y),x,font=f,fill='white',anchor='mm',stroke_width=5,stroke_fill='black')
  return im
def sound(KK,meta):
  sr=24000; n=int(sr*meta['dur']); out=np.zeros(n); rng=np.random.default_rng(3)
  for t0,t1,k in meta['lines']:
    fn=sorted(glob.glob(f'{KK}/l{k:02d}_*.wav'))[0]; a,s2=sf.read(fn); assert s2==sr
    if '_vo' in fn:
      a=0.8*a; e=np.zeros(len(a)+int(0.6*sr))
      for dl,g in ((0,1),(0.09,0.45),(0.17,0.3),(0.29,0.18),(0.43,0.1)): j=int(dl*sr); e[j:j+len(a)]+=g*a
      a=e
    i=int(t0*sr); out[i:i+len(a)]+=a[:n-i]
  def lp(x,k): return np.convolve(x,np.ones(k)/k,'same')
  def bell(t0,f,amp,dec=0.6):
    i=int(t0*sr); k=np.arange(int(dec*3*sr)); k=k[:n-i]; out[i:i+len(k)]+=amp*np.sin(2*np.pi*f*k/sr)*np.exp(-k/sr/dec)*(1+0.3*np.sin(2*np.pi*f*2.01*k/sr))
  r2=np.random.default_rng(5)
  def whoosh(t0,d):
    i0=int(t0*sr); L=int(d*sr); tt=np.arange(L)/sr; w=rng.normal(0,1,L)-lp(rng.normal(0,1,L),3); out[i0:i0+L]+=0.12*w*np.sin(np.pi*tt/d)**2
  def thud(t0,amp,f=55,dec=0.35):
    i=int(t0*sr); k=np.arange(int(dec*4*sr)); k=k[:n-i]; e=np.exp(-k/sr/dec); out[i:i+len(k)]+=amp*(np.sin(2*np.pi*f*k/sr*(1+0.4*e))*e+0.5*lp(rng.normal(0,1,len(k)),9)*np.exp(-k/sr/0.06))
  V=meta['ev']
  L=n; tt=np.arange(L)/sr; w=lp(rng.normal(0,1,L),6)-lp(rng.normal(0,1,L),60); out+=0.015*w*np.minimum(1,tt/0.5)   # 낮은 바람
  P0=V['PX0']
  i0=int(V['SITT']*sr); L2=int(0.5*sr); out[i0:i0+L2]+=0.05*lp(rng.normal(0,1,L2),12)*np.exp(-np.arange(L2)/sr/0.15)   # 몸 일으키는 바스락
  for t0 in np.arange(P0,meta["dur"]-0.5,0.33): bell(t0+r2.uniform(0,0.1),r2.choice([2637,3136,3520,4186]),0.007,0.16)   # 픽시 방울
  for j,f in enumerate([2093,2349,2637,3136,2637,3520]): bell(P0+0.15+j*0.11,f,0.03,0.25)   # 킥킥(떨어지며 웃음)
  F0=V['FI0']; whoosh(F0-0.05,1.2); i0=int(F0*sr); L2=int((V['FI1']+0.3)*sr); q=np.arange(L2)/sr; out[i0:i0+L2]+=0.1*(lp(rng.normal(0,1,L2),3)-lp(rng.normal(0,1,L2),25))*np.minimum(1,q/0.05)*np.clip((V['FI1']+0.3-q)/0.3,0,1)   # 불길
  thud(F0+0.6,0.12,60,0.3); i0=int((F0+0.7)*sr); L2=int(1.0*sr); q=np.arange(L2)/sr; out[i0:i0+L2]+=0.05*np.sin(2*np.pi*(90-50*q)*q)*np.exp(-q/0.4)   # 벽이 삼킴(꿀꺽)
  for j,f in enumerate([3136,2637]): bell(F0+0.35+j*0.12,f,0.03,0.2)   # 피하며 웃음
  D0,D1=V['DR0'],V['DR1']; i0=int(D0*sr); L2=int((D1-D0)*sr); q=np.arange(L2)/sr; out[i0:i0+L2]+=0.03*np.sin(2*np.pi*(660+220*q/(D1-D0))*q)*np.sin(np.pi*q/(D1-D0))   # 문 그리는 빛 소리
  bell(D1,523,0.05,1.0); bell(D1+0.05,784,0.04,1.0)
  G0=V['GP0']; i0=int(G0*sr); L2=int(0.9*sr); q=np.arange(L2)/sr; out[i0:i0+L2]+=0.06*np.sin(2*np.pi*(70+25*np.sin(q*9))*q)*np.sin(np.pi*q/0.9)   # 문 삐걱
  i0=int(G0*sr); L2=n-i0; q=np.arange(L2)/sr; out[i0:]+=0.035*(lp(rng.normal(0,1,L2),3)-lp(rng.normal(0,1,L2),20))*np.minimum(1,q/0.6)   # 찬바람
  thud(V['EY0'],0.08,45,0.5)
  for t0,t1,k in meta['lines']:   # 목소리(vo) 아래 낮은 울림
    fn=sorted(glob.glob(f'{KK}/l{k:02d}_*.wav'))[0]
    if '_vo' in fn:
      i0=int(t0*sr); L2=int((t1-t0+0.4)*sr); q=np.arange(L2)/sr; out[i0:i0+L2]+=0.035*np.sin(2*np.pi*55*q)*np.minimum(1,q/0.1)*np.clip((t1-t0+0.4-q)/0.3,0,1)
  i0=int((meta["dur"]-0.5)*sr); out[i0:]*=np.linspace(1,0,n-i0)
  m=np.abs(out).max(); out=out/max(m,1)*0.95 if m>0.95 else out
  return out,sr
if sys.argv[1]=='frames':
  pre,KK,meta,od=sys.argv[2:6]; meta=json.load(open(meta)); CK=chunks(meta); os.makedirs(od,exist_ok=True)
  fs=sorted(glob.glob(pre+'_*.png'),key=lambda f:int(f.rsplit('_',1)[1][:-4]))
  for k,f in enumerate(fs): compose(f,k/24,CK).save(f'{od}/f_{k:05d}.png',compress_level=1)
  a,sr=sound(KK,meta); sf.write(od+'/audio.wav',a,sr); print(len(fs),'frames')
else:
  meta=json.load(open(sys.argv[2])); CK=chunks(meta); ims=[]
  for x in sys.argv[4:]:
    f,t=x.rsplit(':',1); im=compose(f,float(t),CK); d=ImageDraw.Draw(im); d.text((40,1700),'%.1fs'%float(t),font=ImageFont.truetype(FB.path,44),fill=(140,140,140)); ims.append(im.resize((432,768)))
  cols=5; g=Image.new("RGB",(cols*432+(cols-1)*8,((len(ims)+cols-1)//cols)*776),(40,40,40))
  for i,im in enumerate(ims): g.paste(im,((i%cols)*440,(i//cols)*776))
  g.save(sys.argv[3],quality=88); print(sys.argv[3])
