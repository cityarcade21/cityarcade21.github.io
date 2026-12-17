import sys,numpy as np
from PIL import Image, ImageFilter
src,out,col=sys.argv[1],sys.argv[2],[int(x) for x in sys.argv[3].split(',')]
a=np.asarray(Image.open(src).convert('L').filter(ImageFilter.GaussianBlur(10))).astype(float)/255.
v=a[a>0.03]; l=np.clip(a/np.median(v)*0.85,0.5,1.15)
im=Image.fromarray(np.clip(l[...,None]*np.array(col),0,255).astype(np.uint8)); im.thumbnail((1024,1024)); im.save(out,quality=92)
