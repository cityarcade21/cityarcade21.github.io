import sys,os
from PIL import Image,ImageDraw,ImageFont
S,lab,out,ts=sys.argv[1:5]
FB=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',44);FS=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',30)
items=[('기준','조절값 없는 케이','','base')]
for l in open(lab):
  num,rest=l.rstrip('\n').split(' ',1);grp,nm=rest.split('|');items.append((num,nm,grp,num))
P=3;n=0
for i in range(0,len(items),P):
  g=Image.new('RGB',(1080,1920),'#f2f2f2');d=ImageDraw.Draw(g)
  for k,(num,nm,grp,fid) in enumerate(items[i:i+P]):
    y=k*640;d.rectangle((0,y,1080,y+636),fill='white')
    d.text((24,y+8),num,fill='#c00',font=FB);d.text((24+len(num)*30+30,y+8),nm,fill='black',font=FB)
    tw=d.textlength(grp,font=FS);d.text((1056-tw,y+18),grp,fill='#777',font=FS)
    try:
      h=Image.open(f'{S}/{fid}_h.png').crop((40,330,370,730)).resize((440,533));g.paste(h,(10,y+80))
      for j,v in enumerate('fsb'):
        b=Image.open(f'{S}/{fid}_{v}.png').crop((95,40,315,844)).resize((184,672));b=b.resize((150,548))
        g.paste(b,(470+j*200,y+80))
    except Exception as e: d.text((40,y+300),'사진 없음',fill='red',font=FB)
  n+=1;g.save(f'{out}/몸조절_{n:03d}_{items[i][0]}-{items[min(i+P,len(items))-1][0]}_{ts}.jpg',quality=85)
print(n)
