import json,sys,numpy as np,datetime
from PIL import Image,ImageDraw,ImageFont
D=sys.argv[1];F=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc',n)
R=[json.loads(l) for l in open(D+'/sizes.jsonl')]
NM={'kay':'케이','ember':'세리나','bess':'베스','maypark':'메이','midori':'미도리','yujin.json':'유진'}
N=6;cw=520;y0,y1=60,2000;BASE=1960;PAD=300;ft=250
im0=Image.open(D+'/v_front.png').convert('RGB');im=Image.new('RGB',(im0.width,im0.height+2*PAD),(48,48,52));im.paste(im0,(0,PAD));A=np.array(im0).astype(int)
W=cw*N;H=(y1-y0)+ft;out=Image.new('RGB',(W,H),(48,48,52));d=ImageDraw.Draw(out)
for i,(j,r) in enumerate([(j,R[j]) for j in (0,1,2,5,3,4)]):
    diff=np.abs(A[:,j*cw:(j+1)*cw]-np.array([48,48,52])).sum(2)>30;sh=BASE-np.where(diff.any(1))[0].max()
    out.paste(im.crop((j*cw,y0-sh+PAD,(j+1)*cw,y1-sh+PAD)),(i*cw,0))
    cx=i*cw+cw//2;y=y1-y0
    d.text((cx,y+4),f"{i+1}. {NM[r['id']]}",font=F(60),fill='white',anchor='ma')
    d.text((cx,y+76),f"{r['height_cm']:.0f}cm · 약 {r['weight_kg']:.0f}kg",font=F(46),fill=(255,230,150),anchor='ma')
    d.text((cx,y+134),f"{r['bust_in']}-{r['underbust_in']}-{r['waist_in']}-{r['hip_in']}",font=F(44),fill='white',anchor='ma')
    d.text((cx,y+192),"가슴-밑가슴-허리-엉덩이(인치)",font=F(28),fill=(190,190,190),anchor='ma')
n=D+'/body6_front_'+datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9))).strftime('%Y%m%d_%H%M%S')+'.jpg'
out.save(n,quality=90);print(n)
out.resize((W//3,H//3)).save(D+'/_chk.jpg',quality=80)
