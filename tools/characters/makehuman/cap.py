# Procedural baseball cap fitted over hair+head; skinned like nearest hair verts.
import json,sys,numpy as np
from PIL import Image,ImageDraw,ImageFont
src,dst,outdir,emb=sys.argv[1:5]
m=json.load(open(src)); g=lambda n:[p for p in m['meshes'] if p['name']==n][0]
H=g('hair'); hp=np.array(H['pos']).reshape(-1,3); B=np.array(g('body')['pos']).reshape(-1,3)
import os; OFF=float(os.environ.get('CAPOFF','0.11'))
E=B[B[:,1]>7.3]; c=np.array([0,7.55,0.30])
V=E-c; dist=np.linalg.norm(V,axis=1); U=V/dist[:,None]
NT,NP=64,18; th=np.linspace(-np.pi,np.pi,NT+1)            # theta 0 = +z (front)
def env(d):  # max envelope radius around direction d
  dots=U@d; s=dots>np.cos(np.radians(11))
  return dist[s].max() if s.any() else None
def yedge(t): return 7.70+0.23*np.cos(t)
P=np.zeros((NT+1,NP,3)); UV=np.zeros((NT+1,NP,2))
for i,t in enumerate(th):
  # find edge polar angle: march phi until point y <= yedge
  ph_e=None
  for ph in np.linspace(0.05,2.2,200):
    d=np.array([np.sin(ph)*np.sin(t),np.cos(ph),np.sin(ph)*np.cos(t)]); r=env(d) or 0.9
    if c[1]+(r+OFF)*d[1]<=yedge(t): ph_e=ph;break
  for j in range(NP):
    ph=ph_e*(j/(NP-1)); d=np.array([np.sin(ph)*np.sin(t),np.cos(ph),np.sin(ph)*np.cos(t)])
    r=env(d) or 0.9; P[i,j]=c+(r+OFF)*d; UV[i,j]=[(t+np.pi)/(2*np.pi), 0.98-0.70*j/(NP-1)]
# smooth radii a bit (keeps outside since we only average outward offsets)
for _ in range(3):
  R=np.linalg.norm(P-c,axis=2); Rs=R.copy()
  Rs[:,1:-1]=np.maximum(R[:,1:-1],(R[:,:-2]+R[:,2:]+np.roll(R,1,0)[:,1:-1]+np.roll(R,-1,0)[:,1:-1])/4)
  P=c+(P-c)/R[...,None]*Rs[...,None]
P[:,0]=P[:,0].mean(0); P[-1]=P[0]
import os as _o; TALL=float(_o.environ.get('CAPTALL','0')); NAR=float(_o.environ.get('CAPNAR','1'))
ye=np.array([yedge(t) for t in th])[:,None]; hgt=np.clip((P[...,1]-ye)/(P[...,1].max()-ye),0,1)
SQ=float(_o.environ.get('CAPSQ','0'))
if SQ>0:  # boxier crown: push toward an L^p ball (flatter top/front, rounder corners)
  lo=P[...,1].min(); c2=np.array([c[0],lo,P[...,2].mean()]); q=P-c2
  a=np.abs(q).reshape(-1,3).max(0); n=q/a; l2=np.linalg.norm(n,axis=-1); lp=(np.abs(n)**3).sum(-1)**(1/3)
  k=1+SQ*(l2/np.maximum(lp,1e-6)-1)*np.clip(hgt*1.6,0,1)*np.clip(0.5+q[...,2]/a[2]*1.5,0,1); P=c2+q*k[...,None]
P[...,1]+=TALL*hgt**1.5; P[...,0]=c[0]+(P[...,0]-c[0])*(1-(1-NAR)*hgt**0.7)
# crown faces
pos=list(P.reshape(-1,3)); uv=list(UV.reshape(-1,2)); idx=[]
k=lambda i,j:i*NP+j
for i in range(NT):
  for j in range(NP-1): idx+= [k(i,j),k(i,j+1),k(i+1,j+1), k(i,j),k(i+1,j+1),k(i+1,j)]
# brim: front arc |theta|<80deg, from crown edge outward
base=len(pos); sel=[i for i,t in enumerate(th) if abs(t)<np.radians(82)]; NB=6
for a,i in enumerate(sel):
  t=th[i]; e=P[i,-1]; w=np.cos(t*90/82)**0.6
  out=np.array([np.sin(t)*0.35,0,1.0]); out/=np.linalg.norm(out)
  for b in range(NB):
    s=b/(NB-1); L=float(_o.environ.get('CAPBRIM','0.78'))*w*s
    CURL=float(_o.environ.get('CAPCURL','0')); p=e+out*L+np.array([0,-0.12*s*w-0.04*s-CURL*s*w*(np.sin(t)/np.sin(np.radians(82)))**2,0]); p[0]+= -np.sign(t)*0.06*s*s*w  # slight curve
    pos.append(p); uv.append([0.05+0.9*a/(len(sel)-1), 0.22-0.2*s])
for a in range(len(sel)-1):
  for b in range(NB-1):
    q=lambda a,b:base+a*NB+b; idx+=[q(a,b),q(a+1,b),q(a+1,b+1), q(a,b),q(a+1,b+1),q(a,b+1)]
pos=np.array(pos)
CR=P.reshape(-1,3)-c; cd=np.linalg.norm(CR,axis=1); cu=CR/cd[:,None]
for q in range(len(hp)):
  v=hp[q]-c; r=np.linalg.norm(v); u=v/r
  j=np.argmax(cu@u)
  if cu[j]@u>0.995 and hp[q,1]>yedge(np.arctan2(u[0],u[2]))-0.02 and r>cd[j]-0.02: hp[q]=c+u*(cd[j]-0.025)
H['pos']=hp.tolist()
# skin from nearest hair vert
si=np.array(H['skinIndex']).reshape(-1,4); sw=np.array(H['skinWeight']).reshape(-1,4)
nn=np.argmin(((pos[:,None,:]-hp[None])**2).sum(2),axis=1)
# texture
W,Ht=1024,1024; im=Image.new('RGB',(W,Ht),(22,32,62)); dr=ImageDraw.Draw(im)
for p in range(6): x=int(W*(p/6)); dr.line([(x,0),(x,int(Ht*0.72))],fill=(14,20,42),width=5)
dr.rectangle([0,0,W,int(Ht*0.035)],fill=(14,20,42))
dr.rectangle([0,int(Ht*0.70),W,int(Ht*0.73)],fill=(14,20,42))   # sweatband edge
if emb!='none':
  f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf',120)
  if '/' in emb:  # two lines
    f=ImageFont.truetype(_o.environ.get('CAPFONT','/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'),120)
    a,b=emb.split('/'); L=Image.new('L',(460,260)); dl=ImageDraw.Draw(L)
    fa=ImageFont.truetype(f.path,int(120*min(1.6,dl.textlength(b,font=f)/max(1,dl.textlength(a,font=f))*0.75)))
    dl.text((230,70),a,font=fa,fill=255,anchor='mm'); dl.text((236,190),b,font=f,fill=255,anchor='mm')
    from PIL import ImageFilter
    TH=int(_o.environ.get('CAPBOLD','0'))
    if TH>0: L=L.filter(ImageFilter.MaxFilter(TH))
    if TH<0: L=L.filter(ImageFilter.MinFilter(-TH))
    L=L.resize((210,230)); im.paste((238,238,238),(W//2-105,int(Ht*float(_o.environ.get('CAPTY','0.38')))),L)
  elif len(emb)<=3:
    L=Image.new('L',(400,160)); ImageDraw.Draw(L).text((200,80),emb,font=f,fill=255,anchor='mm')
    L=L.resize((200,300)); im.paste((238,238,238),(W//2-100,int(Ht*0.36)),L)
  else:  # long word: one line across the front panels
    f=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf',110)
    tw=int(ImageDraw.Draw(Image.new('L',(1,1))).textlength(emb,font=f))+20
    L=Image.new('L',(tw,150)); ImageDraw.Draw(L).text((tw//2,75),emb,font=f,fill=255,anchor='mm')
    L=L.resize((190,130)); im.paste((238,238,238),(W//2-95,int(Ht*0.46)),L)
for y in range(int(Ht*0.78),Ht,60): dr.line([(0,y),(W,y)],fill=(28,40,74),width=3)  # brim stitching
im.save(outdir+'/cap.jpg',quality=92)
m['meshes'].append({'name':'cap','pos':pos.tolist(),'uv':np.array(uv).tolist(),'idx':idx,'tex':'cap.jpg','alpha':False,'order':0,
  'skinIndex':si[nn].reshape(-1).tolist(),'skinWeight':sw[nn].reshape(-1).tolist()})
json.dump(m,open(dst,'w')); print('cap verts',len(pos))
