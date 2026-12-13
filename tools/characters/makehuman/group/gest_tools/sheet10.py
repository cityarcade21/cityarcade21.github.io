# sheet10.py <이름> [동작 이름들(쉼표)] : 동작마다 한 줄(두 사람 × c r l s h = 10칸), 10줄씩 묶음 <이름>_g<k>.jpg
import sys,json,re
from PIL import Image,ImageDraw,ImageFont
n=sys.argv[1];I=json.load(open(n+'.json.idx'));LG=open(n+'.log').read().splitlines()
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',15);F2=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',22)
rows={}
for k,(g,w,c) in enumerate(I): rows.setdefault(g,[]).append(k)
names=list(rows) if len(sys.argv)<3 else sys.argv[2].split(',')
TW,TH=170,220
def flag(l):
  b=list(map(int,re.findall(r'bend (\d+)',l)));p=list(map(float,re.findall(r'pen ([\d.]+)',l)));return max(b),max(p)
outs=[]
for s in range(0,len(names),10):
  part=names[s:s+10];o=Image.new('RGB',(150+TW*10,TH*len(part)),'white');d=ImageDraw.Draw(o)
  for r,g in enumerate(part):
    gi=list(rows).index(g)+1;d.text((4,r*TH+8),f"{gi}",fill='black',font=F2);d.text((4,r*TH+40),g,fill='black',font=F)
    for c,k in enumerate(rows[g]):
      im=Image.open(f'{n}/{n}_{k}.png').convert('RGB').resize((TW,TH));dd=ImageDraw.Draw(im);b,p=flag(LG[k])
      col='red' if b>50 or p>1.5 else 'yellow';dd.rectangle((0,0,TW,18),fill=(0,0,0));dd.text((2,1),f"{k+1} w{b} p{p:.1f}",fill=col,font=F)
      o.paste(im,(150+c*TW,r*TH))
  fn=f'{n}_g{s//10}.jpg';o.save(fn,quality=80);outs.append(fn)
print(' '.join(outs))
