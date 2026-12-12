# 픽시의 방 영상: 목소리·손뼉·착지 소리 합치기 + 아래 흰 자막 칸(1080×300, 독일어·스웨덴어는 영어 해석) (2026-12-12 촬영3)
# python3 sub6.py <작업(meta.json, fr/p0_..p2_)> <kk 목소리 폴더> → <작업>/sound.wav, <작업>/fs/f_0000.jpg..
import json,sys,os,glob
import numpy as np,soundfile as sf
from PIL import Image,ImageDraw,ImageFont
G=sys.argv[1]; KK=sys.argv[2]; FPS=24
m=json.load(open(G+'/meta.json')); L=json.load(open(KK+'/lines.json'))
SR=24000; n=int(m['dur']*SR)+SR; mix=np.zeros(n); rng=np.random.default_rng(3)
for t0,t1,idx in m['lines']:
  a,sr=sf.read(sorted(glob.glob(f'{KK}/l{idx:02d}_*.wav'))[0]); s=int(t0*SR); mix[s:s+len(a)]+=a[:n-s]
def put(t,a,g):
  s=int(t*SR); mix[s:s+len(a)]+=g*a[:max(0,n-s)]
tt=np.arange(int(0.09*SR))/SR
for t in m['claps']:   # 손뼉: 짧은 잡음 터짐
  nz=rng.standard_normal(len(tt)); nz=np.convolve(nz,[1,-0.6],'same'); put(t,nz*np.exp(-tt*55),0.16)
tl=np.arange(int(0.25*SR))/SR
for t,h in m['lands']:   # 맨발 착지: 낮은 쿵
  th=np.sin(2*np.pi*(70+40*np.exp(-tl*30))*tl)*np.exp(-tl*22)+0.25*rng.standard_normal(len(tl))*np.exp(-tl*60)
  put(t,th,min(0.5,0.18+h*0.7))
mix=mix/np.abs(mix).max()*0.9; sf.write(G+'/sound.wav',mix[:int(m['dur']*SR)],SR)
NAME={'kay':'Kay','bess':'Bess','dd':'Deepdark','se':'Serena'}
EN={2:"And she left us ten bottles of water. That is either kind... or very, very bad.",3:"Bad.",
    8:"What if we stand on each other's shoulders? Like a tower. I can be the top, I'm the lightest.",
    10:"Pixie is watching. She likes it.",12:"A show? I can do a show! Everybody, jump and clap with me!",13:"Good."}
D='/usr/share/fonts/truetype/dejavu/'
fb=ImageFont.truetype(D+'DejaVuSans-Bold.ttf',34); fn=ImageFont.truetype(D+'DejaVuSans.ttf',34); fi_=ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationSans-Italic.ttf',31)
PH=300
def wrap(d,txt,font,W,first=0):
  rows=[];row=''
  for wd in txt.split(' '):
    tr=(row+' '+wd).strip()
    if d.textlength(tr,font=font)+(first if not rows else 0)>W and row: rows.append(row); row=wd
    else: row=tr
  rows.append(row); return rows
LN=m['lines']
def cur_line(t):
  for k,(t0,t1,idx) in enumerate(LN):
    nxt=LN[k+1][0]-0.3 if k+1<len(LN) else 1e9
    if t0-0.3<=t<min(t1+1.2,nxt): return idx
os.makedirs(G+'/fs',exist_ok=True)
files=[]
for c in range(3): files+=sorted(glob.glob(f'{G}/fr/p{c}_*.png'),key=lambda f:int(f.rsplit('_',1)[1][:-4]))
for k,f in enumerate(files):
  t=k/FPS; im=Image.new('RGB',(1080,1080+PH),'white'); im.paste(Image.open(f).convert('RGB'),(0,0)); d=ImageDraw.Draw(im)
  idx=cur_line(t)
  if idx is not None:
    who=L[idx][0]; name=NAME[who]+':'; nw=d.textlength(name+' ',font=fb); y=1080+28
    d.text((40,y),name,font=fb,fill=(0,0,0))
    for r_,r in enumerate(wrap(d,L[idx][2],fn,1000,nw)): d.text((40+(nw if r_==0 else 0),y),r,font=fn,fill=(0,0,0)); y+=46
    if idx in EN:
      y+=10
      for r in wrap(d,EN[idx],fi_,1000): d.text((40,y),r,font=fi_,fill=(90,90,90)); y+=40
    assert y<1080+PH,(idx,y)
  im.save(f'{G}/fs/f_{k:04d}.jpg',quality=93)
print('ok',len(files))
