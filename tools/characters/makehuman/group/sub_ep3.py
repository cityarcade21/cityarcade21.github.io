# 3화 세로 영상 합치기(sub_ep2.py를 늘림) (2026-12-12 촬영5): 그림 1080×1400 + 아래 검은 칸(자막은 쇼츠 글자 안전 영역 y 1420~1550, x 60~890)
# 자막: 말하는 만큼만 몇 단어씩, 이름 없음, 프랑스어는 영어 해석만(사용자 선택). 소리: 목소리 + 불길·연기·전구 지직(직접 합성), 끝 2초 정적
# python3 sub_ep1.py frames <그림 접두어> <목소리 폴더> <meta.json> <출력 폴더>   → <출력>/f_00000.png… + audio.wav
# python3 sub_ep1.py board <meta.json> <출력.jpg> <그림1.png>:<초> ...            → 시안(세로 화면 그대로 줄여 나란히)
import json,sys,glob,os,math
import numpy as np, soundfile as sf
from PIL import Image,ImageDraw,ImageFont
W,H,PH=1080,1920,1400
CH={0:["If it's a door,",'it has a handle.'],1:["Then I'll open it."],2:['Wait.','She wants something.'],3:['Water?',"She's thirsty?"],4:['No.',"She's hot."],5:['Fine.']}
FB=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',66)
def chunks(meta):
  out=[]
  for t0,t1,n in meta['lines']:
    c=CH[n]; tot=sum(len(x) for x in c); a=t0
    for k,x in enumerate(c):
      b=a+(t1-t0)*len(x)/tot; out.append((a-0.05,(b if k<len(c)-1 else t1+0.35),x)); a=b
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
    a,s2=sf.read(sorted(glob.glob(f'{KK}/l{k:02d}_*.wav'))[0]); assert s2==sr; i=int(t0*sr); out[i:i+len(a)]+=a[:n-i]
  def lp(x,k): return np.convolve(x,np.ones(k)/k,'same')
  def bell(t0,f,amp,dec=0.6):
    i=int(t0*sr); k=np.arange(int(dec*3*sr)); k=k[:n-i]; out[i:i+len(k)]+=amp*np.sin(2*np.pi*f*k/sr)*np.exp(-k/sr/dec)*(1+0.3*np.sin(2*np.pi*f*2.01*k/sr))
  r2=np.random.default_rng(5)
  def whoosh(t0,d):
    i0=int(t0*sr); L=int(d*sr); tt=np.arange(L)/sr; w=rng.normal(0,1,L)-lp(rng.normal(0,1,L),3); out[i0:i0+L]+=0.12*w*np.sin(np.pi*tt/d)**2
  # 픽시 반짝임(작은 방울 여럿), 앉을 때까지
  for t0 in np.arange(0.1,29.3,0.23): bell(t0+r2.uniform(0,0.12),r2.choice([2637,3136,3520,4186]),0.022,0.18)
  whoosh(6.95,0.7); whoosh(16.95,1.7)
  # 7.6~9.4 손잡이 그리기: 오르는 소리 + 반짝임
  i0=int(7.6*sr); L=int(1.9*sr); tt=np.arange(L)/sr; f=330+220*tt/1.9; ph=2*np.pi*np.cumsum(f)/sr
  out[i0:i0+L]+=0.07*np.sin(ph)*np.minimum(1,tt/0.2)*np.minimum(1,(1.9-tt)/0.3)
  for t0 in np.arange(7.65,9.4,0.1): bell(t0,r2.choice([1760,2093,2349]),0.02,0.15)
  bell(9.4,2093,0.08,0.4); bell(9.48,3136,0.06,0.4)
  # 29.3 병뚜껑에 앉음: 방울 내림
  for j,f in enumerate((3136,2637,2093,1568)): bell(29.3+j*0.09,f,0.1,0.5)
  # 문이 빛나는 웅 소리, 29.3부터 부풀고 31.3초 뒤 정적
  i1=int(31.3*sr); tt=np.arange(i1)/sr; sw=np.where(tt<29.3,0.35,0.35+0.65*np.clip((tt-29.3)/1.6,0,1))
  out[:i1]+=0.07*sw*(np.sin(2*np.pi*110*tt)+0.5*np.sin(2*np.pi*165*tt))*np.minimum(1,tt/0.5)*np.minimum(1,(i1/sr-tt)/0.15)
  out[int(31.3*sr):]=0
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
