# White crop tee + pink yoga shorts from the CC0 female_sportsuit01 texture.
import sys,numpy as np
from PIL import Image
S,OUT=sys.argv[1],sys.argv[2]
a=np.asarray(Image.open(S+"/clothes/female_sportsuit01/female_sportsuit01_diffuse.png").convert("RGB")).astype(float)
H,W,_=a.shape; yy,xx=np.mgrid[0:H,0:W]/np.array([H,W])[:,None,None]
bg=(np.abs(a-a[3,3]).sum(2)<14)
lum=a.mean(2)/255.
# which texels belong to the top: paint the UV triangles of faces that sit above the waist (y>2.5)
from PIL import ImageDraw, ImageFilter
V=[];VT=[];F=[]
for l in open(S+"/clothes/female_sportsuit01/female_sportsuit01.obj"):
    if l.startswith("v "): V.append([float(x) for x in l.split()[1:4]])
    elif l.startswith("vt "): VT.append([float(x) for x in l.split()[1:3]])
    elif l.startswith("f "): F.append([(int(c.split("/")[0])-1,int(c.split("/")[1])-1) for c in l.split()[1:]])
V=np.array(V);VT=np.array(VT)
mk=Image.new("L",(W,H),0);dr=ImageDraw.Draw(mk)
par=list(range(len(V)))
def fd(a):
    while par[a]!=a: par[a]=par[par[a]]; a=par[a]
    return a
for f in F:
    for c in f[1:]: par[fd(c[0])]=fd(f[0][0])
root=np.array([fd(i) for i in range(len(V))]); comp_y={r:V[root==r,1].mean() for r in set(root)}
for f in F:
    if comp_y[root[f[0][0]]]>2.0:   # pieces of the top (body + sleeves); the legging pieces sit lower
        dr.polygon([(VT[c[1]][0]*W,(1-VT[c[1]][1])*H) for c in f],fill=255)
mk=mk.filter(ImageFilter.MaxFilter(9))
shirt=np.asarray(mk)>127
out=a.copy()
ls=lum/np.median(lum[shirt&~bg])
white=np.array([242,241,238])
out[shirt]=(np.clip(0.90+0.10*(ls-1),0.75,1.04)[...,None]*white)[shirt]
lg=~shirt
ll=lum/np.median(lum[lg&~bg])
pink=np.array([232,120,165])
seam=lg&(lum>0.55)
out[lg]=(np.clip(0.92+0.25*(ll-1),0.7,1.1)[...,None]*pink)[lg]
out[seam]=np.array([238,140,178])
out[bg&shirt]=white*0.95; out[bg&~shirt]=pink*0.92
im=Image.fromarray(np.clip(out,0,255).astype(np.uint8)); im.thumbnail((1024,1024)); im.save(OUT+"/sport.jpg",quality=92)
for s,d in [("teeth/teeth_base/teeth.png","teeth.png"),("tongue/tongue01/tongue01_diffuse.png","tongue.png")]:
    Image.open(S+"/"+s).convert("RGB").save(OUT+"/"+d.replace(".png",".jpg"),quality=92)
print("ok")
