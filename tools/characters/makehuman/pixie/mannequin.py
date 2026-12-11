# 몸선 확인용 마네킹 몸: 옷(dress·top·bottom)을 빼고, 가슴 끝과 가랑이의 생김새를 매끈하게 다듬은 뒤 그 자리 피부 그림을 둘레 살색으로 덮는다.
# 알몸 사진 대신 쓰는 모습이다(몸의 윤곽·굴곡은 그대로, 세부 생김새만 없음). 사용: python3 -I mannequin.py <f.json> <피부 그림> <결과 그림> <결과 모델.json>
import sys,json,os,numpy as np
from PIL import Image,ImageFilter
src,tin,tout,dst=sys.argv[1:5]
M=json.load(open(src)); M['meshes']=[m for m in M['meshes'] if m['name'] not in('dress','top','bottom')]; bd=[m for m in M['meshes'] if m['name']=='body'][0]
P=np.array(bd['pos'],float).reshape(-1,3); UV=np.array(bd['uv'],float).reshape(-1,2); I=np.array(bd['idx']).reshape(-1,3)
B={b['name']:b['head'] for b in M['bones']}; ys=B['upperarm_l'][1]; u=(P[:,1].max()-P[:,1].min())/16.4
c=P[(np.abs(P[:,0])<0.05)&(P[:,1]<1.5)&(P[:,1]>-1)]; yc=c[:,1].min(); zc=c[c[:,1].argmin()][2]
def apex(s):
    ch=np.nonzero((P[:,1]>B['spine_03'][1])&(P[:,1]<ys)&(s*P[:,0]>0.3)&(s*P[:,0]<1.3))[0]; return P[ch[P[ch,2].argmax()]]
ap=[apex(1),apex(-1)]
def region(X):   # 0~1: 다듬을 세기
    w=np.zeros(len(X))
    for a in ap: w=np.maximum(w,np.clip((0.24*u-np.linalg.norm(X-a,axis=1))/(0.07*u),0,1))
    g=np.clip(1.5-np.abs(X[:,0])/(0.5*u),0,1)*np.clip((yc+1.0*u-X[:,1])/(0.3*u),0,1)*np.clip((X[:,1]-yc+0.25*u)/(0.1*u),0,1)*np.clip((X[:,2]-zc+0.5*u)/(0.2*u),0,1)
    return np.maximum(w,g)
# 같은 자리 꼭짓점(그림 이음매)을 하나로 묶어 이웃 평균으로 매끈하게
key={};gid=np.zeros(len(P),int)
for i,p in enumerate(np.round(P,5)): gid[i]=key.setdefault(tuple(p),len(key))
G=np.zeros((len(key),3)); G[gid]=P; nb=[set() for _ in key]
for t in gid[I]:
    for a,b in((0,1),(1,2),(2,0)): nb[t[a]].add(t[b]); nb[t[b]].add(t[a])
w=region(G); act=np.nonzero(w>0)[0]
for it in range(150):
    N=np.array([G[list(nb[i])].mean(0) for i in act]); G[act]+=(N-G[act])*(0.9*w[act,None])
bd['pos']=G[gid].reshape(np.array(bd['pos']).shape).tolist()
im=Image.open(tin).convert('RGB'); W,H=im.size; A=np.asarray(im).astype(float); mask=np.zeros((H,W)); px=np.stack([UV[:,0]*W,(1-UV[:,1])*H],1); wv=region(P)
for t in I:
    if wv[t].max()<=0: continue
    q=px[t]; x0,x1=int(np.floor(q[:,0].min())),int(np.ceil(q[:,0].max())); y0,y1=int(np.floor(q[:,1].min())),int(np.ceil(q[:,1].max()))
    d=(q[1,1]-q[2,1])*(q[0,0]-q[2,0])+(q[2,0]-q[1,0])*(q[0,1]-q[2,1])
    if abs(d)<1e-9 or x1-x0>W/4 or y1-y0>H/4: continue
    gx,gy=np.meshgrid(np.arange(x0,x1+1)+.5,np.arange(y0,y1+1)+.5)
    a=((q[1,1]-q[2,1])*(gx-q[2,0])+(q[2,0]-q[1,0])*(gy-q[2,1]))/d; b=((q[2,1]-q[0,1])*(gx-q[2,0])+(q[0,0]-q[2,0])*(gy-q[2,1]))/d; g=1-a-b
    v=np.where((a>=-0.05)&(b>=-0.05)&(g>=-0.05),np.clip(a*wv[t[0]]+b*wv[t[1]]+g*wv[t[2]],0,1),0)
    iy,ix=np.clip(gy.astype(int),0,H-1),np.clip(gx.astype(int),0,W-1); mask[iy,ix]=np.maximum(mask[iy,ix],v)
m=np.clip(np.asarray(Image.fromarray((mask*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(3))).astype(float)/255*1.6,0,1)[...,None]
# 덮을 살색: 가려지는 곳을 뺀 둘레 피부를 크게 흐려 채움
keep=(mask<0.05)[...,None]*1.0; num=np.asarray(Image.fromarray((A*keep).astype(np.uint8)).filter(ImageFilter.GaussianBlur(28))).astype(float); den=np.asarray(Image.fromarray((keep[...,0]*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(28))).astype(float)[...,None]/255
fill=num/np.maximum(den,0.05)
Image.fromarray(np.clip(A*(1-m)+fill*m,0,255).astype(np.uint8)).save(tout,quality=93)
bd['tex']=os.path.basename(tout); json.dump(M,open(dst,'w')); print('mannequin verts',len(act),'pixels',int((mask>0).sum()))
