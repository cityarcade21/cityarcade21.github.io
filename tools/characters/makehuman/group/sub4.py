import json,numpy as np,soundfile as sf,glob,os
from PIL import Image,ImageDraw,ImageFont
import sys
G=sys.argv[1]; KK=sys.argv[2]   # G = 작업 폴더(meta4.json·fr/ 있는 곳), KK = 목소리 폴더(lines.json·l*.wav)
m=json.load(open(G+'/meta4.json')); L=json.load(open(KK+'/lines.json')); FPS=24
SR=24000; n=int(m['dur']*SR); mix=np.zeros(n)
for t0,t1,idx in m['lines']:
  f=sorted(glob.glob(f'{KK}/l{idx:02d}_*.wav'))[0]; a,sr=sf.read(f); s=int(t0*SR); mix[s:s+len(a)]+=a[:n-s]
mix=mix/np.abs(mix).max()*0.9; sf.write(G+'/voice4.wav',mix,SR)
NAME={'kay':'Kay','bess':'Bess','dd':'Deepdark','se':'Serena'}
EN={0:"Last night I saw strange lights in the forest. First blue, then green... and they whispered.",
    2:"They said my name. Very quietly. How delightful.",
    5:"That cat stole my tiara yesterday! I searched everywhere in the whole castle.",
    7:"Oh no. Nyx has thrown a party in the forest. With my jewels!",
    9:"Of course. I'll bring the cake."}
D='/usr/share/fonts/truetype/dejavu/'
fb=ImageFont.truetype(D+'DejaVuSans-Bold.ttf',34); fn=ImageFont.truetype(D+'DejaVuSans.ttf',34); fi_=ImageFont.truetype(D+'DejaVuSans.ttf',29)
PH=300; cuts=m['cuts']+[m['dur']+1]
def wrap(d,txt,font,W,first=0):
  rows=[];row=''
  for wd in txt.split(' '):
    tr=(row+' '+wd).strip()
    if d.textlength(tr,font=font)+(first if not rows else 0)>W and row: rows.append(row); row=wd
    else: row=tr
  rows.append(row); return rows
os.makedirs(G+'/fs',exist_ok=True)
files=[f'{G}/fr/a_{i}.png' for i in range(700)]+[f'{G}/fr/b_{i}.png' for i in range(667)]
for k,f in enumerate(files):
  t=k/FPS; im=Image.new('RGB',(1080,1080+PH),'white'); im.paste(Image.open(f).convert('RGB'),(0,0))
  d=ImageDraw.Draw(im)
  cur=[idx for t0,t1,idx in m['lines'] if cuts[idx]<=t<cuts[idx+1] and t>=t0-0.3]
  if cur:
    idx=cur[0]; who=L[idx][0]; name=NAME[who]+':'; nw=d.textlength(name+' ',font=fb)
    rows=wrap(d,L[idx][2],fn,1000,nw); y=1080+28
    d.text((40,y),name,font=fb,fill=(0,0,0))
    for r_,r in enumerate(rows):
      d.text((40+(nw if r_==0 else 0),y),r,font=fn,fill=(0,0,0)); y+=46
    if idx in EN:
      y+=10
      for r in wrap(d,EN[idx],fi_,1000): d.text((40,y),'' + r,font=fi_,fill=(90,90,90)); y+=40
    assert y<1080+PH,(idx,y)
  im.save(f'{G}/fs/f_{k:04d}.jpg',quality=93)
print('ok')
