import sys,numpy as np
from PIL import Image
src,dst=sys.argv[1],sys.argv[2]; col=np.array([float(x) for x in sys.argv[3].split(",")])
im=Image.open(src).convert("RGBA"); im.thumbnail((1024,1024)); a=np.asarray(im).astype(float)
l=a[...,:3].mean(2)/255.; m=a[...,3]>20
med=np.median(l[m]) if m.any() else 0.5
t=np.clip(l/med*0.85,0,1.15)
a[...,:3]=t[...,None]*col
Image.fromarray(a.clip(0,255).astype(np.uint8),"RGBA").save(dst)
