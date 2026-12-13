import sys,glob
from PIL import Image,ImageDraw
fs=sorted(glob.glob(sys.argv[1]+'/p_*.jpg'),key=lambda f:float(f.split('p_')[1][:-4]));W=int(sys.argv[3]) if len(sys.argv)>3 else 180;H=W*16//9;c=5
g=Image.new('RGB',(W*c,H*((len(fs)+c-1)//c)),'black');d=ImageDraw.Draw(g)
for i,f in enumerate(fs):
  im=Image.open(f).resize((W,H));g.paste(im,((i%c)*W,(i//c)*H));d.text(((i%c)*W+4,(i//c)*H+4),f.split('p_')[1][:-4]+'s',fill='yellow')
g.save(sys.argv[2],quality=85)
