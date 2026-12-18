# 미도리 아이돌 의상 4벌 묶기(2026-12-18 미도리14): tools/midori_idol_gen.py → mh2outfit.py로 맞춘 조각(<fit>/<번호>.json)에 그림을 그려
# chars/midori/outfits/idol_{a,b,c,d}.json + chars/kay/outfits/idol*.jpg|png 를 만든다. 그 뒤 cover_hide.py를 옷마다 한 번.
#   python3 tools/midori_idol.py <fit 폴더>
import json,sys,os,numpy as np
from PIL import Image,ImageDraw
FIT=sys.argv[1];OUT='chars/kay/outfits/';rnd=np.random.RandomState(7)
def grid(H,W):return np.mgrid[0:H,0:W]
def save(a,n,alpha=False):
  a=np.clip(a,0,255).astype('uint8')
  if alpha:Image.fromarray(a,'RGBA').save(OUT+n,optimize=True)
  else:Image.fromarray(a[...,:3]).save(OUT+n,quality=88)
  return n
def plain(col,n,noise=3,S=256):
  a=np.ones((S,S,3))*col+rnd.normal(0,noise,(S,S,1));return save(a,n)
def glitter(col,n,S=1024,dens=.06,amp=70):   # 반짝이: 바탕 + 밝은 점·어두운 점(작은 조각)
  a=np.ones((S,S,3))*col+rnd.normal(0,6,(S,S,1))
  m=rnd.rand(S//2,S//2);m=np.kron(m,np.ones((2,2)))
  a[m<dens]+=amp;a[(m>dens)&(m<dens*2.2)]-=amp*.5;a[m<dens*.15]=255
  return save(a,n)
def sequin(col,n,S=1024,cell=16):   # 스팽글: 비늘처럼 엇갈린 동그라미, 위쪽이 밝음
  y,x=grid(S,S);col=np.array(col,float);a=np.zeros((S,S,3))
  r=(y//cell)%2;xx=(x+r*cell//2)%cell-cell/2;yy=y%cell-cell/2;d=np.hypot(xx,yy)/(cell/2)
  sh=np.clip(1.15-.5*(yy/(cell/2))-.25*d,0,1.6)[...,None];a=col*sh*(.85+.3*rnd.rand(S//cell+1,S//cell+1)[(y//cell),(x//cell)][...,None])
  a[d>.95]=col*.45;spark=(rnd.rand(S//cell+1,S//cell+1)<.08)[(y//cell),(x//cell)]&(d<.45);a[spark]=255
  return save(a,n)

# 조각 불러오기
def piece(num,tex,pants=True,**kw):
  m=json.load(open(f'{FIT}/{num}.json'));me=m['meshes'][0];me['tex']=tex;me['wrapU']=True;me['double']=True;me['order']=me.get('order',1)
  if pants:me['pants']=True   # 치마 아님(dance.js skirt()가 건드리지 않게)
  me.setdefault('alpha',False);me.update(kw);return me,m.get('hide',[])

def boots(n,col,top=None,sheen=0,S=512):   # 다리 uv: v 0 발바닥 → 1 윗단, u .5 = 앞
  y,x=grid(S,S);v=1-y/S;u=x/S;a=np.ones((S,S,3))*col+rnd.normal(0,3,(S,S,1))
  if sheen:a+=sheen*np.cos((u-.5)*2*np.pi*2)[...,None]**8
  a[v<.035]=[30,28,30]                                    # 밑창
  if top is not None:a[v>.955]=top
  return save(a,n)


# 드레이프(게임 몸 자리에서): 윗옷이 가슴 모양을 그대로 따르지 않게 ① 높이마다 몸통 단면 볼록 껍질 밖으로(가슴 사이 메움)
# ② 앞쪽은 위 점에서 FALL 기울기로 흘러내리게(가슴 밑 메움). 팔 뼈 무게가 큰 점(소매)은 건드리지 않음. followers = 같은 이동을 받을 테두리 조각
from scipy.spatial import ConvexHull,cKDTree
_G=json.load(open('chars/midori/midori_game.json'));_BN=[b['name'] for b in _G['bones']]
_ARMB=np.array([n.startswith(('upperarm','lowerarm','hand','index','middle','ring','pinky','thumb','clavicle')) for n in _BN])
def drape(me,IT=20,followers=()):
  """몸통 점(팔 무게 .15 미만)을 게임 몸 자리에서 Taubin으로 고르게(가슴 꼭지·골 모양이 옷에 그대로 옮지 않게). 가장자리 점은 가장자리 이웃끼리"""
  P=np.array(me['pos'],float);SI=np.array(me['skinIndex']).reshape(len(P),4);SW=np.array(me['skinWeight']).reshape(len(P),4)
  armw=(SW*_ARMB[SI]).sum(1)
  _,gid=np.unique(np.round(P,4),axis=0,return_inverse=True);gid=gid.ravel();G=gid.max()+1
  Q=np.zeros((G,3));Q[gid]=P;tor=np.zeros(G,bool);tor[gid[armw<.15]]=True
  from collections import Counter
  I=gid[np.array(me['idx']).reshape(-1,3)];E=Counter(tuple(sorted((f[k],f[k-1]))) for f in I for k in range(3) if f[k]!=f[k-1])
  nb=[set() for _ in range(G)];bn=[set() for _ in range(G)]
  for (a,b),c in E.items():
    nb[a].add(b);nb[b].add(a)
    if c==1:bn[a].add(b);bn[b].add(a)
  ids=[g for g in np.where(tor)[0] if nb[g]];NB=[list(bn[g]) if bn[g] else list(nb[g]) for g in ids];ids=np.array(ids)
  for it in range(IT):
    for lam in (.5,-.53):
      avg=np.array([Q[n].mean(0) for n in NB]);Q[ids]=Q[ids]+lam*(avg-Q[ids])
  D=Q[gid]-P;me['pos']=np.round(Q[gid],4).tolist()
  for f in followers:
    F2=np.array(f['pos'],float);_,kk=cKDTree(P).query(F2);f['pos']=np.round(F2+D[kk],4).tolist()

OUTF={}
# ── A 걸그룹 무대 반짝이: 은빛 반짝이 크롭 탑 + 분홍 크롭 재킷, 분홍 플리츠 미니스커트(금색 허리띠), 흰 롱부츠(분홍 윗단)
PINK=[255,79,163];GOLD=[224,184,74]
S=1024;y,x=grid(S,S);v=1-y/S;u=x/S
sk=np.ones((S,S,3))*PINK*(.78+.22*np.abs(((u*28)%1)-.5)[...,None]*2)+rnd.normal(0,3,(S,S,1))   # 주름 28: 접힘마다 밝기
sk[v>.92]=GOLD;sk[(v>.915)&(v<.925)]=np.array(GOLD)*.6;sk[v<.02]=np.array(PINK)*.6
save(sk,'idolA_skirt.jpg')
OUTF['idol_a']=[piece(9101,glitter([205,205,215],'idolA_top.jpg')),piece(9102,glitter([240,85,165],'idolA_jacket.jpg',dens=.02,amp=40)),
                piece(9103,'idolA_skirt.jpg',pants=False),piece(9104,boots('idolA_boots.jpg',[246,246,248],top=PINK,sheen=12))]
# ── B 스팽글 원피스: 보라 스팽글 끈 원피스(짧은 A라인), 검정 니삭스, 은빛 앵클부츠
glitter([118,46,235],'idolB_dress.jpg',dens=.10,amp=60)
OUTF['idol_b']=[piece(9201,'idolB_dress.jpg'),piece(9202,'idolB_dress.jpg',pants=False),
                piece(9203,boots('idolB_socks.jpg',[32,20,46],top=[60,40,80])),piece(9204,boots('idolB_boots.jpg',[120,120,135],sheen=70))]
# ── C 걸크러시 블랙: 검정 코르셋 탑(빨간 끈) + 검정 짧은 재킷, 가죽 반바지(체인), 망사 스타킹, 검정 롱부츠(빨간 윗단)
RED=[210,20,30]
a=np.ones((S,S,3))*22+rnd.normal(0,3,(S,S,1))
for k in range(1,12):a[:,int(k/12*S)-2:int(k/12*S)+2]=34   # 뼈대 박음질(세로)
im=Image.fromarray(np.clip(a,0,255).astype('uint8'));d=ImageDraw.Draw(im)
cx=S*.5;ys=np.linspace(S*.06,S*.94,9)
for i in range(len(ys)-1):                                  # 앞 가운데 빨간 끈(X자)
  d.line([(cx-34,ys[i]),(cx+34,ys[i+1])],fill=tuple(RED),width=9);d.line([(cx+34,ys[i]),(cx-34,ys[i+1])],fill=tuple(RED),width=9)
for yy in ys:
  for sx in (-38,38):d.ellipse([cx+sx-7,yy-7,cx+sx+7,yy+7],fill=(190,190,195))
im.save(OUT+'idolC_corset.jpg',quality=88)
lt=np.ones((S,S,3))*20+rnd.normal(0,4,(S,S,1))+10*np.cos((u-.5)*2*np.pi*3)[...,None]**6     # 가죽 윤기
save(lt,'idolC_jacket.jpg')
sh=lt.copy();sh[v>.86]=[40,38,40];sh[(v>.86)&(v<.87)]=90;sh[v>.995]=90                      # 허리띠
for k in range(16):                                         # 허리띠 은 징
  cxx=int((k+.5)/16*S);sh[int((1-.93)*S)-6:int((1-.93)*S)+6,cxx-6:cxx+6]=215
im=Image.fromarray(np.clip(sh,0,255).astype('uint8'));d=ImageDraw.Draw(im)
for side in (.30,.70):                                      # 옆 체인(늘어진 고리)
  pts=[(S*(side-.09+.18*t),S*(1-.84)+S*.16*np.sin(np.pi*t)) for t in np.linspace(0,1,14)]
  for p in pts:d.ellipse([p[0]-11,p[1]-7,p[0]+11,p[1]+7],outline=(205,205,212),width=4)
im.save(OUT+'idolC_shorts.jpg',quality=88)
y2,x2=grid(1024,1024);net=np.zeros((1024,1024,4))                                          # 망사: 다이아몬드 그물, 구멍은 투명
c1=((x2+y2)%(1024/24)<4.5)|((x2-y2)%(1024/24)<4.5)
net[c1]=[18,18,20,255];save(net,'idolC_net.png',alpha=True)
OUTF['idol_c']=[piece(9301,'idolC_corset.jpg'),piece(9302,'idolC_jacket.jpg'),piece(9303,'idolC_shorts.jpg'),
                piece(9304,'idolC_net.png',alpha=True,order=2),piece(9305,boots('idolC_boots.jpg',[22,22,24],top=RED,sheen=14))]
# ── D 화이트 골드 퀸: 흰 제복풍 크롭 재킷(금 견장·금 줄), 흰 하이웨이스트 쇼츠(금 허리띠), 금빛 롱부츠
WH=[246,246,242]
jk=np.ones((S,S,3))*WH+rnd.normal(0,2.5,(S,S,1))
jk[:,int(.5*S)-5:int(.5*S)+5]=GOLD
for c in (.5-.16,.5+.16):jk[:,int(c*S)-3:int(c*S)+3]=GOLD                                  # 앞 금 줄 두 줄
im=Image.fromarray(np.clip(jk,0,255).astype('uint8'));d=ImageDraw.Draw(im)
im.save(OUT+'idolD_jacket.jpg',quality=88)
ds=np.ones((S,S,3))*WH+rnd.normal(0,2.5,(S,S,1));ds[v>.80]=GOLD;ds[(v>.80)&(v<.81)]=[150,115,40];ds[v>.865]=WH;ds[v<.03]=[235,235,230]
ds[int((1-.835)*S)-26:int((1-.835)*S)+26,int(.5*S)-30:int(.5*S)+30]=[250,215,110]            # 버클
save(ds,'idolD_shorts.jpg')
ep=np.ones((256,256,3))*GOLD+rnd.normal(0,6,(256,256,1));ep[:,::16]=[170,130,50];save(ep,'idolD_epaulet.jpg')
OUTF['idol_d']=[piece(9402,'idolD_jacket.jpg'),piece(9405,glitter(GOLD,'idolD_trim.jpg',S=256,dens=.05,amp=45)),
                piece(9406,'idolD_epaulet.jpg'),piece(9403,'idolD_shorts.jpg'),piece(9404,boots('idolD_boots.jpg',GOLD,top=[245,215,120],sheen=40))]

def wsmooth(me,IT=25,band=None):
  """뼈 무게를 천 이웃끼리 고르게(반바지 가랑이: 허벅지↔골반 무게가 1칸 만에 바뀌어 쪼그리면 구김·톱니가 생김)"""
  P=np.array(me['pos'],float);n=len(P);SI=np.array(me['skinIndex']).reshape(n,4);SW=np.array(me['skinWeight']).reshape(n,4);NB=len(_BN)
  W=np.zeros((n,NB));np.add.at(W,(np.repeat(np.arange(n),4),SI.ravel()),SW.ravel())
  _,gid=np.unique(np.round(P,4),axis=0,return_inverse=True);gid=gid.ravel();G=gid.max()+1;WG=np.zeros((G,NB));np.add.at(WG,gid,W);WG/=np.bincount(gid,minlength=G)[:,None]
  I=gid[np.array(me['idx']).reshape(-1,3)];nb=[set() for _ in range(G)]
  for f in I:
    for k in range(3):
      if f[k]!=f[k-1]:nb[f[k]].add(f[k-1]);nb[f[k-1]].add(f[k])
  PG=np.zeros((G,3));PG[gid]=P;sel=[g for g in range(G) if nb[g] and (band is None or band(PG[g]))];NBL=[list(nb[g]) for g in sel];sel=np.array(sel)
  for it in range(IT):WG[sel]=.5*WG[sel]+.5*np.array([WG[l].mean(0) for l in NBL])
  W=WG[gid];o=np.argsort(-W,1)[:,:4];w=np.take_along_axis(W,o,1);w/=w.sum(1,keepdims=True)+1e-9
  me['skinIndex']=o.ravel().tolist();me['skinWeight']=np.round(w,3).ravel().tolist()
WS={'idol_c':[2],'idol_d':[3]}   # 반바지
DR={'idol_a':[(1,[]),(3,[])],'idol_b':[(0,[]),(2,[]),(3,[])],'idol_c':[(1,[]),(2,[]),(3,[]),(4,[])],'idol_d':[(0,[1,2]),(3,[]),(4,[])]}   # 2026-12-18 사용자 "매끄럽지않은부분 다듬기": 부츠·양말·반바지·망사도   # 드레이프할 조각 번호, 같이 옮길 테두리 조각
for sid,L in OUTF.items():
  for k in WS.get(sid,[]):wsmooth(L[k][0])
  for k,fl in DR.get(sid,[]):drape(L[k][0],followers=[L[j][0] for j in fl])
K=json.load(open('chars/midori/outfits/kbx.json'))
for sid,L in OUTF.items():
  hide=set()
  for me,h in L:
    for s,c in zip(h[0::2],h[1::2]):hide.update(range(s,s+c))
  out={'shape':sid,'meshes':[me for me,_ in L],'hide':[]};H=sorted(hide);i=0
  while i<len(H):
    j=i
    while j+1<len(H) and H[j+1]==H[j]+1:j+=1
    out['hide']+=[H[i],j-i+1];i=j+1
  for k in ('HSLIM','NECKFIX','BODYFIT'):
    if k in K:out[k]=K[k]
  json.dump(out,open(f'chars/midori/outfits/{sid}.json','w'),separators=(',',':'))
  print(sid,len(out['meshes']),'meshes',sum(len(m['pos']) for m in out['meshes']),'점', {m['name']:m['tex'] for m in out['meshes']})
