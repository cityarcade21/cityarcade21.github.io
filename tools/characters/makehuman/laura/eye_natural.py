# 로라 눈 그림 만들기(2026-12-20): python3 eye_natural.py <눈 그림.png> <저장 폴더> → eye2_A~D.png. 사용자 선택 C(회청+동공 둘레 호박색) = chars/laura/eyes.png
import numpy as np,sys
from PIL import Image,ImageFilter
src,out=sys.argv[1],sys.argv[2]
a=np.asarray(Image.open(src).convert('RGBA')).astype(float)
H,W=a.shape[:2];SC=4   # 4배로 그려서 줄임(결 살리기)
yy,xx=np.mgrid[0:H*SC,0:W*SC]/SC
def blur(x,r):return np.asarray(Image.fromarray(x.astype(np.float32)).filter(ImageFilter.GaussianBlur(r)))
C=lambda *x:np.array(x,float)
# out:바깥 테, edge:바깥쪽 홍채, mid:가운데, inner:동공 둘레(collarette 안), fleck:점
V={'A':dict(name='은회색',out=C(55,62,70),edge=C(120,130,138),mid=C(150,158,162),inner=C(140,142,136),fl=C(160,150,120),fln=8,ring=.9,pup=.30),
   'B':dict(name='짙은 슬레이트 청',out=C(22,30,44),edge=C(52,70,92),mid=C(72,94,118),inner=C(78,90,100),fl=C(110,120,130),fln=10,ring=.9,pup=.32),
   'C':dict(name='회청+가운데 호박',out=C(40,52,64),edge=C(96,116,132),mid=C(118,134,146),inner=C(138,112,76),fl=C(150,120,80),fln=8,ring=.85,pup=.29,inw=.44),
   'D':dict(name='청회+녹회 섞임',out=C(36,48,52),edge=C(84,108,118),mid=C(112,128,120),inner=C(120,124,96),fl=C(130,128,96),fln=6,ring=.85,pup=.30,inw=.42)}
base=a.copy()
for k,v in V.items():
  rng=np.random.RandomState(11)
  b=np.asarray(Image.fromarray(base.astype(np.uint8),'RGBA').resize((W*SC,H*SC),Image.BICUBIC)).astype(float)
  for cx,cy in [(180.8,75.7),(75.0,179.4)]:
    R=31.5;d=np.hypot(xx-cx,yy-cy)/R;ang=np.arctan2(yy-cy,xx-cx);pup=v['pup']
    t=np.clip((d-pup)/(1-pup),0,1)
    # 방사 섬유(각도 잡음을 반지름 방향으로 길게)
    n=rng.rand(720);n=np.convolve(np.r_[n,n,n],np.ones(3)/3,'same')[720:1440]
    ai=((ang+np.pi)/(2*np.pi)*720).astype(int)%720
    fib=(n[ai]-.5)*2
    n2=rng.rand(240);ai2=((ang+np.pi)/(2*np.pi)*240).astype(int)%240;fib2=(n2[ai2]-.5)*2
    # 주름 구멍(crypt): 짙은 점들
    cr=np.zeros_like(d)
    for _ in range(26):
      rr=pup+.08+rng.rand()*.45;aa=rng.rand()*6.283;px,py=cx+np.cos(aa)*rr*R,cy+np.sin(aa)*rr*R
      cr+=np.exp(-((xx-px)**2/(2.5**2)+(yy-py)**2/(1.6**2)))*rng.rand()
    # collarette 들쭉날쭉 경계
    inw=v.get('inw',.38)
    cb=inw+0.06*np.sin(9*ang+1)+0.04*np.sin(17*ang+2)+0.03*fib2
    wIn=1/(1+np.exp((t-cb)/0.025))
    col=v['mid']*(1-t[...,None])+v['edge']*t[...,None]
    col=col*(1-wIn[...,None])+v['inner']*wIn[...,None]
    # collarette 밝은 띠
    col=col*(1+0.12*np.exp(-((t-cb)/0.03)**2))[...,None]
    # 섬유·구멍
    col=col*(1+0.16*fib[...,None]+0.08*fib2[...,None])
    col=col*(1-0.35*np.clip(cr,0,1))[...,None]
    # 점(fleck)
    for _ in range(v['fln']):
      rr=pup+.1+rng.rand()*.6;aa=rng.rand()*6.283;px,py=cx+np.cos(aa)*rr*R,cy+np.sin(aa)*rr*R
      w=np.exp(-((xx-px)**2+(yy-py)**2)/(2*0.9**2))*.7;col=col*(1-w[...,None])+v['fl']*w[...,None]
    # 바깥 테(limbal ring)
    rg=np.clip((t-.80)/.2,0,1)**1.2*v['ring'];col=col*(1-rg[...,None])+v['out']*rg[...,None]
    # 동공 가장자리 조금 어둡게
    col=col*(1-0.35*np.exp(-((d-pup)/0.04)**2))[...,None]
    m=d<1.03
    e=np.clip((1.02-d)/0.05,0,1)
    b[...,:3]=np.where(m[...,None],b[...,:3]*(1-e[...,None])+col*e[...,None],b[...,:3])
    pm=np.clip((pup-d)/0.03+.5,0,1);b[...,:3]=b[...,:3]*(1-pm[...,None])+C(8,8,10)*pm[...,None]
  im=Image.fromarray(np.clip(b,0,255).astype(np.uint8),'RGBA').resize((W,H),Image.LANCZOS)
  q=np.asarray(im).astype(float);cy_=(q[...,2]-q[...,0]>40)&(q[...,1]>150);q[cy_,:3]=[200,196,190]
  Image.fromarray(q.astype(np.uint8),'RGBA').save(out+'/eye2_'+k+'.png')
