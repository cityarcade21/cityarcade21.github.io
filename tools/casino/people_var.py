# 카지노 인물 취향 항목 후보 그림 만들기(2026-12-07): Vivian 옷깃, 손님(Female_Adult_01) 머리색, Dr. Hale 화장
# 그림은 GLB 방향(위아래 뒤집힘) 그대로 다룬다. python3 tools/casino/people_var.py <출력폴더>  /  고른 것 적용: ... apply
import io,os,sys,numpy as np
from PIL import Image,ImageFilter
sys.path.insert(0,os.path.dirname(__file__));import glbimg
M='casino/models/'
def imgs(n):
  b,j,bs,bl=glbimg.load(M+n+'.glb');r=[]
  for im in j['images']:
    bv=j['bufferViews'][im['bufferView']];o=bs+bv.get('byteOffset',0);r.append(Image.open(io.BytesIO(b[o:o+bv['byteLength']])))
  return r
def ell(cx,cy,rx,ry,soft=.5):
  y,x=np.mgrid[0:512,0:512];d=np.sqrt(((x-cx)/rx)**2+((y-cy)/ry)**2);return np.clip((1-d)/soft,0,1)[...,None]
# --- Vivian: inner top over the chest skin patch (body up = image down). top=y where the top edge sits (bigger = higher on the body)
def vivian(body,top,col):
  a=np.asarray(body.convert('RGB')).astype(float);y,x=np.mgrid[0:512,0:512]
  skin=(a[...,0]>150)&(a[...,0]>a[...,2]*1.15)&(x>215)&(x<295)&(y>225)&(y<300)
  m=(skin&(y<top)).astype(float);m=np.asarray(Image.fromarray((m*255).astype('uint8')).filter(ImageFilter.GaussianBlur(.8))).astype(float)[...,None]/255
  sh=(.82+.18*np.clip((a.mean(2,keepdims=True)-150)/80,0,1))  # keep a little of the skin shading as cloth shading
  hem=np.clip(1-np.abs(y-(top-2))/2.5,0,1)[...,None]*.18
  out=a+((np.array(col)*sh*(1-hem))-a)*m
  if sum(col)<300:  # dark top: the light inner piece lower in the V goes dark too
    g=((a.min(2)>120)&(np.abs(a[...,0]-a[...,2])<30)&(x>225)&(x<290)&(y>180)&(y<245))[...,None];out=np.where(g,np.array(col)*(a.mean(2,keepdims=True)/200),out)
  return Image.fromarray(np.clip(out,0,255).astype('uint8'))
# --- hair recolour: blonde pixels (low B/R) -> ramp of a new colour
def hair_head(head,col,k=1.0):
  a=np.asarray(head.convert('RGB')).astype(float);y,x=np.mgrid[0:512,0:512];yl=(a[...,1]-a[...,2])/(a[...,0]+1)
  m=np.clip((yl-.17)/.06,0,1)*(a.mean(2)>25)
  geo=((y>300)|((y>240)&(np.abs(x-256)>175))|((y<200)&(x>250)))  # upper head + sides; top-right is the bun
  m=np.where(y<200,np.clip((yl-.26)/.04,0,1)*(a.mean(2)>25),m)  # bun block sits next to the neck skin: stricter there
  m=m*geo*(1-np.clip(ell(256,330,100,112,.25)[...,0]*4,0,1))  # keep the face
  lum=(a.mean(2,keepdims=True)/190)**1.15
  return Image.fromarray(np.clip(a+((np.array(col)*lum*k)-a)*m[...,None],0,255).astype('uint8'))
def hair_op(op,col,k=1.0):
  a=np.asarray(op.convert('RGBA')).astype(float);lum=(a[...,:3].mean(2,keepdims=True)/190)**1.15;a[...,:3]=np.clip(np.array(col)*lum*k,0,255);return Image.fromarray(a.astype('uint8'))
# --- Hale make-up (GLB orientation: y -> 511-y of the upright layout in face_fix.py)
F=(256,511-175,88,98);LP=(256,511-207,30,13);EY=[(220,511-141),(292,511-141)];CK=[(205,511-188),(307,511-188)]
def hale(head,lv):
  a=np.asarray(head.convert('RGB')).astype(float);fm=ell(*F)
  if lv>=1:
    b=np.asarray(head.convert('RGB').filter(ImageFilter.GaussianBlur(2.5))).astype(float);a=a+(b-a)*fm*.5;a=a+(a*np.array([1.10,1.08,1.06])-a)*fm
  if lv==2:
    a=a+(a*np.array([1.12,.93,.97])-a)*ell(*LP)*.8
    for c in CK:a=a+(a*np.array([1.07,.95,.96])-a)*ell(c[0],c[1],26,18,1)*.8
  if lv==3:
    a=a+(np.array([150,40,50])*(a.mean(2,keepdims=True)/150)-a)*ell(*LP)*.55
    for c in EY:a=a*(1-ell(c[0],c[1]+4,24,8,.7)*.2)
  return Image.fromarray(np.clip(a,0,255).astype('uint8'))
HAIR={'brown':(125,80,50),'black':(52,44,42),'auburn':(150,70,45)}
if __name__=='__main__':
  out=sys.argv[1];os.makedirs(out,exist_ok=True)
  v=imgs('vip_vivian')[0]
  vivian(v,262,(236,232,226)).save(out+'/viv2.png');vivian(v,277,(236,232,226)).save(out+'/viv3.png');vivian(v,277,(40,38,42)).save(out+'/viv4.png')
  g=imgs('Female_Adult_01')
  for k,c in HAIR.items():hair_head(g[1],c).save(out+'/g_%s_h.png'%k);hair_op(g[2],c).save(out+'/g_%s_o.png'%k)
  h=imgs('vip_hale')[1]
  for lv in (1,2,3):hale(h,lv).save(out+'/hale%d.png'%lv)
