from PIL import Image,ImageDraw,ImageFont
import json,os,datetime,sys
S=sys.argv[1]
cat={'Underwear':'속옷','Gown/Robe':'드레스','Shirt/T-shirt/Sweater':'상의','Uniform/Armor':'제복','Pants':'바지','Skirt':'치마'}
E={str(a['nid']):a for a in json.load(open(S+'/dl/cloth.json'))}
ids=sorted([f[:-5] for f in os.listdir(S+'/fitc') if f[:-5].isdigit()],key=int)
f=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',17)
per=35;L=[];c=5;cw=216;ih=216;ch=ih+26
ts=(datetime.datetime.now(datetime.timezone.utc)+datetime.timedelta(hours=9)).strftime('%Y%m%d_%H%M%S')
for k,i in enumerate(ids):
    lab='%s%02d'%('ABCDEFGHIJ'[k//per],k%per+1);L.append(f"{lab} {i} {cat[E[i]['category']]} {E[i]['title']}")
open(S+'/clothlab.txt','w').write('\n'.join(L))
out=[]
for s in range(0,len(ids),per):
    sub=L[s:s+per];r=(len(sub)+c-1)//c;im=Image.new('RGB',(1080,r*ch),'white');d=ImageDraw.Draw(im)
    for k,row in enumerate(sub):
        lab,i,ct=row.split(' ')[:3];x,y=(k%c)*cw,(k//c)*ch
        for j,yw in enumerate((0,180)):
            t=Image.open(f'{S}/cshots/{i}_{yw}.png').crop((0,0,240,480)).resize((108,216));im.paste(t,(x+j*108,y))
        d.text((x+4,y+ih+2),f'{lab} {ct}',fill='black',font=f)
    p=f'{S}/kay_cloth{len(ids)}_{chr(65+s//per)}_{ts}.jpg';im.save(p,quality=85);out.append(p)
print('\n'.join(out))
