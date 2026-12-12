# 4화 "노크" 세로 영상 합치기(2026-12-12 촬영6, sub_ep3.py를 늘림)(sub_ep2.py를 늘림) (2026-12-12 촬영5): 그림 1080×1400 + 아래 검은 칸(자막은 쇼츠 글자 안전 영역 y 1420~1550, x 60~890)
# 자막: 말하는 만큼만 몇 단어씩, 이름 없음, 프랑스어는 영어 해석만(사용자 선택). 소리: 목소리 + 불길·연기·전구 지직(직접 합성), 끝 2초 정적
# python3 sub_ep1.py frames <그림 접두어> <목소리 폴더> <meta.json> <출력 폴더>   → <출력>/f_00000.png… + audio.wav
# python3 sub_ep1.py board <meta.json> <출력.jpg> <그림1.png>:<초> ...            → 시안(세로 화면 그대로 줄여 나란히)
import json,sys,glob,os,math
import numpy as np, soundfile as sf
from PIL import Image,ImageDraw,ImageFont
W,H,PH=1080,1920,1400
CH={0:["She's knocking."],1:['So knock back.'],2:['Stand back.'],3:['Not again!'],4:['It ate my fire.'],5:['It wants more.'],6:['Of course it does.'],7:['Then give it','something else.'],8:['Like what?'],9:['Something pretty.'],10:['She brought a friend.'],11:['Great.','Two of them.'],12:['Get it off me.'],13:['It likes you.'],14:['Fine.','One minute.'],15:['So.',"Who's going in?"],16:['Oh, come on.']}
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
    a,s2=sf.read(sorted(glob.glob(f'{KK}/l{k:02d}_*.wav'))[0]); assert s2==sr; i=int(t0*sr); out[i:i+len(a)]+=a[:n-i]
  def lp(x,k): return np.convolve(x,np.ones(k)/k,'same')
  def bell(t0,f,amp,dec=0.6):
    i=int(t0*sr); k=np.arange(int(dec*3*sr)); k=k[:n-i]; out[i:i+len(k)]+=amp*np.sin(2*np.pi*f*k/sr)*np.exp(-k/sr/dec)*(1+0.3*np.sin(2*np.pi*f*2.01*k/sr))
  r2=np.random.default_rng(5)
  def whoosh(t0,d):
    i0=int(t0*sr); L=int(d*sr); tt=np.arange(L)/sr; w=rng.normal(0,1,L)-lp(rng.normal(0,1,L),3); out[i0:i0+L]+=0.12*w*np.sin(np.pi*tt/d)**2
  def thud(t0,amp,f=55,dec=0.35):
    i=int(t0*sr); k=np.arange(int(dec*4*sr)); k=k[:n-i]; e=np.exp(-k/sr/dec); out[i:i+len(k)]+=amp*(np.sin(2*np.pi*f*k/sr*(1+0.4*e))*e+0.5*lp(rng.normal(0,1,len(k)),9)*np.exp(-k/sr/0.06))
  # 0~1.3 안에서 픽시가 두드림
  for t0 in (0.3,0.75,1.25): thud(t0,0.3,240,0.05); bell(t0+0.02,1568,0.05,0.15)
  # 3.7 손바닥에 불 붙음 → 4.8~6.4 불길(으르렁) → 5.9 문이 꿀꺽(낮게 내려가는 소리)
  i0=int(4.8*sr); L=int(1.8*sr); tt=np.arange(L)/sr; w=lp(rng.normal(0,1,L),4)-lp(rng.normal(0,1,L),40)
  out[i0:i0+L]+=0.25*w*np.minimum(1,tt/0.08)*np.clip((1.8-tt)/0.4,0,1)*(1+0.4*(rng.random(L)<0.004))
  i0=int(5.8*sr); L=int(0.7*sr); tt=np.arange(L)/sr; f=180-130*tt/0.7; out[i0:i0+L]+=0.25*np.sin(2*np.pi*np.cumsum(f)/sr)*np.sin(np.pi*tt/0.7)
  thud(6.45,0.35,60,0.25)
  # 8.2~16.6 주황 문이 웅웅
  i0=int(8.2*sr); i1=int(16.6*sr); tt=np.arange(i1-i0)/sr; out[i0:i1]+=0.05*(np.sin(2*np.pi*98*tt)+0.5*np.sin(2*np.pi*147*tt))*np.minimum(1,tt/0.6)*(0.8+0.2*np.sin(tt*5))
  # 14.4 티아라 반짝 → 15.2~16.4 빛줄기(오르는 소리) → 16.2 손잡이 철컥 → 16.6 문 활짝(쉭·삐걱) + 찬바람
  for j,f in enumerate((2637,3136,3951)): bell(14.45+j*0.07,f,0.06,0.4)
  i0=int(15.2*sr); L=int(1.2*sr); tt=np.arange(L)/sr; f=440+660*tt/1.2; out[i0:i0+L]+=0.06*np.sin(2*np.pi*np.cumsum(f)/sr)*np.minimum(1,tt/0.1)
  for t0 in (16.25,16.4,16.55): thud(t0,0.35,900,0.015)
  whoosh(16.6,1.2); i0=int(16.6*sr); L=int(1.0*sr); tt=np.arange(L)/sr; f=380+150*np.sin(tt*7); out[i0:i0+L]+=0.05*np.sign(np.sin(2*np.pi*np.cumsum(f)/sr))*np.sin(np.pi*tt/1.0)
  i0=int(16.8*sr); i1=int(33.8*sr); L=i1-i0; tt=np.arange(L)/sr; w=lp(rng.normal(0,1,L),6)-lp(rng.normal(0,1,L),60); out[i0:i1]+=0.06*w*np.minimum(1,tt/1.0)
  # 픽시 방울(17.3~), 주황 빛 낮은 방울(18.2~, 세리나 어깨에 앉으면 26.8에 끝)
  for t0 in np.arange(17.3,33.6,0.27): bell(t0+r2.uniform(0,0.1),r2.choice([2637,3136,3520,4186]),0.018,0.18)
  for t0 in np.arange(18.2,26.8,0.31): bell(t0+r2.uniform(0,0.1),r2.choice([1046,1318,1568]),0.022,0.22)
  for j,f in enumerate((1568,1318,1046)): bell(26.8+j*0.08,f,0.06,0.4)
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
