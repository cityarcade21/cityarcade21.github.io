# skirt_strip.js가 부르는 붙이기(몸짓마다 한 줄)
import sys
from PIL import Image,ImageDraw
out,N,pre,rows=sys.argv[1],int(sys.argv[2]),sys.argv[3],sys.argv[4].split(',')
D=(sys.argv[5] if len(sys.argv)>5 else '/tmp')+'/'
ims=[[Image.open(f'{D}f_{pre}_{g}_{i}.png') for i in range(N)] for g in rows]
w,h=ims[0][0].size;s=0.6;w2,h2=int(w*s),int(h*s)
c=Image.new('RGB',(w2*N,h2*len(rows)),'white');d=ImageDraw.Draw(c)
for r,row in enumerate(ims):
  for i,im in enumerate(row):c.paste(im.convert('RGB').resize((w2,h2)),(i*w2,r*h2))
  d.text((4,r*h2+4),rows[r],fill='yellow')
c.save(out)
