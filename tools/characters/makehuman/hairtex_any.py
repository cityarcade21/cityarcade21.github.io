import sys,numpy as np
from PIL import Image, ImageFilter
src,out,name=sys.argv[1],sys.argv[2],sys.argv[3]
im=Image.open(src).convert("RGBA").resize((1024,1024),Image.LANCZOS); a=np.asarray(im).astype(float)
l=a[...,:3].mean(2)/255.; m=a[...,3]>60
lo,hi=np.percentile(l[m],3),np.percentile(l[m],97); t=np.clip((l-lo)/(hi-lo),0,1)
# blonde gradient: deep honey -> golden -> pale champagne
stops=np.array([[0.0,(150,108,58)],[0.3,(200,158,92)],[0.65,(234,200,138)],[1.0,(252,236,196)]],dtype=object)
xs=np.array([s[0] for s in stops]); cs=np.array([s[1] for s in stops],float)
rgb=np.stack([np.interp(t,xs,cs[:,k]) for k in range(3)],-1)
o=np.dstack([rgb,a[...,3]])
# bleed colour into transparent pixels to avoid dark fringes
col=Image.fromarray(rgb.clip(0,255).astype(np.uint8)); bl=np.asarray(col.filter(ImageFilter.GaussianBlur(6))).astype(float)
w=(a[...,3]/255.)[...,None]; o[...,:3]=rgb*np.clip(w*4,0,1)+bl*(1-np.clip(w*4,0,1))
Image.fromarray(o.clip(0,255).astype(np.uint8),"RGBA").save(out+f"/hn_{name}.png")
# normal map from strand detail (strands run along v, bumps across u)
h=np.asarray(Image.fromarray((t*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.8))).astype(float)/255.
dx=np.gradient(h,axis=1)*6; dy=np.gradient(h,axis=0)*1.5
n=np.dstack([-dx,dy,np.ones_like(h)]); n/=np.linalg.norm(n,axis=2,keepdims=True)
Image.fromarray(((n*0.5+0.5)*255).astype(np.uint8)).save(out+f"/hm_{name}.png")
# scalp: root colour with fine streaks
print("ok")
