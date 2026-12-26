# 눈 감을 때 눈꺼풀 줄무늬 없애기(2026-12-14 K표정개선2, 사용자 "눈감은표정 안어색개선"): eye-*-closure로 크게 움직이는 눈꺼풀 점의 UV 자리(눈 틈의 어두운 색)를 둘레 피부색(x dark)으로 메우고 가장자리를 섞음. 쓰기: python3 lidfill.py in.jpg base.json out.jpg 3 2.5 0.92
import sys,json,numpy as np
from PIL import Image,ImageDraw,ImageFilter
src,bj,out,dil,fea,dark=sys.argv[1],sys.argv[2],sys.argv[3],int(sys.argv[4]),float(sys.argv[5]),float(sys.argv[6])
d=json.load(open(bj));m=[m for m in d['meshes'] if m['name']=='body'][0]
uv=np.array(m['uv']).reshape(-1,2);idx=np.array(m['idx']).reshape(-1,3)
im=Image.open(src).convert('RGB');W,H=im.size;A=np.asarray(im).astype(float)
mask=Image.new('L',(W,H),0);dr=ImageDraw.Draw(mask)
for s in ('left','right'):
  mo=m['morph']['eye-%s-closure'%s];I=np.array(mo['i']);D=np.linalg.norm(np.array(mo['d']).reshape(-1,3),axis=1)
  big=set(I[D>D.max()*.35].tolist())
  for t in idx:
    if sum(int(v) in big for v in t)>=2:
      dr.polygon([(uv[v,0]*W,(1-uv[v,1])*H) for v in t],fill=255)
mask=mask.filter(ImageFilter.MaxFilter(2*dil+1))
M=np.asarray(mask)>0
# ring around mask for colour
ring=np.asarray(mask.filter(ImageFilter.MaxFilter(9)))>0
ring&=~M
col=np.median(A[ring],axis=0)*dark
fill=A.copy();fill[M]=col
# smooth inpaint: iterative blur constrained
F=Image.fromarray(fill.clip(0,255).astype('uint8'))
for _ in range(6):
  B=np.asarray(F.filter(ImageFilter.GaussianBlur(2))).astype(float);f2=np.asarray(F).astype(float);f2[M]=B[M];F=Image.fromarray(f2.astype('uint8'))
soft=np.asarray(mask.filter(ImageFilter.GaussianBlur(fea))).astype(float)[...,None]/255
res=A*(1-soft)+np.asarray(F).astype(float)*soft
Image.fromarray(res.clip(0,255).astype('uint8')).save(out,quality=92)
print('mask px',M.sum(),'col',col.round())
