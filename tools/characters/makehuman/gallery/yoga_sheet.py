import sys
from PIL import Image, ImageDraw, ImageFont
src,out,a,b=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4])
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',22)
ids=list(range(a,b+1)); c=4; r=(len(ids)+c-1)//c; t_=270
sh=Image.new('RGB',(c*t_,r*t_),'white'); d=ImageDraw.Draw(sh)
for k,i in enumerate(ids):
  t=Image.open(f'{src}_{i:04d}.png').convert('RGB').resize((t_,t_)); x,y=(k%c)*t_,(k//c)*t_; sh.paste(t,(x,y))
  d.rectangle((x+4,y+4,x+(46 if i>9 else 34),y+32),fill='black'); d.text((x+9,y+6),str(i),fill='white',font=f)
sh.save(out,quality=85)
