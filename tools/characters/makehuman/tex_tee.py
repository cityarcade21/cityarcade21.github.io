# White T-shirt from the CC0 female_casualsuit02 texture (logo removed, fabric shading kept).
import sys,numpy as np
from PIL import Image
S,OUT=sys.argv[1],sys.argv[2]
a=np.asarray(Image.open(S+"/clothes/female_casualsuit02/female_casualsuit02_diffuse.png").convert("RGB")).astype(float)
H,W,_=a.shape
y0,y1,x0,x1=int(.13*H),int(.40*H),int(.69*W),int(.91*W)
plain=a[int(.20*H):int(.34*H),int(.60*W):int(.68*W)]
a[y0:y1,x0:x1]=np.tile(plain,(3,4,1))[:y1-y0,:x1-x0]
lum=a.mean(2)/255.
yy,xx=np.mgrid[0:H,0:W]/np.array([H,W])[:,None,None]
shirt=(yy<.42)|((xx>.72)&(yy>.56)&(yy<.90))
ls=lum/np.median(lum[shirt])
white=np.array([243,242,239])
out=np.clip(0.9+0.1*(ls-1),0.75,1.04)[...,None]*white
im=Image.fromarray(np.clip(out,0,255).astype(np.uint8)); im.thumbnail((1024,1024)); im.save(OUT+"/tee.jpg",quality=92); print("ok")
