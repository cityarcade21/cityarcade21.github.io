# 미도리 킥복싱 의상 D(2026-12-17 미도리9, 사용자 선택 D: 흰 스포츠 브라 + 블랙 무에타이 반바지(빨간 허리띠·MIDORI 글자) + 빨간 장갑 + 빨간 정강이)
# 2026-12-17 미도리10 고침: ① 글자 반만 보임 ② 허리띠 청바지 고리 ③ 핫팬츠 모양 → 반바지를 새로 만듦(tools/midori_kbx_shorts.py, 원통 펼침 uv라 글자·허리띠를 그림판에 바로 그림)
#   ④ 브라 점 28,819개·찢어진 면 → 자료실 3006 대신 기본 몸에서 새로 만듦(MODE=bra, 674점) ⑤ MMA 장갑 → 손가락 없는 둥근 복싱 글러브를 손 뼈에 붙여 새로 만듦
# 재료(자료실 CC0): 1988 Leg Warmers (+ 반바지 9001·브라 9003 = 기본 몸에서 만든 것, 9002·9004는 무게용 같은 모양)
#  1) 받기: docs/HANDOFF.md '자료실 옷' 1단계(mpfb·assets.json → cloth/<번호>/, pip scipy)
#  2) python3 -I tools/midori_kbx_shorts.py <mpfb/data> <cloth> ; NM=9002 OFF=0 FL=0 python3 -I tools/midori_kbx_shorts.py <mpfb/data> <cloth>   (9001 반바지, 9002 무게 고르기용)
#     MODE=bra NM=9003 python3 -I tools/midori_kbx_shorts.py <mpfb/data> <cloth> ; MODE=bra NM=9004 OFF=0 python3 -I …   (브라)
#  3) cd tools/characters/makehuman/cloth_lib && python3 -I mh2outfit.py <mpfb/data> ../../../midori_fit/midori_targets.json ../../../../chars/midori/midori_game.json <cloth> <fit> 1988 9001 9002 9003 9004
#  4) python3 tools/midori_kbx.py <fit 폴더>  → chars/midori/outfits/kbx.json + chars/kay/outfits/kbx_{bra,glove,shin}.jpg·kbx_shorts.jpg
#  5) python3 tools/midori_fit/cover_hide.py chars/midori/midori_game.json chars/midori/outfits/kbx.json
#  주의: hide는 [시작,개수] 짝 목록 — 정렬·중복 제거하면 얼굴이 숨겨짐
import json,sys,os,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from scipy.spatial import cKDTree
F_=sys.argv[1];OUT='chars/kay/outfits/'
G=json.load(open('chars/midori/midori_game.json'));BN=[b['name'] for b in G['bones']];body=G['meshes'][0]
GP=np.array(body['pos'],float).reshape(-1,3);GI=np.array(body['idx']).reshape(-1,3);NS=len(body['skinIndex'])//len(GP)
GSI=np.array(body['skinIndex']).reshape(len(GP),NS);GSW=np.array(body['skinWeight']).reshape(len(GP),NS)
rnd=np.random.RandomState(1)
def jpg(a,n):Image.fromarray(np.clip(a,0,255).astype('uint8')).save(OUT+n,quality=90)

def twinW(m,twin):   # 무게: 같은 모양을 살 위에 놓은 twin의 점마다 가까운 게임 몸 점 3개 무게(자료실 원래 무게는 미도리 뼈와 달라 굽히면 살이 뚫고 나옴)
  A2=np.array(json.load(open(F_+'/'+twin+'.json'))['meshes'][0]['pos']);dd,kk=cKDTree(GP).query(A2,3);SI=[];SW=[]
  for v in range(len(A2)):
    ww={}
    for k,dk in zip(kk[v],dd[v]):
      for q in range(NS):ww[GSI[k,q]]=ww.get(GSI[k,q],0)+GSW[k,q]/(dk+.02)
    o=sorted(ww.items(),key=lambda x:-x[1])[:4];tot=sum(x[1] for x in o);SI+=[int(o[q][0]) if q<len(o) else 0 for q in range(4)];SW+=[round(o[q][1]/tot,3) if q<len(o) else 0 for q in range(4)]
  m['skinIndex']=SI;m['skinWeight']=SW;m['wrapU']=True;m['pants']=True;m['alpha']=False;m['order']=1;m['double']=True;return m

# ── 브라: 흰 스포츠 브라(9003, 원통 펼침 uv: v 0 밑가슴 띠 → 1 겨드랑이, 어깨끈은 1 넘음). 밑 띠는 연회색 고무줄
H2=512;bv=np.linspace(1.7,0,H2)[:,None]*np.ones((1,512));B=np.full((H2,512,3),238.)+rnd.normal(0,2,(H2,512,1))
B[bv<.13]=[205,205,208];B[(bv>=.13)&(bv<.15)]=[185,185,190]
jpg(B,'kbx_bra.jpg');bra=twinW(json.load(open(F_+'/9003.json'))['meshes'][0],'9004')
# 살 밖으로: 가까운 몸 점 8개의 법선 쪽 거리가 모두 GAP 이상이 되게 밀어냄(매끈하게 편 브라가 가슴 앞 살·꼭지 안으로 들어가는 것 막기)
GN=np.zeros_like(GP)
for k in range(3):GN[GI[:,k]]+=np.cross(GP[GI[:,1]]-GP[GI[:,0]],GP[GI[:,2]]-GP[GI[:,0]])
from collections import Counter as _C
GN/=np.linalg.norm(GN,axis=1,keepdims=True)+1e-9;_bt=cKDTree(GP);GAP=float(os.environ.get('GAP',.05))
BQ0=np.array(bra['pos'],float);_,WID=np.unique(np.round(BQ0,4),axis=0,return_inverse=True);WID=WID.ravel()   # 뒤 이음매(uv 나눈 같은 자리 점)는 한 점으로 봄
BQ=np.zeros((WID.max()+1,3));BQ[WID]=BQ0;WF=WID[np.array(bra['idx']).reshape(-1,3)]
_e=_C(tuple(sorted(e)) for f in WF for e in ((f[0],f[1]),(f[1],f[2]),(f[2],f[0])) if e[0]!=e[1]);_bd=np.zeros(len(BQ),bool)
for e,c in _e.items():
  if c==1:_bd[list(e)]=True
_nb=[set() for _ in range(len(BQ))]   # 게임 몸에 맞춘 뒤 한 번 더 매끈하게(미도리 몸 꼭지·가슴 골이 그대로 옮겨 와 있음)
for e in _e:_nb[e[0]].add(e[1]);_nb[e[1]].add(e[0])
for _ in range(int(os.environ.get('BSM',15))):
  for lam in (.5,-.53):
    BQ2=BQ.copy()
    for v in range(len(BQ)):
      n_=[u for u in _nb[v] if _bd[u]] if _bd[v] else list(_nb[v])   # 가장자리 점은 가장자리 이웃끼리
      if n_:BQ2[v]=BQ[v]+lam*(BQ[n_].mean(0)-BQ[v])
    BQ=BQ2
_dd,_kk=cKDTree(BQ).query(GP);INB=(_dd<.3)&~_bd[_kk]   # 브라 안쪽 몸 점(면이 숨겨짐) — 이 점들은 밀어낼 기준에서 뺌(꼭지 자국이 브라에 생기지 않게)
for _ in range(4):
  dd,kk=_bt.query(BQ,8)
  for v in range(len(BQ)):
    need=0;nn_=np.zeros(3)
    for k,dk in zip(kk[v],dd[v]):
      if dk>.35 or INB[k]:continue
      sd=(BQ[v]-GP[k])@GN[k];need=max(need,GAP-sd);nn_+=GN[k]
    if need>0:BQ[v]+=nn_/(np.linalg.norm(nn_)+1e-9)*need
bra['pos']=np.round(BQ[WID],4).tolist()

# ── 반바지 그림(원통 펼침: u .5 = 앞 가운데, v 0 밑단 → 1 허리). 그림판 위가 v=1
H=W=1024;y=np.linspace(1,0,H)[:,None];x=np.linspace(0,1,W)[None,:]
sheen=18+10*np.cos((x-.5)*2*np.pi*3)**2*(.6+.4*y)
L=sheen+rnd.normal(0,1.5,(H,W))
sh=np.stack([L,L*.96,L*1.05],-1)
RED=np.array([200,20,42.])
def band(v0,v1,col):
  r0,r1=max(0,int((1-v1)*H)),min(H,int((1-v0)*H));sh[r0:r1]=col*(0.9+0.1*np.cos((x[0]-.5)*2*np.pi*3)**2)[None,:,None]
band(.83,1.01,RED)                                  # 허리띠(약 6cm)
band(.83,.845,RED*.55);band(.985,1.01,RED*.55)      # 허리띠 위아래 박음질선
band(0,.035,RED)                                    # 밑단 빨간 테두리
im=Image.fromarray(np.clip(sh,0,255).astype('uint8'))
FT=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Black.otf',150)
t=Image.new('RGBA',(W,240),(0,0,0,0));d=ImageDraw.Draw(t);tw=d.textlength('MIDORI',font=FT)
d.text(((W-tw)/2,20),'MIDORI',font=FT,fill=(232,30,60,255),stroke_width=4,stroke_fill=(250,250,250,255))
tx=t.resize((int(W*.24),110),Image.LANCZOS)           # 앞 가운데 u .38~.62
im.paste(tx,(int(W*.5-tx.width/2),int((1-.80)*H)),tx)   # 허리띠 바로 아래(v .80~.69)
im.save(OUT+'kbx_shorts.jpg',quality=90)
sm=json.load(open(F_+'/9001.json'))['meshes'][0]
sm=twinW(sm,'9002')

# ── 복싱 글러브: 손·손가락 점의 주축으로 둥근 장갑 + 엄지 + 손목 띠(손 뼈 1.0, 손목 쪽은 가까운 몸 점 무게)
gl=Image.new('RGB',(512,256));g=np.zeros((256,512,3));gy=np.linspace(1,0,256)[:,None]
g[:]=RED*(0.85+0.15*np.cos(np.linspace(0,2*np.pi,512))[None,:,None]**2);g+=rnd.normal(0,3,g.shape)
r0=int((1-.30)*256);r1=int((1-.12)*256);g[r0:r1]=[24,22,26]          # 손목 검정 띠
g[int((1-.12)*256):]=[236,236,232]                                    # 손목 끝 흰 테
jpg(g,'kbx_glove.jpg')
def glove(side):
  bi={n:BN.index(n) for n in BN if n.endswith('_'+side) and (n.startswith(('hand','index','middle','ring','pinky','thumb')))}
  ids=list(bi.values());dom=GSI[np.arange(len(GP)),GSW.argmax(1)];hv=np.isin(dom,ids)
  Q=GP[hv];c=Q.mean(0);w,ev=np.linalg.eigh(np.cov((Q-c).T));ax=ev[:,::-1]       # 길이·너비·두께
  wr=np.array(G['bones'][BN.index('hand_'+side)]['head']);tip=np.array(G['bones'][BN.index('middle_03_'+side)]['tail'])
  a1=tip-wr;a1/=np.linalg.norm(a1);a3=ax[:,2]-a1*(ax[:,2]@a1);a3/=np.linalg.norm(a3);a2=np.cross(a3,a1)
  th=np.array(G['bones'][BN.index('thumb_02_'+side)]['head'])
  if (th-wr)@a2<0:a2=-a2                            # a2 = 엄지 쪽
  hl=np.linalg.norm(tip-wr)
  NU,NV=28,26;pos=[];uv=[];s_=[]
  for j in range(NV+1):
    s=j/NV;z=-.85+s*(hl*1.25+.85)                   # 손목 뒤 .85(띠)부터 손끝 너머까지
    if z<0:a,b=.40+.02*(z+.85),.38+.02*(z+.85)
    else:
      k=min(1,z/(.45*hl));e=np.sqrt(max(0,1-((z-.55*hl)/(.72*hl))**2)) if z>.55*hl else 1
      a=(.42+.24*k)*e+.02;b=(.40+.20*k)*e+.02
    for i in range(NU+1):
      q=i/NU*2*np.pi;p=wr+a1*z+a2*a*np.cos(q)+a3*b*np.sin(q)+a3*.06*(z>0)
      pos.append(p);uv.append((i/NU,s));s_.append(z)
  idx=[]
  for j in range(NV):
    for i in range(NU):
      A=j*(NU+1)+i;B=A+1;C=A+NU+1;D=C+1;idx+=[A,C,B,B,C,D]
  # 손끝 뚜껑·손목 뚜껑
  for j,rev in ((NV,0),(0,1)):
    cen=len(pos);ring=[j*(NU+1)+i for i in range(NU)];pos.append(np.mean([pos[r] for r in ring],0));uv.append((.5,j/NV));s_.append(s_[ring[0]])
    for i in range(NU):
      t3=[ring[i],ring[(i+1)%NU],cen];idx+=(t3[::-1] if rev else t3)
  # 엄지(작은 둥근 덩어리)
  off=len(pos);tc=wr+a1*hl*.45+a2*.50+a3*.12;tz=a1*.8+a2*.15;tz/=np.linalg.norm(tz)
  t2=np.cross(a3,tz);t2/=np.linalg.norm(t2)
  for j in range(9):
    for i in range(13):
      ph=j/8*np.pi;q=i/12*2*np.pi;p=tc+tz*.50*np.cos(ph)+(t2*.22*np.cos(q)+a3*.24*np.sin(q))*np.sin(ph)
      pos.append(p);uv.append((i/12,.6+.3*j/8));s_.append(1)
  for j in range(8):
    for i in range(12):
      A=off+j*13+i;B=A+1;C=A+13;D=C+1;idx+=[A,C,B,B,C,D]
  pos=np.array(pos);s_=np.array(s_)
  # 무게: 손(z>.1) = hand 1.0, 손목 띠는 가까운 몸 점(아래팔·손 섞임)
  _,nn=cKDTree(GP).query(pos,4);SI=np.zeros((len(pos),4),int);SW=np.zeros((len(pos),4))
  for v in range(len(pos)):
    if s_[v]>.1:SI[v,0]=bi['hand_'+side];SW[v,0]=1;continue
    ww={}
    for k in nn[v]:
      for q in range(NS):ww[GSI[k,q]]=ww.get(GSI[k,q],0)+GSW[k,q]
    o=sorted(ww.items(),key=lambda x:-x[1])[:4];tot=sum(x[1] for x in o)
    for q,(bb,xx) in enumerate(o):SI[v,q]=bb;SW[v,q]=xx/tot
  hidef=np.where(hv[GI].all(1))[0]
  return dict(name='kbxglove_'+side,pos=np.round(pos,4).tolist(),uv=np.round(uv,4).tolist(),idx=idx,skinIndex=SI.flatten().tolist(),
              skinWeight=np.round(SW,3).flatten().tolist(),order=1,double=False,rough=.45,wrapU=True,tex='kbx_glove.jpg'),hidef

n=np.random.RandomState(1).normal(0,5,(256,256));jpg(np.stack([190+n,18+n*.3,38+n*.3],-1),'kbx_shin.jpg')
out={'shape':'kbx','meshes':[],'hide':[]};hide=set()
def addhide(H):
  for s,c in zip(H[0::2],H[1::2]):hide.update(range(s,s+c))
for ff,tx,MM in [('9003','kbx_bra.jpg',bra),('9001','kbx_shorts.jpg',sm),('1988','kbx_shin.jpg',None)]:
  M=json.load(open(F_+'/'+ff+'.json'))
  mm=MM or M['meshes'][0];mm['tex']=tx;mm['pants']=True;   # 치마 아님(dance.js skirt()가 정강이·반바지를 치마로 보고 허벅지 숨김을 풀었음)
  mm['name']='mh'+ff;out['meshes'].append(mm);addhide(M.get('hide',[]))
# 브라 밑 몸 면: 세 점 모두 브라 안쪽 점(가장자리 아님)에서 .3 안이면 숨김(브라가 꽉 끼어 살이 브라 앞으로 나오는 자리 — cover_hide는 바깥 방향만 봄)
BP2=np.array(bra['pos'],float);BI2=np.array(bra['idx']).reshape(-1,3);from collections import Counter as _C
_e=_C(tuple(sorted(e)) for f in BI2 for e in ((f[0],f[1]),(f[1],f[2]),(f[2],f[0])));_bd=np.zeros(len(BP2),bool)
for e,c in _e.items():
  if c==1:_bd[list(e)]=True
_dd,_kk=cKDTree(BP2).query(GP);_in=(_dd<.3)&~_bd[_kk];hide.update(np.where(_in[GI].all(1))[0].tolist())
for sd in (('l','r') if os.environ.get('GLOVE')=='1' else ()):   # 글러브는 사용자 지시로 일단 뺌(2026-12-17 "글러브는 일단 벗는다"), GLOVE=1이면 넣음
  m,h=glove(sd);out['meshes'].append(m);hide.update(h.tolist())
L=sorted(hide);i=0
while i<len(L):
  j=i
  while j+1<len(L) and L[j+1]==L[j]+1:j+=1
  out['hide']+=[L[i],j-i+1];i=j+1
json.dump(out,open('chars/midori/outfits/kbx.json','w'),separators=(',',':'));print('kbx.json',len(out['meshes']),'meshes',sum(len(m['pos']) for m in out['meshes']),'점')
