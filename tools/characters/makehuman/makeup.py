# Paint simple makeup into the skin texture. Regions come from MakeHuman's own (CC0) targets:
# lips = vertices moved by the lip-volume targets, upper lids = moved by eye closure, cheeks = cheek volume.
import sys,json,gzip,os,numpy as np
from PIL import Image,ImageFilter
MPFB,OUT,model,dst_tex=sys.argv[1:5]; strength=float(sys.argv[5]) if len(sys.argv)>5 else 1.0
import os as _o; LID=float(_o.environ.get("LID","0.45"))  # eye-shadow amount
def tg(p):
    d={}
    for l in gzip.open(os.path.join(MPFB,"targets",p+".target.gz"),"rt"):
        if l[0]=="#" or not l.strip(): continue
        a=l.split(); d[int(a[0])]=np.linalg.norm([float(x) for x in a[1:4]])
    return d
def norm(*ds):
    out={}
    for d in ds:
        m=max(d.values())
        for k,v in d.items(): out[k]=max(out.get(k,0),v/m)
    return out
lips=norm(tg("mouth/mouth-upperlip-volume-incr"),tg("mouth/mouth-lowerlip-volume-incr"))
U="expression/units/caucasian/"
lids=norm(tg(U+"eye-left-closure"),tg(U+"eye-right-closure"))
cheek=norm(tg("cheek/l-cheek-volume-incr"),tg("cheek/r-cheek-volume-incr"))
ms=json.load(open(model)); body=[m for m in ms if m["name"]=="body"][0]
src=[s[0][0] for s in body["src"]]; uv=np.array(body["uv"]); idx=np.array(body["idx"]).reshape(-1,3)
skin=np.asarray(Image.open(os.path.join(OUT,body["tex"])).convert("RGB")).astype(float); H,W,_=skin.shape
def paint(wd,gamma=1.0,blur=3):
    w=np.array([wd.get(s,0.0) for s in src])**gamma
    img=np.zeros((H,W))
    for t in idx:
        ww=w[t]
        if ww.max()<0.02: continue
        p=uv[t]*[W,H]; p[:,1]=H-p[:,1]
        x0,y0=np.floor(p.min(0)).astype(int); x1,y1=np.ceil(p.max(0)).astype(int)
        xs,ys=np.meshgrid(np.arange(max(x0,0),min(x1+1,W)),np.arange(max(y0,0),min(y1+1,H)))
        a,b,c=p; v0,v1=b-a,c-a; den=v0[0]*v1[1]-v1[0]*v0[1]
        if abs(den)<1e-9: continue
        px=xs-a[0]; py=ys-a[1]; l1=(px*v1[1]-v1[0]*py)/den; l2=(v0[0]*py-px*v0[1])/den; l0=1-l1-l2
        m=(l0>=-0.01)&(l1>=-0.01)&(l2>=-0.01)
        val=l0*ww[0]+l1*ww[1]+l2*ww[2]
        img[ys[m],xs[m]]=np.maximum(img[ys[m],xs[m]],val[m])
    return np.asarray(Image.fromarray((img*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(blur))).astype(float)/255.
out=skin.copy()
def mix(mask,color,amount,mode="mul"):
    global out
    a=(np.clip(mask,0,1)*amount*strength)[...,None]
    tgt=out*np.array(color)/255. if mode=="mul" else np.array(color,float)
    out=out*(1-a)+tgt*a
mL=np.clip((paint(lips,1.0,2)-0.18)/0.5,0,1); mix(mL,(214,110,125),0.5)          # rose lipstick
mE=np.clip((paint(lids,1.0,3)-0.15)/0.6,0,1); mix(mE,(150,105,120) if LID>=0.45 else (176,138,142),LID)          # soft shadow on the lids
EYEFIX=float(_o.environ.get("EYEFIX","0"))  # 눈가 붉은 기 빼기(0~1): 눈 둘레의 색을 그 바깥 피부색으로 맞춘다(밝기는 그대로)
if EYEFIX>0:
    mN=paint(lids,0.5,9); ring=(mN>0.04)&(mN<0.12); ref=out[ring].mean(0); lum=out.mean(2,keepdims=True)
    a=(np.clip(mN*2.5,0,1)*EYEFIX)[...,None]; out=out*(1-a)+(lum*ref/ref.mean())*a
mC=paint(cheek,1.5,8); mix(mC,(255,170,170),0.35)                                  # blush
Image.fromarray(np.clip(out,0,255).astype(np.uint8)).save(os.path.join(OUT,dst_tex),quality=93)
for m in ms:
    if m["name"]=="body": m["tex"]=dst_tex
json.dump(ms,open(model,"w")); print("makeup ->",dst_tex)
