# 메이 딜러복·간호사복 시안 8벌: 장교복(officer)·승무원복(kal) 모양을 나누고 색칠
# 메이8(2026-12-18): 딜러 A~D(장교복·승무원복 바탕)·간호사 A~D 시안. python3 tools/may_uniform.py <출력폴더/> → <키>.json(옷 모양)+그림, tex.json(메시별 그림). 보기: tools/characters/makehuman/outfits/view.html?base=/chars/maypark/maybare_game.json&outfit=<json>&texmap=<tex.json 값>
import json,sys,copy,numpy as np
from PIL import Image,ImageDraw,ImageFilter
R='/home/user/cityarcade21.github.io/';OUT=sys.argv[1]
B=json.load(open(R+'chars/maypark/maybare_game.json'));BN=[b['name'] for b in B['bones']];BD={b['name']:b for b in B['bones']}
body=next(m for m in B['meshes'] if m['name']=='body');BP=np.array(body['pos']);BF=np.array(body['idx']).reshape(-1,3)
ARM={i for i,n in enumerate(BN) if any(n.startswith(k) for k in('upperarm','lowerarm','hand','index','middle','ring','pinky','thumb'))}
LOW={i for i,n in enumerate(BN) if any(n.startswith(k) for k in('lowerarm','hand','index','middle','ring','pinky','thumb'))}
def wsum(m,S):
  I=np.array(m['skinIndex']).reshape(-1,4);W=np.array(m['skinWeight']).reshape(-1,4)
  return (W*np.isin(I,list(S))).sum(1)
def tup(P):  # 위팔 뼈를 따라 얼마나 내려갔나(0 어깨 → 1 팔꿈치)
  t=np.zeros(len(P))
  for s,sg in(('l',1),('r',-1)):
    h=np.array(BD['upperarm_'+s]['head']);e=np.array(BD['upperarm_'+s]['tail']);d=e-h
    k=(P[:,0]*sg>0);t[k]=((P[k]-h)@d)/(d@d)
  return t
def sub(m,keep):  # 삼각형 일부만 남긴 메시
  F=np.array(m['idx']).reshape(-1,3)[keep];u=np.unique(F);mp=-np.ones(len(m['pos']),int);mp[u]=np.arange(len(u))
  n=dict(m);n['pos']=[m['pos'][i] for i in u];n['uv']=[m['uv'][i] for i in u]
  n['skinIndex']=sum((m['skinIndex'][4*i:4*i+4] for i in u),[]);n['skinWeight']=sum((m['skinWeight'][4*i:4*i+4] for i in u),[])
  n['idx']=mp[F].ravel().tolist();n.pop('n',None)
  if 'col' in m:n['col']=[m['col'][i] for i in u]
  return n
def hide_set(h):
  s=set()
  for i in range(0,len(h),2):s.update(range(h[i],h[i]+h[i+1]))
  return s
def hide_list(s):
  s=sorted(s);o=[]
  for f in s:
    if o and o[-2]+o[-1]==f:o[-1]+=1
    else:o+=[f,1]
  return o
BA=wsum(body,ARM);BL=wsum(body,LOW);BT=tup(BP)
TS=.12;VY=None;DROPCOL=True
def comps(m):
  P=np.round(np.array(m['pos']),3);_,w=np.unique(P,axis=0,return_inverse=True);w=w.ravel();F=w[np.array(m['idx']).reshape(-1,3)];p=list(range(w.max()+1))
  def f(x):
    while p[x]!=x:p[x]=p[p[x]];x=p[x]
    return x
  for a,b,c in F:
    for u,v in((a,b),(b,c)):
      ru,rv=f(u),f(v)
      if ru!=rv:p[ru]=rv
  return np.array([f(i) for i in F[:,0]])
def split(O,jn,mode,cut=.5):
  """jn 재킷을 몸판(vest)·소매(sleeve)로. mode 'long' 긴소매 / 'short' 짧게 / 'none' 소매 없음"""
  j=next(m for m in O['meshes'] if m['name']==jn);P=np.array(j['pos']);F=np.array(j['idx']).reshape(-1,3)
  C3=P[F].mean(1);L=wsum(j,LOW)[F].max(1);t=tup(P)[F].max(1);tc=tup(C3)
  dd=np.full(len(C3),9.)
  for sd,sg in(('l',1),('r',-1)):
    h=np.array(BD['upperarm_'+sd]['head']);e=np.array(BD['upperarm_'+sd]['tail']);d=e-h;k=C3[:,0]*sg>0
    q=np.clip(((C3[k]-h)@d)/(d@d),0,1);dd[k]=np.linalg.norm(C3[k]-(h+q[:,None]*d),axis=1)
  lab=comps(j);sl=np.zeros(len(F),bool);col=np.zeros(len(F),bool)
  for l in np.unique(lab):
    k=lab==l;c=C3[k].mean(0)
    if abs(c[0])>1.5:sl|=k
    elif c[1]>5.6 and k.sum()<len(F)*.2:col|=k
  print(jn,'조각',[(int((lab==l).sum())) for l in np.unique(lab)])
  if VY is not None:  # 앞 V 파기
    yb,yt,w=VY;cut_v=(C3[:,2]>0)&(C3[:,1]>yb)&(np.abs(C3[:,0])<w*(C3[:,1]-yb)/(yt-yb));keepv=~cut_v
  else:keepv=np.ones(len(F),bool)
  O['meshes'].remove(j);O['meshes'].insert(0,dict(sub(j,~sl&keepv&~(col if DROPCOL else 0)),name='vest'))
  if mode=='long':O['meshes'].insert(1,dict(sub(j,sl),name='sleeve'))
  elif mode=='short':
    k=sl&(L<.3)&(t<cut);sv=dict(sub(j,k),name='sleeve');hem(sv,cut-.04);O['meshes'].insert(1,sv)
  if mode!='long':  # 드러나는 팔 살 다시 보이게
    hs=hide_set(O['hide']);fa=BA[BF].mean(1);ft=BT[BF].min(1);fl=BL[BF].max(1)
    show=(fa>.5)&((ft>(cut-.08) if mode=='short' else ft>-1)|(fl>.3))
    O['hide']=hide_list(hs-set(np.where(show)[0].tolist()))
  return O
def border(m):
  from collections import Counter
  F=np.array(m['idx']).reshape(-1,3);E=Counter(tuple(sorted(e)) for f in F for e in((f[0],f[1]),(f[1],f[2]),(f[2],f[0])));b=np.zeros(len(m['pos']),bool)
  for e,c in E.items():
    if c==1:b[list(e)]=True
  return b
def hem(m,c):
  P=np.array(m['pos']);t=tup(P);b=border(m)&(t>c-.12)
  for sd,sg in(('l',1),('r',-1)):
    h=np.array(BD['upperarm_'+sd]['head']);e=np.array(BD['upperarm_'+sd]['tail']);d=e-h;k=b&(P[:,0]*sg>0)
    P[k]+=(c-t[k])[:,None]*d
  m['pos']=P.round(4).tolist()
def vtrim(O,sn):  # 셔츠는 V 안쪽만 남김(겉옷 밑에서 비치지 않게)
  if VY is None:return
  sh=next(m for m in O['meshes'] if m['name']==sn);P=np.array(sh['pos']);F=np.array(sh['idx']).reshape(-1,3);C3=P[F].mean(1);yb,yt,w=VY
  k=(C3[:,2]>0)&(C3[:,1]>yb-.25)&(np.abs(C3[:,0])<w*(C3[:,1]-yb+.25)/(yt-yb)+.18)
  i=O['meshes'].index(sh);O['meshes'][i]=dict(sub(sh,k),name=sn)
def drop(O,names):O['meshes']=[m for m in O['meshes'] if m['name'] not in names];return O
# ── 그림
rng=np.random.default_rng(3)
def cloth(size,col,noise=6):
  a=np.ones((size,size,3))*np.array(col,float);a+=rng.normal(0,noise,(size,size,1));return a
def toimg(a):return Image.fromarray(np.clip(a,0,255).astype(np.uint8))
def uvpx(uv,S=1024):return (uv[0]*S,(1-uv[1])*S)
def dots(img,m,mask,col,r):
  d=ImageDraw.Draw(img)
  for i in np.where(mask)[0]:
    x,y=uvpx(m['uv'][i],img.size[0]);d.ellipse([x-r,y-r,x+r,y+r],fill=col)
def front(m,y0,y1,xw=.12):
  P=np.array(m['pos']);return (np.abs(P[:,0])<xw)&(P[:,1]>y0)&(P[:,1]<y1)&(P[:,2]>.3)
def atlas(quads,S=1024):
  a=np.zeros((S,S,3))
  for (x,y),col in quads.items():a[y*S//2:(y+1)*S//2,x*S//2:(x+1)*S//2]=cloth(S//2,col)
  return a
def save(img,name):img.convert('RGB').save(OUT+name,quality=90);return name
OFF=json.load(open(R+'chars/maypark/outfits/officer.json'));KAL=json.load(open(R+'chars/maypark/outfits/kal.json'))
def heel(col,name):toimg(np.ones((16,16,3))*np.array(col)).save(OUT+name);return name
heel((20,20,22),'h_black.jpg');heel((242,242,240),'h_white.jpg')
def solid(col,name,extra=None,m=None):
  im=toimg(cloth(256,col,5))
  if extra:extra(im)
  return save(im,name)
C={}
def officer_set(key,mode,vest,shirt,pants,neck,sleevecol=None,garter=None,shoe='h_black.jpg',vbtn=(201,162,74),trim=None,cut=.5):
  global VY;VY=(4.5,6.4,.85) if key[0]=='d' else (4.95,6.4,.6)
  O=split(copy.deepcopy(OFF),'offjk',mode,cut);vtrim(O,'offsh')
  BC=BP[BF].mean(1);bk=(BC[:,2]<0.05)&(BC[:,1]>2.6)&(BC[:,1]<6.0)&(np.abs(BC[:,0])<1.1)&(BA[BF].mean(1)<.3)   # 등 살이 조끼를 뚫고 비침(올림머리로 드러남)
  O['hide']=hide_list(hide_set(O['hide'])|set(np.where(bk)[0].tolist()))
  v=next(m for m in O['meshes'] if m['name']=='vest');sh=next(m for m in O['meshes'] if m['name']=='offsh')
  im=toimg(atlas({(0,0):vest,(1,0):shirt,(0,1):pants,(1,1):pants}))
  if vbtn:dots(im,v,front(v,2.4,4.6,.035),vbtn,4)
  if trim:  # 조끼 V 테두리: 몸판 앞 가장자리 점
    P=np.array(v['pos']);F=np.array(v['idx']).reshape(-1,3);from collections import Counter
    E=Counter(tuple(sorted(e)) for f in F for e in((f[0],f[1]),(f[1],f[2]),(f[2],f[0])));bd=np.zeros(len(P),bool)
    for e,c in E.items():
      if c==1:bd[list(e)]=True
    yb,yt,w=VY;dots(im,v,bd&(P[:,2]>.6)&(P[:,1]>yb-.1)&(P[:,1]<5.85)&(np.abs(P[:,0])<w*(P[:,1]-yb)/(yt-yb)+.12),trim,5)
  if neck=='bow':
    P=np.array(sh['pos']);top=P[:,1].max();k=front(sh,top-.45,top+1,.34);dots(im,sh,k,(20,20,22),9)
  elif neck=='redbow':
    P=np.array(sh['pos']);top=P[:,1].max();k=front(sh,top-.45,top+1,.34);dots(im,sh,k,(190,22,38),9)
  elif neck=='tie':
    P=np.array(sh['pos']);top=P[:,1].max();k=front(sh,0,top+1,.09);dots(im,sh,k,(20,20,22),8)
  tx={'vest':save(im,key+'.jpg'),'offsh':key+'.jpg','offpt':key+'.jpg','heels':shoe}
  if mode!='none':
    s=next(m for m in O['meshes'] if m['name']=='sleeve')
    def g(img):
      if garter:t=tup(np.array(s['pos']));dots(img,s,(t>.5)&(t<.62),garter,4)
    S=toimg(cloth(1024,sleevecol or shirt,5))
    if garter:g(S)
    tx['sleeve']=save(S,key+'_sl.jpg')
  if key=='nB':
    L=split(copy.deepcopy(OFF),'offjk','long');ls=next(m for m in L['meshes'] if m['name']=='sleeve');ls=dict(ls,name='inner')
    P=np.array(ls['pos']);t=tup(P);k=t<.55
    for sd,sg in(('l',1),('r',-1)):
      h=np.array(BD['upperarm_'+sd]['head']);e=np.array(BD['upperarm_'+sd]['tail']);d=e-h;kk=k&(P[:,0]*sg>0);q=np.clip(((P[kk]-h)@d)/(d@d),0,1)[:,None];ax=h+q*d
      P[kk]=ax+(P[kk]-ax)*.93   # 겉소매 안쪽으로 조금 줄임
    ls['pos']=P.round(4).tolist();O['meshes'].insert(2,ls);O['hide']=OFF['hide'];tx['inner']=save(toimg(cloth(256,W,4)),key+'_in.jpg')
  json.dump(O,open(OUT+key+'.json','w'));C[key]=tx
W=(246,246,242)
officer_set('dA','long',(26,26,30),W,(24,24,28),'bow')
officer_set('dC','long',(18,18,20),(36,36,40),(20,20,24),'redbow',trim=(212,175,55))
officer_set('dD','long',(58,60,66),W,(28,29,33),'tie',garter=(201,162,74))
officer_set('nA','short',(36,54,94),(36,54,94),(36,54,94),None,shoe='h_white.jpg',vbtn=None)
officer_set('nB','short',(140,195,232),W,(140,195,232),None,sleevecol=(140,195,232),shoe='h_white.jpg',vbtn=None)
officer_set('nD','short',(107,31,53),(107,31,53),(107,31,53),None,shoe='h_black.jpg',vbtn=None)
# 승무원복 바탕: 딜러 B(버건디 조끼+검정 치마), 간호사 C(흰 원피스)
def kal_set(key,mode,jk,shirt,skirt,neck,shoe,sleevecol=None,keep=(),cut=.5,vbtn=(201,162,74)):
  global VY;VY=None
  O=drop(split(copy.deepcopy(KAL),'jacket',mode,cut),[n for n in('scarf','pin','badge') if n not in keep])
  v=next(m for m in O['meshes'] if m['name']=='vest');sh=next(m for m in O['meshes'] if m['name']=='sshirt')
  im=toimg(atlas({(0,0):jk,(1,0):shirt,(0,1):skirt,(1,1):(212,180,90)}))
  if vbtn:dots(im,v,front(v,2.4,4.6,.035),vbtn,4)
  if neck=='bow':
    P=np.array(sh['pos']);top=P[:,1].max();dots(im,sh,front(sh,top-.45,top+1,.34),(20,20,22),9)
  tx={'vest':save(im,key+'.jpg'),'sshirt':key+'.jpg','skirt':key+'.jpg','heels':shoe}
  for n in keep:tx[n]=key+'.jpg'
  if mode!='none':tx['sleeve']=save(toimg(cloth(1024,sleevecol or shirt,5)),key+'_sl.jpg')
  json.dump(O,open(OUT+key+'.json','w'));C[key]=tx
kal_set('dB','long',(110,28,42),W,(24,24,28),'bow','h_black.jpg',keep=('badge',))
kal_set('nC','short',W,W,W,None,'h_white.jpg',vbtn=(200,200,200))
json.dump(C,open(OUT+'tex.json','w'),indent=0)
print('ok',list(C))
