import sys, glob, os
from PIL import Image, ImageDraw, ImageFont
root, out = sys.argv[1], sys.argv[2]
groups = [("clothes", lambda n: not n.startswith("shoes")), ("hair", None), ("skins", lambda n: "special" not in n and n!="toon01")]
items=[]
for g,f in groups:
    for d in sorted(glob.glob(f"{root}/{g}/*")):
        n=os.path.basename(d)
        if f and not f(n): continue
        t=glob.glob(d+"/*.thumb")
        if t: items.append((g,n,t[0]))
cols=7; cell=180; lab=34
rows=(len(items)+cols-1)//cols
W=cols*cell; H=rows*(cell+lab)
im=Image.new("RGB",(W,H),(24,24,30)); dr=ImageDraw.Draw(im)
try: font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",13)
except: font=ImageFont.load_default()
for i,(g,n,p) in enumerate(items):
    x=(i%cols)*cell; y=(i//cols)*(cell+lab)
    try:
        t=Image.open(p).convert("RGB"); t.thumbnail((cell-10,cell-10))
        im.paste(t,(x+(cell-t.width)//2,y+5))
    except Exception as e: print("fail",p,e)
    dr.text((x+6,y+cell),f"{g}/",fill=(150,150,170),font=font)
    dr.text((x+6,y+cell+15),n[:24],fill=(230,230,240),font=font)
im.save(out,quality=88); print(len(items),W,H)
