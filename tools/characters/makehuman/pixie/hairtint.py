import sys,numpy as np
from PIL import Image
src,out,col,gain=sys.argv[1],sys.argv[2],[int(x) for x in sys.argv[3].split(',')],float(sys.argv[4])
a=np.asarray(Image.open(src).convert('RGBA')).astype(float)
l=a[...,:3].mean(2)/255.;v=l[(a[...,3]>10)&(l>0.02)];l=np.clip(l/np.median(v)*0.5*gain,0,1.3)
a[...,:3]=l[...,None]*np.array(col);r=Image.fromarray(np.clip(a,0,255).astype(np.uint8),'RGBA');r.thumbnail((1024,1024));r.save(out)
