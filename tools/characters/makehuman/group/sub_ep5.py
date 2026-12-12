# 5화 "손" 세로 영상 합치기(2026-12-12 촬영7, sub_ep4.py를 늘림. 속삭이는 목소리는 울림을 더함)(sub_ep2.py를 늘림) (2026-12-12 촬영5): 그림 1080×1400 + 아래 검은 칸(자막은 쇼츠 글자 안전 영역 y 1420~1550, x 60~890)
# 자막: 말하는 만큼만 몇 단어씩, 이름 없음, 프랑스어는 영어 해석만(사용자 선택). 소리: 목소리 + 불길·연기·전구 지직(직접 합성), 끝 2초 정적
# python3 sub_ep1.py frames <그림 접두어> <목소리 폴더> <meta.json> <출력 폴더>   → <출력>/f_00000.png… + audio.wav
# python3 sub_ep1.py board <meta.json> <출력.jpg> <그림1.png>:<초> ...            → 시안(세로 화면 그대로 줄여 나란히)
import json,sys,glob,os,math
import numpy as np, soundfile as sf
from PIL import Image,ImageDraw,ImageFont
W,H,PH=1080,1920,1400
CH={0:['Me? Why me?'],1:['You found the door.'],2:['You pointed first.'],3:['Fine.','Just my hand.'],4:['Well?'],5:['Cold.','Really cold.'],6:['Anything bite?'],7:['Wait.',"Something's in my hand."],8:['Pull it out!'],9:["It won't let go."],10:['Want me to burn it?'],11:['No fire!'],12:['Okay.','It let go.'],13:['A key?'],14:['To what?',"The door's already open."],15:['Not that door.'],16:['...The floor.'],17:['Kay.'],18:['...It knows','my name.']}
FB=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',66)
def chunks(meta):
  out=[]
  LS=sorted(meta['lines'])
  for q,(t0,t1,n) in enumerate(LS):
    nx=LS[q+1][0]-0.03 if q+1<len(LS) else 1e9   # 다음 대사와 겹치지 않게
    c=CH[n]; tot=sum(len(x) for x in c); a=t0
    for k,x in enumerate(c):
      b=a+(t1-t0)*len(x)/tot; out.append((a-0.05,(b if k<len(c)-1 else min(t1+0.35,nx)),x)); a=b
  return out
def compose(pic,t,CK):
  im=Image.new('RGB',(W,H),'black'); im.paste(Image.open(pic).convert('RGB').resize((W,PH)),(0,0)); d=ImageDraw.Draw(im)
  for a,b,x in CK:
    if a<=t<b:
      f=FB
      while d.textlength(x,font=f)>820: f=ImageFont.truetype(f.path,f.size-4)
      d.text((475,1485),x,font=f,fill='white',anchor='mm')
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
  # 처음부터 열린 문 너머 찬바람(계속)
  L=n; tt=np.arange(L)/sr; w=lp(rng.normal(0,1,L),6)-lp(rng.normal(0,1,L),60); out+=0.05*w*np.minimum(1,tt/0.5)*(1+0.6*((tt>6.9)&(tt<20.3)))
  for t0 in np.arange(0.2,25.9,0.29): bell(t0+r2.uniform(0,0.1),r2.choice([2637,3136,3520,4186]),0.014,0.18)   # 픽시 방울
  for t0 in np.arange(0.3,33.6,0.37): bell(t0+r2.uniform(0,0.1),r2.choice([1046,1318,1568]),0.012,0.22)   # 어깨 위 주황 빛
  whoosh(7.0,0.9)   # 손이 어둠 속으로
  thud(12.25,0.25,90,0.12)   # 무언가 손을 잡음
  for t0 in (16.0,16.45,16.9): thud(t0,0.15,120,0.08)   # 당김
  i0=int(17.35*sr); L=int(2.3*sr); tt=np.arange(L)/sr; w=lp(rng.normal(0,1,L),4)-lp(rng.normal(0,1,L),40); out[i0:i0+L]+=0.12*w*np.minimum(1,tt/0.08)*np.clip((2.3-tt)/0.3,0,1)*(1+0.5*(rng.random(L)<0.006))   # 불씨 지글
  whoosh(20.15,0.6); [bell(20.35+j*0.06,f,0.07,0.5) for j,f in enumerate((1568,2093,2637))]   # 손 빼고 열쇠 반짝
  i0=int(25.9*sr); L=int(0.6*sr); tt=np.arange(L)/sr; f=900-500*tt/0.6; out[i0:i0+L]+=0.06*np.sin(2*np.pi*np.cumsum(f)/sr)*np.minimum(1,tt/0.05)   # 빛줄기 내려감
  for j in range(12): bell(26.3+j*0.135,[1318,1568,1760,2093][j%4],0.04,0.25)   # 픽시가 바닥 문을 그림
  i0=int(27.9*sr); i1=int(32.4*sr); tt=np.arange(i1-i0)/sr; out[i0:i1]+=0.05*(np.sin(2*np.pi*73*tt)+0.5*np.sin(2*np.pi*110*tt))*np.minimum(1,tt/0.5)*np.clip((4.5-tt)/0.4,0,1)   # 바닥 문 웅웅
  bell(29.4,523,0.05,0.8)   # 두 눈
  out[int(32.4*sr):]=0
  out[int(33.8*sr):]=0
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
