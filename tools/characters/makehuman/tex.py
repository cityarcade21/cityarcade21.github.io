import sys, numpy as np
from PIL import Image, ImageFilter
S,OUT=sys.argv[1],sys.argv[2]
def save(a,fn,mode="RGB"):
    im=Image.fromarray(np.clip(a,0,255).astype(np.uint8),mode); im.thumbnail((1024,1024)); im.save(OUT+"/"+fn,quality=92)
# skin
im=Image.open(S+"/skins/young_caucasian_female/young_lightskinned_female_diffuse.png").convert("RGB"); im.thumbnail((1024,1024)); im.save(OUT+"/skin.jpg",quality=92)
# outfit: pink shirt, white shorts
a=np.asarray(Image.open(S+"/clothes/female_casualsuit02/female_casualsuit02_diffuse.png").convert("RGB")).astype(float)
H,W,_=a.shape
# erase logo by copying plain fabric from the left
y0,y1,x0,x1=int(.13*H),int(.40*H),int(.69*W),int(.91*W)
plain=a[int(.20*H):int(.34*H),int(.60*W):int(.68*W)]
tile=np.tile(plain,(3,4,1))[:y1-y0,:x1-x0]
a[y0:y1,x0:x1]=tile
lum=a.mean(2)/255.
yy,xx=np.mgrid[0:H,0:W]/np.array([H,W])[:,None,None]
shirt=(yy<.42)|((xx>.72)&(yy>.56)&(yy<.90))
bg=(np.abs(a-a[5,5]).sum(2)<12)
out=a.copy()
# shirt: normalise fabric luminance, tint pink
ls=np.clip(lum/np.median(lum[shirt&~bg])*0.78,0,1.1)
pink=np.array([245,150,185])
orange=(a[...,0]-a[...,2]>60)
out[shirt]=(ls[...,None]*pink)[shirt]
out[shirt&orange]=np.array([200,90,130])
# shorts: bright white denim keeping texture
lo=lum/np.median(lum[~shirt&~bg])
white=np.array([238,236,232])
out[~shirt]=(np.clip(0.88+0.12*(lo-1),0,1.05)[...,None]*white)[~shirt]
out[bg]=a[bg]
save(out,"outfit.jpg")
# blonde hair from short hair
for h in ["bob01","bob02","short03"]:
    im=Image.open(f"{S}/hair/{h}/{h}_diffuse.png").convert("RGBA"); b=np.asarray(im).astype(float)
    l=b[...,:3].mean(2)/255.; m=b[...,3]>40
    lo,hi=np.percentile(l[m],5),np.percentile(l[m],95)
    l=np.clip((l-lo)/(hi-lo),0,1)
    l=0.62+0.42*l   # gentle contrast, no dark patches
    blond=np.array([236,204,140])
    b[...,:3]=np.clip(l,0,1.1)[...,None]*blond
    save(b,f"hair_{h}.png","RGBA")
for src,dst in [("eyes/materials/blue_eye.png","eye.png"),("eyebrows/eyebrow001/eyebrow001.png","brow.png"),("eyelashes/eyelashes01/eyelashes01.png","lash.png")]:
    im=Image.open(S+"/"+src); im.save(OUT+"/"+dst)
im=Image.open(S+"/clothes/shoes05/shoes05_diffuse.png").convert("RGB"); im.thumbnail((1024,1024)); im.save(OUT+"/shoes.jpg")
print("ok")
