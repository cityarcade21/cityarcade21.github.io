# 2화 세로 영상 합치기(sub_ep1.py를 늘림) (2026-12-12 촬영4): 그림 1080×1400 + 아래 검은 칸(자막은 쇼츠 글자 안전 영역 y 1420~1550, x 60~890)
# 자막: 말하는 만큼만 몇 단어씩, 이름 없음, 프랑스어는 영어 해석만(사용자 선택). 소리: 목소리 + 불길·연기·전구 지직(직접 합성), 끝 2초 정적
# python3 sub_ep1.py frames <그림 접두어> <목소리 폴더> <meta.json> <출력 폴더>   → <출력>/f_00000.png… + audio.wav
# python3 sub_ep1.py board <meta.json> <출력.jpg> <그림1.png>:<초> ...            → 시안(세로 화면 그대로 줄여 나란히)
import json,sys,glob,os,math
import numpy as np, soundfile as sf
from PIL import Image,ImageDraw,ImageFont
W,H,PH=1080,1920,1400
CH={0:["There.","That's her."],1:['Hold still.'],2:['No. No fire.'],3:['A door.',"She's showing us a door."],4:['Or a trap.'],5:['Both.']}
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
  # 픽시 나타남: 방울 소리 오름
  for j,f in enumerate((1568,2093,2637,3136)): bell(0.8+j*0.09,f,0.12,0.5)
  # 날아다니는 동안 반짝임(작은 방울 여럿)
  r2=np.random.default_rng(5)
  for t0 in np.arange(1.3,16.2,0.23): bell(t0+r2.uniform(0,0.12),r2.choice([2637,3136,3520,4186]),0.025,0.18)
  # 13.9~15.2 휙 날아감
  i0=int(13.9*sr); L=int(1.3*sr); tt=np.arange(L)/sr; w=rng.normal(0,1,L)-lp(rng.normal(0,1,L),3); out[i0:i0+L]+=0.12*w*np.sin(np.pi*tt/1.3)**2
  # 16.4~19.6 문 그리기: 낮게 오르는 소리 + 반짝임
  i0=int(16.4*sr); L=int(3.4*sr); tt=np.arange(L)/sr; f=220+110*tt/3.4; ph=2*np.pi*np.cumsum(f)/sr
  out[i0:i0+L]+=0.08*np.sin(ph)*np.minimum(1,tt/0.3)*np.minimum(1,(3.4-tt)/0.4)
  for t0 in np.arange(16.5,19.6,0.12): bell(t0,r2.choice([1760,2093,2349]),0.02,0.15)
  # 문이 빛나는 동안 낮은 웅 소리, 31초부터 부풀고 33.3초 뒤 정적
  i0=int(19.6*sr); i1=int(33.3*sr); L=i1-i0; tt=np.arange(L)/sr; sw=np.where(tt<11.4,0.35,0.35+0.65*np.clip((tt-11.4)/2.0,0,1))
  out[i0:i1]+=0.07*sw*(np.sin(2*np.pi*110*tt)+0.5*np.sin(2*np.pi*165*tt))*np.minimum(1,tt/0.5)*np.minimum(1,(L/sr-tt)/0.15)
  out[int(33.3*sr):]=0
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
