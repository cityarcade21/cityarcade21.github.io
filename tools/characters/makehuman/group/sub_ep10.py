# 10화 "둘째 문" 세로 영상 합치기(2026-12-13 감독10, sub_ep9.py를 늘림. 흰빛 컷·노크·케이 목소리)(sub_ep2.py를 늘림) (2026-12-12 촬영5): 그림 1080×1400 + 아래 검은 칸(자막은 쇼츠 글자 안전 영역 y 1420~1550, x 60~890)
# 자막: 말하는 만큼만 몇 단어씩, 이름 없음, 프랑스어는 영어 해석만(사용자 선택). 소리: 목소리 + 불길·연기·전구 지직(직접 합성), 끝 2초 정적
# python3 sub_ep1.py frames <그림 접두어> <목소리 폴더> <meta.json> <출력 폴더>   → <출력>/f_00000.png… + audio.wav
# python3 sub_ep1.py board <meta.json> <출력.jpg> <그림1.png>:<초> ...            → 시안(세로 화면 그대로 줄여 나란히)
import json,sys,glob,os,math
import numpy as np, soundfile as sf
from PIL import Image,ImageDraw,ImageFont
W,H,PH=1080,1920,1400
CH={0:['Take you how?'],1:['Carry me.','In your hand.'],2:['It could be a trick.'],3:['Everything down here','is a trick.'],4:['Fine.','Come here.'],5:['Hey.',"It's you."],6:['Now, the key.'],7:['Second door.','Second try.'],8:["It's opening!"],9:['Up.','Everyone.','Now.'],10:["We're back.",'Same room.'],11:["My tiara's gone."],12:['Then someone took it.'],13:["Someone's behind",'the door.'],14:['Kay.','Let me out.'],15:["That's my voice."],16:['Now you know','how I got here.']}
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
UP0=None
def sm(x): x=min(max(x,0),1); return x*x*(3-2*x)
def compose(pic,t,CK):
  p=Image.open(pic).convert('RGB').resize((W,PH)); w=0 if UP0 is None else (sm((t-(UP0-0.6))/0.6) if t<UP0 else 1-sm((t-UP0)/1.0))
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
    if '_vo' in fn or '_kw' in fn:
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
  V=meta['ev']; A0,A1,K0,U0,KN=V['AMB0'],V['AMB1'],V['KEY0'],V['UP0'],V['KN']
  L=n; tt=np.arange(L)/sr; w=lp(rng.normal(0,1,L),6)-lp(rng.normal(0,1,L),60); out+=0.015*w*np.minimum(1,tt/0.5)   # 바람
  dn=tt<U0; out+=dn*0.07*(lp(rng.normal(0,1,L),3)-lp(rng.normal(0,1,L),30))*np.minimum(1,tt/0.3)*(1+0.5*np.sin(2*np.pi*0.9*tt))*np.clip((U0-tt)/0.6,0,1)   # 화로 불(아래만)
  out+=(~dn)*0.022*(np.sin(2*np.pi*73*tt)+0.5*np.sin(2*np.pi*110*tt))*np.clip((tt-U0)/0.5,0,1)   # 위층 바닥 문 웅웅
  for t0 in np.arange(0.3,meta["dur"]-0.5,0.33): bell(t0+r2.uniform(0,0.1),r2.choice([2637,3136,3520,4186]),0.007,0.16)   # 픽시 방울
  for t0 in np.arange(A1,meta["dur"]-0.5,0.37): bell(t0+r2.uniform(0,0.1),r2.choice([1046,1318,1568]),0.009,0.22)   # 어깨 위 주황 빛
  for t0,t1,k in meta['lines']:
    fn=sorted(glob.glob(f'{KK}/l{k:02d}_*.wav'))[0]
    if '_vo' in fn or '_kw' in fn:
      i0=int(t0*sr); L2=int((t1-t0+0.4)*sr); q=np.arange(L2)/sr; out[i0:i0+L2]+=0.035*np.sin(2*np.pi*55*q)*np.minimum(1,q/0.1)*np.clip((t1-t0+0.4-q)/0.3,0,1)
  whoosh(A0,1.1); 
  for j in range(6): bell(A0+0.2+j*0.13,[659,784,880,1046,1318,1568][j],0.03,0.25)   # 소녀가 빛이 되어 날아옴
  bell(K0,1568,0.04,0.4); bell(K0+0.1,2093,0.03,0.5)   # 열쇠
  i0=int((K0+0.4)*sr); L2=int(0.9*sr); q=np.arange(L2)/sr; out[i0:i0+L2]+=0.1*np.sin(2*np.pi*(60+20*q)*q)*np.sin(np.pi*q/0.9)+0.05*lp(rng.normal(0,1,L2),20)*np.sin(np.pi*q/0.9)   # 문 열림
  i0=int((K0+0.8)*sr); q=np.arange(int((U0-K0-0.8)*sr))/sr; out[i0:i0+len(q)]+=0.03*np.sin(2*np.pi*440*q)*(1+0.5*np.sin(2*np.pi*660*q))*np.minimum(1,q/0.8)   # 열린 문 빛
  whoosh(U0-0.7,1.4); i0=int((U0-0.6)*sr); L2=int(1.6*sr); q=np.arange(L2)/sr; out[i0:i0+L2]+=0.05*np.sin(2*np.pi*(300+500*q)*q)*np.sin(np.pi*q/1.6)   # 흰빛으로 오름
  for j in range(3): thud(KN+0.28*j,0.28,90,0.12)   # 노크 세 번
  i0=int((meta["dur"]-0.5)*sr); out[i0:]*=np.linspace(1,0,n-i0)
  m=np.abs(out).max(); out=out/max(m,1)*0.95 if m>0.95 else out
  return out,sr
if sys.argv[1]=='frames':
  pre,KK,meta,od=sys.argv[2:6]; meta=json.load(open(meta)); UP0=meta['ev']['UP0']; CK=chunks(meta); os.makedirs(od,exist_ok=True)
  fs=sorted(glob.glob(pre+'_*.png'),key=lambda f:int(f.rsplit('_',1)[1][:-4]))
  for k,f in enumerate(fs): compose(f,k/24,CK).save(f'{od}/f_{k:05d}.png',compress_level=1)
  a,sr=sound(KK,meta); sf.write(od+'/audio.wav',a,sr); print(len(fs),'frames')
else:
  meta=json.load(open(sys.argv[2])); UP0=meta['ev']['UP0']; CK=chunks(meta); ims=[]
  for x in sys.argv[4:]:
    f,t=x.rsplit(':',1); im=compose(f,float(t),CK); d=ImageDraw.Draw(im); d.text((40,1700),'%.1fs'%float(t),font=ImageFont.truetype(FB.path,44),fill=(140,140,140)); ims.append(im.resize((432,768)))
  cols=5; g=Image.new("RGB",(cols*432+(cols-1)*8,((len(ims)+cols-1)//cols)*776),(40,40,40))
  for i,im in enumerate(ims): g.paste(im,((i%cols)*440,(i//cols)*776))
  g.save(sys.argv[3],quality=88); print(sys.argv[3])
