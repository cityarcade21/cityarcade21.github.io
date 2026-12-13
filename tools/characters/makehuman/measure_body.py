# 몸 치수 재기(2026-12-12 인물1): python3 -I measure_body.py <모델.json>... → 키·가슴/허리/엉덩이 둘레(cm, 팔 뺀 단면 볼록 껍질)·부피(L). 몸무게 추정 = 부피 × 1.06kg
import json,sys,collections,numpy as np
from scipy.spatial import ConvexHull
def load(f):
  d=json.load(open(f));b=[m for m in d['meshes'] if m['name']=='body'][0]
  P=np.array(b['pos'],float);I=np.array(b['idx']).reshape(-1,3)
  bn=[x['name'] for x in d['bones']];si=np.array(b['skinIndex']).reshape(-1,4);sw=np.array(b['skinWeight']).reshape(-1,4)
  dom=[bn[si[i][np.argmax(sw[i])]] for i in range(len(P))]
  return P,I,dom,{x['name']:x for x in d['bones']}
def section(P,I,keep,h):
  pts=[]
  for t in I:
    if not all(keep[t]):continue
    y=P[t,1]
    for a,c in ((0,1),(1,2),(2,0)):
      ya,yc=y[a],y[c]
      if (ya-h)*(yc-h)<0:
        u=(h-ya)/(yc-ya);pts.append(P[t[a]]+(P[t[c]]-P[t[a]])*u)
  return np.array(pts)
def hullp(pts):
  q=pts[:,[0,2]];hu=ConvexHull(q);v=q[hu.vertices];return np.sum(np.linalg.norm(v-np.roll(v,1,0),axis=1))
for name in sys.argv[1:]:
  P,I,dom,B=load(name)
  arm=np.array([any(k in d for k in ('upperarm','lowerarm','twist','hand','thumb','index','middle','ring','pinky')) for d in dom])
  leg=np.array([any(k in d for k in ('thigh','calf','foot','ball')) for d in dom])
  keep=~arm
  y0,y1=P[:,1].min(),P[:,1].max()
  E=collections.Counter()
  for t in I:
    for a,c in ((t[0],t[1]),(t[1],t[2]),(t[2],t[0])):E[(min(a,c),max(a,c))]+=1
  bd=sum(1 for v in E.values() if v==1)
  v=P[I];vol=abs(np.einsum('ij,ij->i',v[:,0],np.cross(v[:,1],v[:,2])).sum()/6)  # units^3, unit=0.1m
  H=y1-y0
  # bust: max z among torso (non-arm non-leg) between 0.65H and 0.8H
  tor=(~arm)&(~leg)
  m=tor&(P[:,1]>y0+.62*H)&(P[:,1]<y0+.80*H)
  bz=np.argmax(np.where(m,P[:,2],-1e9));hb=P[bz,1]
  def circ(h):return hullp(section(P,I,keep,h))
  hs=np.arange(y0+.55*H,hb-.3,0.05);wc=[circ(h) for h in hs];hw=hs[int(np.argmin(wc))]
  hs2=np.arange(y0+.44*H,hw-.5,0.05);hc=[circ(h) for h in hs2];hh=hs2[int(np.argmax(hc))]
  print(f"{name}: 키 {H*10:.1f}cm  가슴 {circ(hb)*10:.1f}(높이 {(hb-y0)*10:.0f})  허리 {min(wc)*10:.1f}(높이 {(hw-y0)*10:.0f})  엉덩이 {max(hc)*10:.1f}(높이 {(hh-y0)*10:.0f})  부피 {vol*1e-3*1000:.1f}L  경계변 {bd}")
