# 케이 가슴 밝기 시안(2026-12-18 사용자 "케이가슴부분만 살짝 더하얗게 빛나게 단계별시안"): 피부 그림(body.jpg)에서 가슴 자리만 하얗게. python3 tools/kay_bust_glow.py <세기> <출력.jpg> [원본.jpg, 없으면 chars/kay/body.jpg]  (시안 B .18 / C .32 / D .46, 아직 적용 안 함 — 고르면 chars/kay/body.jpg에 덮어씀)
import json,sys,numpy as np
from PIL import Image,ImageFilter
import os;R=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'chars','kay')+'/'
im=Image.open(sys.argv[3] if len(sys.argv)>3 else R+'body.jpg').convert('RGB');W,H=im.size;A=np.array(im).astype(float)
M=np.zeros((H,W))
NIP=np.array([[.87,4.23,1.4],[-.87,4.23,1.4]]);SG=.8
for f,n in (('hero_game.json','body'),('outfits/mh140.json','skin'),('outfits/bikiniwide.json','skin')):
    m=next(m for m in json.load(open(R+f))['meshes'] if m['name']==n)
    P=np.array(m['pos'],float).reshape(-1,3);U=np.array(m['uv'],float).reshape(-1,2);F=np.array(m['idx']).reshape(-1,3)
    w=np.max([np.exp(-((P-c)**2).sum(1)/SG**2) for c in NIP],0)*np.clip((P[:,2]-.5)/.6,0,1)
    for t in F[w[F].max(1)>.02]:
        uv=U[t]*[W,H];uv[:,1]=H-uv[:,1];x0,y0=np.floor(uv.min(0)).astype(int);x1,y1=np.ceil(uv.max(0)).astype(int)
        if x1-x0>200 or y1-y0>200:continue
        X,Y=np.meshgrid(np.arange(x0,x1+1),np.arange(y0,y1+1));a,b,c=uv
        den=(b[1]-c[1])*(a[0]-c[0])+(c[0]-b[0])*(a[1]-c[1])
        if abs(den)<1e-9:continue
        l0=((b[1]-c[1])*(X-c[0])+(c[0]-b[0])*(Y-c[1]))/den;l1=((c[1]-a[1])*(X-c[0])+(a[0]-c[0])*(Y-c[1]))/den;l2=1-l0-l1
        ok=(l0>=-.02)&(l1>=-.02)&(l2>=-.02)&(X>=0)&(X<W)&(Y>=0)&(Y<H)
        v=l0*w[t[0]]+l1*w[t[1]]+l2*w[t[2]];M[Y[ok],X[ok]]=np.maximum(M[Y[ok],X[ok]],v[ok])
M=np.array(Image.fromarray((M*255).clip(0,255).astype('uint8')).filter(ImageFilter.GaussianBlur(4))).astype(float)/255
k=float(sys.argv[1]);m=(M*k)[:,:,None]
out=A+(np.array([255,247,240.])-A)*m
Image.fromarray(out.clip(0,255).astype('uint8')).save(sys.argv[2],quality=93)
