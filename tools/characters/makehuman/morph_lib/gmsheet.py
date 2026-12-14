import sys,os
from PIL import Image,ImageDraw,ImageFont
S,lab,out,ts=sys.argv[1:5]
L=[l.rstrip('\n').split(' ',3) for l in open(lab)]
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',17);F2=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
def cell(id):
  c=Image.new('RGB',(360,320),'white')
  try:
    h=Image.open(f'{S}/{id}_h.png').crop((40,330,370,730)).resize((120,145))
    f=Image.open(f'{S}/{id}_f.png').crop((75,40,315,844)).resize((80,268))
    s=Image.open(f'{S}/{id}_s.png').crop((75,40,315,844)).resize((80,268))
    c.paste(h,(0,110));c.paste(f,(130,50));c.paste(s,(225,50))
  except Exception as e: ImageDraw.Draw(c).text((10,150),'no image',fill='red',font=F)
  return c
items=[['base','','','Kay (no morph)']]+[l for l in L if os.path.exists(f'room1009/outfits/mhm/{l[0]}.json')]
miss=[l[0] for l in L if not os.path.exists(f'{S}/{l[0]}_f.png')];print('missing',len(miss),' '.join(miss))
P=20;n=0
for i in range(0,len(items),P):
  g=Image.new('RGB',(4*370,5*330),'#ddd');d=ImageDraw.Draw(g)
  for k,it in enumerate(items[i:i+P]):
    x,y=(k%4)*370+5,(k//4)*330+5;g.paste(cell(it[0]),(x,y))
    d.text((x+6,y+4),it[0],fill='#c00',font=F);nm=it[3].split('|')[-1].strip()
    grp=it[3].split('|')[0].strip()
    d.text((x+70,y+4),nm[:34],fill='black',font=F2);d.text((x+70,y+22),grp[:36],fill='#666',font=F2)
  n+=1;g.save(f'{out}/morph_{n:02d}_{items[i][0]}-{items[min(i+P,len(items))-1][0]}_{ts}.jpg',quality=82)
print(n)
