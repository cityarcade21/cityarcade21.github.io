# 두피 칠하기(2026-12-18): 머리카락 사이로 살이 비치지 않게 몸 그림의 머리 윗부분·뒤통수를 머리색으로
# python3 -I scalp.py <모델.json> <폴더(skin.jpg 있음)> <R,G,B>
import sys,json,numpy as np
from PIL import Image,ImageFilter
MJ,OD,C=sys.argv[1],sys.argv[2],np.array([float(x) for x in sys.argv[3].split(',')])
d=json.load(open(MJ));ms={m['name']:m for m in d['meshes']};b=ms['body']
P=np.array(b['pos']).reshape(-1,3);UV=np.array(b['uv']).reshape(-1,2);I=np.array(b['idx']).reshape(-1,3)
E=np.array(ms['eyes']['pos']).reshape(-1,3);ey,ez=E[:,1].mean(),E[:,2].max()
top=P[:,1].max();hu=top-ey;hz=P[P[:,1]>ey][:,2].mean()
y,z=P[:,1],P[:,2]
w=np.clip((y-(ey+.55*hu))/(.12*hu),0,1)                      # 이마 위(앞머리선)
w=np.maximum(w,np.clip((hz-.05*hu-z)/(.15*hu),0,1)*(y>ey-.3*hu)*(np.abs(P[:,0])<.9*hu))   # 뒤통수
w=np.maximum(w,np.clip((y-(ey+.25*hu))/(.1*hu),0,1)*np.clip((ez-.35*hu-z)/(.1*hu),0,1)) # 옆머리(귀 위)
im=Image.open(OD+'/skin.jpg').convert('RGB');N=im.size[0];a=np.asarray(im).astype(float);M=np.zeros((N,N))
U=np.stack([UV[:,0]*(N-1),(1-UV[:,1])*(N-1)],1)
for t in I:
    if w[t].max()<.01:continue
    p=U[t];x0,y0=np.floor(p.min(0)).astype(int);x1,y1=np.ceil(p.max(0)).astype(int)
    xs,ys=np.meshgrid(np.arange(max(x0,0),min(x1+1,N)),np.arange(max(y0,0),min(y1+1,N)))
    A,B_,Cc=p;v0,v1=B_-A,Cc-A;den=v0[0]*v1[1]-v1[0]*v0[1]
    if abs(den)<1e-9:continue
    px,py=xs-A[0],ys-A[1];l1=(px*v1[1]-v1[0]*py)/den;l2=(v0[0]*py-px*v0[1])/den;l0=1-l1-l2
    k=(l0>=-.02)&(l1>=-.02)&(l2>=-.02);val=l0*w[t[0]]+l1*w[t[1]]+l2*w[t[2]]
    M[ys[k],xs[k]]=np.maximum(M[ys[k],xs[k]],val[k])
M=np.asarray(Image.fromarray((M*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(3))).astype(float)[...,None]/255
lum=a.mean(2,keepdims=True)/max(a.mean(),1)
a=a*(1-M)+C*np.clip(.8+.3*(lum-1),.6,1.2)*M
Image.fromarray(np.clip(a,0,255).astype(np.uint8)).save(OD+'/skin.jpg',quality=93);print('두피 칠',int((M>.5).sum()))
