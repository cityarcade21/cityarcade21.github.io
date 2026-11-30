
import json,sys
from PIL import Image, ImageDraw, ImageFont
tag,folder,out=sys.argv[1],sys.argv[2],sys.argv[3]
G=json.load(open(f'trailer/gaze_{tag}.json'));f=ImageFont.load_default(size=22);tiles=[]
who={1:'her',3:'man',6:'walk'}
SH=[0,60,135,195,240,300,360,450];MAP=[0,1,2,3,5,6,9]
for k in sorted(G,key=int):
    i=int(k);si=max(j for j in range(7) if SH[j]<=i);w=who.get(MAP[si]);d=G[k].get(w) if w else None
    if not d or not d['vis']:continue
    im=Image.open(f'trailer/{folder}/f{i:03d}.jpg');W,H=im.size;r=int(min(430,max(90,300/d['dist'])));cx,cy=d['sx']*W,d['sy']*H
    c=im.crop((int(cx-r),int(cy-r*.9),int(cx+r),int(cy+r*1.1))).resize((320,320),Image.LANCZOS);dr=ImageDraw.Draw(c)
    dr.rectangle([0,262,320,320],fill=(0,0,0));dr.text((6,264),f"{i/30:.1f}s {w}  eye-cam {d['eyeToCam']}",font=f,fill=(255,220,90));dr.text((6,290),f"head-cam {d['headToCam']}  eye-head {d['eyeVsHead']}",font=f,fill=(200,200,200))
    tiles.append(c)
cols=7;rows=(len(tiles)+cols-1)//cols;o=Image.new('RGB',(cols*320,rows*320))
for n,c in enumerate(tiles):o.paste(c,((n%cols)*320,(n//cols)*320))
o.save(out);print(len(tiles),{k:v for k,v in list(G.items())[:1]})
