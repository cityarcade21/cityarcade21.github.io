# 눈동자 그림 다시 칠하기: python3 eyegen.py <저장.png> R G B  (가장자리 어두운 테, 검은 점 크기 .40, 홍채 결)
import sys,numpy as np;from PIL import Image
from scipy import ndimage as nd
E_=np.asarray(Image.open('/home/user/cityarcade21.github.io/chars/eugene/eyes_nfA.png').convert('RGBA')).astype(np.float32);e=E_[...,:3];l=e.mean(2)
yy,xx=np.mgrid[:256,:256];dk=(l<85)&~((xx>215)&(yy>215));lab,n=nd.label(dk)
m=np.zeros((256,256),np.float32);rim=np.zeros_like(m);ang=np.zeros_like(m)
for k in range(1,n+1):
    r=lab==k
    if r.sum()<300:continue
    cy,cx=nd.center_of_mass(r);R=np.sqrt(r.sum()/np.pi);d=np.hypot(yy-cy,xx-cx)/R
    m=np.maximum(m,np.clip((1.02-d)/.06,0,1));rim=np.where(d<1.1,d,rim);ang=np.where(d<1.1,np.arctan2(yy-cy,xx-cx),ang)
rng=np.random.default_rng(3);st=1+.10*np.sin(ang*23+rng.normal(0,.3,ang.shape))+.06*np.sin(ang*41)
col=np.array([float(x) for x in sys.argv[2:5]])[None,None,:]*((1.0-.55*np.clip((rim-.78)/.22,0,1))*st)[...,None]
pu=np.clip((.40-rim)/.05,0,1)[...,None];col=col*(1-pu)+np.array([12,10,10.])*pu
o=E_.copy();o[...,:3]=e*(1-m[...,None])+col*m[...,None];Image.fromarray(np.clip(o,0,255).astype(np.uint8)).save(sys.argv[1])
