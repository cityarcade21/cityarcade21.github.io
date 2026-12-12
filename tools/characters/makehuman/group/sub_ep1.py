# 1화 세로 영상 합치기 (2026-12-12 촬영4): 그림 1080×1400 + 아래 검은 칸(자막은 쇼츠 글자 안전 영역 y 1420~1550, x 60~890)
# 자막: 말하는 만큼만 몇 단어씩, 이름 없음, 프랑스어는 영어 해석만(사용자 선택). 소리: 목소리 + 불길·연기·전구 지직(직접 합성), 끝 2초 정적
# python3 sub_ep1.py frames <그림 접두어> <목소리 폴더> <meta.json> <출력 폴더>   → <출력>/f_00000.png… + audio.wav
# python3 sub_ep1.py board <meta.json> <출력.jpg> <그림1.png>:<초> ...            → 시안(세로 화면 그대로 줄여 나란히)
import json,sys,glob,os,math
import numpy as np, soundfile as sf
from PIL import Image,ImageDraw,ImageFont
W,H,PH=1080,1920,1400
CH={0:['Fire!'],1:['Locked in a concrete box','by something','the size of my thumb.','Brilliant.'],2:['That little pest.'],3:['English, Beth.'],4:['No.'],5:["Fire doesn't work.",'We need another way out.']}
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
  def seg(t0,t1): return int(t0*sr),int(t1*sr)
  # 불길: 낮은 우르릉 + 쉭 + 탁탁 튀는 소리
  i0,i1=seg(0.15,2.95); L=i1-i0; tt=np.arange(L)/sr; env=np.minimum(1,tt/0.12)*np.clip((2.95-0.15-tt)/0.35,0,1)
  roar=lp(rng.normal(0,1,L),40); roar/=np.abs(roar).max(); hiss=rng.normal(0,1,L)-lp(rng.normal(0,1,L),6)
  cr=np.zeros(L)
  for _ in range(90): p=rng.integers(0,L-400); cr[p:p+400]+=rng.normal(0,1,400)*np.exp(-np.arange(400)/60)*rng.uniform(0.3,1)
  fire=(0.55*roar*(1+0.3*np.sin(2*np.pi*7*tt))+0.07*hiss+0.12*cr)*env
  out[i0:i1]+=fire*0.45
  # 벽에 부딪힘(0.55초): 둔탁한 쿵 + 퍼짐
  i=int(0.55*sr); k=np.arange(int(0.5*sr)); out[i:i+len(k)]+=0.35*np.sin(2*np.pi*70*k/sr)*np.exp(-k/sr/0.12)+0.12*lp(rng.normal(0,1,len(k)),8)*np.exp(-k/sr/0.25)
  # 연기 걷힘: 약한 쉬익
  i0,i1=seg(2.6,3.7); L=i1-i0; out[i0:i1]+=0.05*(rng.normal(0,1,L)-lp(rng.normal(0,1,L),4))*np.linspace(1,0,L)
  # 전구 지직: 깜빡임 둘레로 웅 소리 + 꺼질 때 탁
  for a,b in ((4.55,5.75),(23.15,24.35)):
    i0,i1=seg(a,b); L=i1-i0; tt=np.arange(L)/sr; e=np.minimum(1,tt/0.08)*np.minimum(1,(L/sr-tt)/0.1)
    hum=sum(np.sin(2*np.pi*f*tt)/(j+1) for j,f in enumerate((100,200,300,400)))*0.06*e
    out[i0:i1]+=hum*(0.6+0.4*(rng.random(L)>0.3))
  for a,b in meta['flick']:
    i=int(a*sr); k=np.arange(int(0.07*sr)); out[i:i+len(k)]+=0.25*rng.normal(0,1,len(k))*np.exp(-k/sr/0.015)
    i=int(b*sr); out[i:i+len(k)]+=0.15*rng.normal(0,1,len(k))*np.exp(-k/sr/0.01)
  out[int(25.0*sr):]=0   # 끝은 정적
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
