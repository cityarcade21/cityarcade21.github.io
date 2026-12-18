import json,math,sys
def hull(P):
  P=sorted(set(P))
  if len(P)<3:return 0
  def cr(o,a,b):return (a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0])
  lo=[];up=[]
  for p in P:
    while len(lo)>=2 and cr(lo[-2],lo[-1],p)<=0:lo.pop()
    lo.append(p)
  for p in reversed(P):
    while len(up)>=2 and cr(up[-2],up[-1],p)<=0:up.pop()
    up.append(p)
  h=lo[:-1]+up[:-1];return sum(math.dist(h[i],h[(i+1)%len(h)]) for i in range(len(h)))
def load(specs):
  T=[];BN=None
  for f,names in specs:
    d=json.load(open(f))
    for m in d['meshes']:
      if m['name'] in names:
        P=m['pos'];I=m['idx'];BN=BN or [b['name'] for b in d['bones']];bn=BN;SI=m['skinIndex'];SW=m['skinWeight']
        arm=lambda v:sum(SW[4*v+j] for j in range(4) if any(k in bn[SI[4*v+j]] for k in ('upperarm','lowerarm','hand','finger','thumb','index','middle','ring','pinky')))>.3
        T+=[(P[I[i]],P[I[i+1]],P[I[i+2]]) for i in range(0,len(I),3) if not (arm(I[i]) or arm(I[i+1]) or arm(I[i+2]))]
        continue
        T+=[(P[I[i]],P[I[i+1]],P[I[i+2]]) for i in range(0,len(I),3)]
  return T
def section(T,y):
  pts=[]
  for tri in T:
    for a,b in ((tri[0],tri[1]),(tri[1],tri[2]),(tri[2],tri[0])):
      if (a[1]-y)*(b[1]-y)<0:
        t=(y-a[1])/(b[1]-a[1]);pts.append((a[0]+t*(b[0]-a[0]),a[2]+t*(b[2]-a[2])))
  # 몸통 덩어리만(x=0 근처에서 틈 1.2cm 넘으면 끊음)
  return hull([p for p in pts if abs(p[0])<2.8])
  xs=sorted(set(round(p[0],3) for p in pts))
  if not xs:return 0
  c=min(xs,key=abs);i=xs.index(c);lo=hi=c
  j=i
  while j>0 and xs[j]-xs[j-1]<.12:j-=1
  lo=xs[j];j=i
  while j<len(xs)-1 and xs[j+1]-xs[j]<.12:j+=1
  hi=xs[j]
  return hull([p for p in pts if lo-1e-6<=p[0]<=hi+1e-6])
def run(name,specs,scale,y0,y1):
  T=load(specs);H=y1-y0
  def rng(a,b,n=40):return [y0+H*(a+(b-a)*k/n) for k in range(n+1)]
  cm=lambda v:v*10*scale/2.54
  B=max((section(T,y),y) for y in rng(.68,.77));W=min((section(T,y),y) for y in rng(.58,.66) if section(T,y)>0)
  Hp=max((section(T,y),y) for y in rng(.45,.55));U=section(T,B[1]-.9/scale)
  print(name,'%.1f-%.1f-%.1f-%.1f'%(cm(B[0]),cm(U),cm(W[0]),cm(Hp[0])),'bust_y',round(B[1],2),'waist_y',round(W[1],2),'hip_y',round(Hp[1],2))
R='/home/user/cityarcade21.github.io/chars/'
for name,specs,sc in [('kay',[(R+'kay/_herobare.json',['body']),(R+'kay/outfits/_bare.json',['skin'])],1),
  ('ember',[(R+'ember/bikini_game.json',['body']),(R+'ember/outfits/_bare.json',['skin'])],1),
  ('bess',[(R+'bess/longtee_game.json',['body']),(R+'bess/outfits/_bare.json',['skin'])],1),
  ('maypark',[(R+'maypark/maybare_game.json',['body'])],1),('midori',[(R+'midori/midori_game.json',['body'])],1.0635)]:
  T=load(specs);ys=[p[1] for t in T for p in t];run(name,specs,sc,min(ys),max(ys))
