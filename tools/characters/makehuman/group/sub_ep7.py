# 7화 "남는 것" 세로 영상 합치기(2026-12-12 촬영8, sub_ep6.py를 늘림. 손바닥 불·티아라 방울·전구 켜짐·바닥 문 열림, 끝은 흰빛으로 덮음)(sub_ep2.py를 늘림) (2026-12-12 촬영5): 그림 1080×1400 + 아래 검은 칸(자막은 쇼츠 글자 안전 영역 y 1420~1550, x 60~890)
# 자막: 말하는 만큼만 몇 단어씩, 이름 없음, 프랑스어는 영어 해석만(사용자 선택). 소리: 목소리 + 불길·연기·전구 지직(직접 합성), 끝 2초 정적
# python3 sub_ep1.py frames <그림 접두어> <목소리 폴더> <meta.json> <출력 폴더>   → <출력>/f_00000.png… + audio.wav
# python3 sub_ep1.py board <meta.json> <출력.jpg> <그림1.png>:<초> ...            → 시안(세로 화면 그대로 줄여 나란히)
import json,sys,glob,os,math
import numpy as np, soundfile as sf
from PIL import Image,ImageDraw,ImageFont
W,H,PH=1080,1920,1400
CH={0:['Nobody panic.'],1:['Better?'],2:['Much better.'],3:['Something','must stay.'],4:['Then something will.'],5:['Your tiara?'],6:['This stays.'],7:['You love that thing.'],8:['I have three more.'],9:['...Accepted.'],10:['Okay.','The key.'],11:['Try the middle.'],12:['Stairs.','Of course.'],13:['Who goes first?'],14:['Not me.'],15:["Well, she's brave."],16:['Fine.','After her.'],17:['Bring the fire girl.'],18:['...Fire girl?']}
WH0,WH1=32.3,33.9   # 끝: 아래 빛이 화면을 덮음(흰색으로 서서히)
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
  ON=15.75
  L=n; tt=np.arange(L)/sr; w=lp(rng.normal(0,1,L),6)-lp(rng.normal(0,1,L),60); out+=0.035*w*np.minimum(1,tt/0.5)   # 찬바람
  i0=int(16.3*sr); tt=np.arange(n-i0)/sr; out[i0:]+=0.012*np.sin(2*np.pi*100*tt)*(1+0.3*np.sin(2*np.pi*0.7*tt))*np.minimum(1,tt/0.3)   # 전구 웅웅(켜진 뒤)
  for t0 in np.arange(0.3,33.0,0.37): bell(t0+r2.uniform(0,0.1),r2.choice([1046,1318,1568]),0.010,0.22)   # 어깨 위 주황 빛
  for t0 in np.arange(0.2,24.4,0.31): bell(t0+r2.uniform(0,0.1),r2.choice([2637,3136,3520,4186]),0.008,0.16)   # 픽시 방울
  tt=np.arange(n)/sr; out+=0.025*(np.sin(2*np.pi*73*tt)+0.5*np.sin(2*np.pi*110*tt))*np.minimum(1,tt/0.5)*(1+1.5*np.clip((tt-19.4)/1.0,0,1))   # 바닥 문 웅웅(열리면 커짐)
  for t0,t1,k in meta['lines']:   # 목소리(vo) 아래 낮은 울림
    fn=sorted(glob.glob(f'{KK}/l{k:02d}_*.wav'))[0]
    if '_vo' in fn:
      i0=int(t0*sr); L2=int((t1-t0+0.4)*sr); q=np.arange(L2)/sr; out[i0:i0+L2]+=0.035*np.sin(2*np.pi*55*q)*np.minimum(1,q/0.1)*np.clip((t1-t0+0.4-q)/0.3,0,1)
  i0=int(2.1*sr); whoosh(2.05,0.4); L2=int(14.4*sr); q=np.arange(L2)/sr; out[i0:i0+L2]+=0.06*(lp(rng.normal(0,1,L2),4)-lp(rng.normal(0,1,L2),40))*np.minimum(1,q/0.1)*np.clip((14.4-q)/0.3,0,1)*(1+0.6*(rng.random(L2)<0.004))   # 손바닥 불 지글
  for j in range(10): bell(7.0+j*0.12,[1568,1760,2093,2349,2637][j%5],0.025,0.3)   # 티아라가 떠오름
  whoosh(9.5,1.8); thud(11.3,0.08,180,0.06); bell(11.32,3136,0.05,0.6)   # 날아가 바닥에 섬
  bell(14.25,784,0.05,1.2); bell(14.3,1175,0.04,1.2)   # Accepted
  for a_ in (15.75,15.93,16.12): thud(a_,0.05,120,0.03); i0=int(a_*sr); out[i0:i0+int(0.06*sr)]+=0.12*rng.normal(0,1,int(0.06*sr))*(rng.random(int(0.06*sr))<0.3)   # 전구 지직 켜짐
  i0=int(19.0*sr); L2=int(0.45*sr); q=np.arange(L2)/sr; f=900-500*q/0.45; out[i0:i0+L2]+=0.06*np.sin(2*np.pi*np.cumsum(f)/sr)*np.minimum(1,q/0.05)   # 열쇠 빛
  i0=int(19.4*sr); L2=int(1.0*sr); q=np.arange(L2)/sr; out[i0:i0+L2]+=0.1*np.sin(2*np.pi*(60+20*q)*q)*np.sin(np.pi*q/1.0)+0.05*lp(rng.normal(0,1,L2),20)*np.sin(np.pi*q)   # 뚜껑 열림(돌 긁힘)
  thud(20.35,0.18,55,0.3)
  for j in range(8): bell(24.4+j*0.1,[4186,3520,3136,2637,2349,2093,1760,1568][j],0.03,0.2)   # 픽시가 아래로
  i0=int(31.8*sr); q=np.arange(n-i0)/sr; out[i0:]+=0.06*np.sin(2*np.pi*220*q)*np.minimum(1,q/1.5)*(1+0.5*np.sin(2*np.pi*330*q))   # 끝 빛 소리
  i0=int(33.6*sr); out[i0:]*=np.linspace(1,0,n-i0)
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
