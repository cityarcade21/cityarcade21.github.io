# python3 osheet.py <사진폴더> <list.json> <라벨ko파일> <출력> <한국시간> <접두사>
import sys,json
from PIL import Image,ImageDraw,ImageFont
S,lj,lab,out,ts,pre=sys.argv[1:7]
F='/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc';FB=ImageFont.truetype(F,46);FS=ImageFont.truetype(F,32)
K={}
for l in open(lab):
  a,rest=l.rstrip('\n').split(' ',1);num,rest=rest.split(' ',1);grp,nm=rest.split('|',1);K[a]=(num,grp,nm)
items=[]
for x in json.load(open(lj)):
  lb=x['name'].split()[0]
  if lb in K: items.append((lb,K[lb][2],K[lb][1],x['id']))
P=2;n=0
for i in range(0,len(items),P):
  g=Image.new('RGB',(1080,1920),'#eee');d=ImageDraw.Draw(g)
  for k,(lb,nm,grp,fid) in enumerate(items[i:i+P]):
    y=k*960;d.rectangle((0,y,1080,y+954),fill='white')
    d.text((24,y+8),lb,fill='#c00',font=FB);d.text((24+d.textlength(lb,font=FB)+24,y+8),nm,fill='black',font=FB)
    t=f'{grp} · ?outfit={fid}';d.text((24,y+68),t,fill='#777',font=FS)
    for j in range(4):
      try:b=Image.open(f'{S}/{fid}_{j}.png').crop((55,40,335,844)).resize((262,752));g.paste(b,(8+j*268,y+120))
      except Exception: d.text((40+j*268,y+400),'없음',fill='red',font=FB)
  n+=1;g.save(f'{out}/{pre}{n:03d}_{ts}.jpg',quality=85)
print(n,len(items))
