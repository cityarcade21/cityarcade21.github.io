# 3화 "틈" 세로 영상 합치기(2026-12-12 촬영6에서 새 대본으로 바꿈)(sub_ep2.py를 늘림) (2026-12-12 촬영5): 그림 1080×1400 + 아래 검은 칸(자막은 쇼츠 글자 안전 영역 y 1420~1550, x 60~890)
# 자막: 말하는 만큼만 몇 단어씩, 이름 없음, 프랑스어는 영어 해석만(사용자 선택). 소리: 목소리 + 불길·연기·전구 지직(직접 합성), 끝 2초 정적
# python3 sub_ep1.py frames <그림 접두어> <목소리 폴더> <meta.json> <출력 폴더>   → <출력>/f_00000.png… + audio.wav
# python3 sub_ep1.py board <meta.json> <출력.jpg> <그림1.png>:<초> ...            → 시안(세로 화면 그대로 줄여 나란히)
import json,sys,glob,os,math
import numpy as np, soundfile as sf
from PIL import Image,ImageDraw,ImageFont
W,H,PH=1080,1920,1400
CH={0:['Oh. A handle.'],1:['Great.',"Who's opening it?"],2:['Me.'],3:['Wait!'],4:['No.'],5:['It worked?'],6:['Obviously.'],7:['Gently, Serina!'],8:['That was gentle.'],9:['Cold air!'],10:["There's a whole","room back there."],11:["Don't point at it."],12:['Did that just blink?'],13:['Yes.'],14:['Okay.','Burning it.'],15:["Don't!"],16:["She's going in.",'Without us!'],17:['Then we follow.'],18:['You first.'],19:['Or not.']}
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
  # 픽시 반짝임(작은 방울 여럿), 문틈으로 들어갈 때까지
  for t0 in np.arange(0.1,26.2,0.23): bell(t0+r2.uniform(0,0.12),r2.choice([2637,3136,3520,4186]),0.022,0.18)
  # 0.7~1.6 손잡이 그리기(빠르게)
  i0=int(0.7*sr); L=int(0.95*sr); tt=np.arange(L)/sr; f=330+330*tt/0.95; ph=2*np.pi*np.cumsum(f)/sr
  out[i0:i0+L]+=0.07*np.sin(ph)*np.minimum(1,tt/0.1)*np.minimum(1,(0.95-tt)/0.2)
  bell(1.6,2093,0.08,0.4); bell(1.68,3136,0.06,0.4)
  # 6.0 불씨 날아감(쉭) → 6.7 맞음(톡·지직)
  whoosh(6.65,0.8); i0=int(6.7*sr); L=int(0.7*sr); out[i0:i0+L]+=0.05*rng.normal(0,1,L)*np.linspace(0.3,1,L)
  thud(7.4,0.25,180,0.08); i0=int(7.4*sr); L=int(0.5*sr); out[i0:i0+L]+=0.08*(rng.random(L)<0.02)*rng.normal(0,1,L)*np.exp(-np.arange(L)/sr/0.2)
  # 7.7 손잡이 딸깍 → 8.3 삐걱(문틈)
  for j,t0 in enumerate((7.72,7.8,8.12)): thud(t0,0.3 if j<2 else 0.4,900,0.015)
  i0=int(8.3*sr); L=int(1.0*sr); tt=np.arange(L)/sr; f=420+180*np.sin(tt*9)+120*tt; out[i0:i0+L]+=0.05*np.sign(np.sin(2*np.pi*np.cumsum(f)/sr))*np.sin(np.pi*tt/1.0)*(0.6+0.4*np.sin(tt*40))
  # 13.3~ 문이 더 열림: 삐걱 + 찬바람(쉭 길게, 31.35까지)
  i0=int(13.3*sr); L=int(1.3*sr); tt=np.arange(L)/sr; f=380+150*np.sin(tt*7); out[i0:i0+L]+=0.05*np.sign(np.sin(2*np.pi*np.cumsum(f)/sr))*np.sin(np.pi*tt/1.3)
  i0=int(13.4*sr); i1=int(31.35*sr); L=i1-i0; tt=np.arange(L)/sr; w=lp(rng.normal(0,1,L),6)-lp(rng.normal(0,1,L),60)
  out[i0:i1]+=0.09*w*np.minimum(1,tt/1.2)*(0.7+0.3*np.sin(tt*0.9))
  # 20.6·21.5·29.4 두 눈 깜빡: 낮은 웅
  for t0 in (19.9,21.5,29.4): thud(t0,0.12,70,0.3)
  whoosh(25.0,1.3)
  # 31.35 문이 쾅 → 안에서 픽시가 두드림(막힌 방울) 32.2·32.75
  thud(31.45,0.9,48,0.45); whoosh(31.2,0.3)
  for t0 in (32.1,32.55,33.3): thud(t0,0.3,240,0.05); bell(t0+0.02,1568,0.05,0.15); bell(t0+0.05,2093,0.03,0.12)   # 갇힌 픽시가 두드림
  # 문이 빛나는 웅 소리, 쾅까지
  i1=int(31.45*sr); tt=np.arange(i1)/sr
  out[:i1]+=0.05*(np.sin(2*np.pi*110*tt)+0.5*np.sin(2*np.pi*165*tt))*np.minimum(1,tt/0.5)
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
