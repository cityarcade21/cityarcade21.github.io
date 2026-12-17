# 미도리 킥복싱 의상 D(2026-12-17 미도리9, 사용자 선택 D: 흰 스포츠 브라 + 블랙 무에타이 반바지(빨간 허리띠·MIDORI 글자) + 빨간 장갑 + 빨간 정강이)
# 재료(자료실 CC0): 3006 Sports Bra, 2800 Jean Shorts, 95 MMA gloves, 1988 Leg Warmers
#  1) 받기·맞추기: docs/HANDOFF.md '자료실 옷' 1~2단계(mpfb·assets.json → cloth/<번호>/ → cloth_lib/mh2outfit.py … midori_targets.json chars/midori/midori_game.json <cloth> <fit> 3006 2800 95 1988)
#  2) python3 tools/midori_kbx.py <fit 폴더>  → chars/midori/outfits/kbx.json + chars/kay/outfits/kbx_{bra,glove,shin}.jpg·kbx_shorts.png
#  3) python3 tools/midori_fit/cover_hide.py chars/midori/midori_game.json chars/midori/outfits/kbx.json
#  주의: hide는 [시작,개수] 짝 목록 — 정렬·중복 제거하면 얼굴이 숨겨짐. 반바지는 그림 자리가 잘게 쪼개지고 앞뒤가 같은 자리를 씀 →
#        앞면(면 방향 z>-0.1)만 정면 투영 UV(가운데 칸)로 바꿔 글자를 넣음. 글자는 180도 돌려 그려야 바로 보임
import json,sys,numpy as np
from PIL import Image,ImageDraw,ImageFont
F_=sys.argv[1];OUT='chars/kay/outfits/'
Image.new('RGB',(64,64),(238,238,236)).save(OUT+'kbx_bra.jpg',quality=92)
g=np.asarray(Image.open(F_+'/mh95.jpg').convert('RGB')).astype(float);blue=g[...,2]>g[...,0]+40;L=g.mean(2)
o=np.stack([L*.25,L*.25,L*.27],-1);o[blue]=[196,18,40];Image.fromarray(o.clip(0,255).astype('uint8')).save(OUT+'kbx_glove.jpg',quality=92)
n=np.random.RandomState(1).normal(0,5,(256,256));Image.fromarray(np.stack([190+n,18+n*.3,38+n*.3],-1).clip(0,255).astype('uint8')).save(OUT+'kbx_shin.jpg',quality=92)
M=json.load(open(F_+'/2800.json'));m=M['meshes'][0]
P=np.array(m['pos']);U=np.array(m['uv'],float);I=np.array(m['idx']).reshape(-1,3);nv=len(P)
SI=np.array(m['skinIndex']).reshape(nv,-1);SW=np.array(m['skinWeight']).reshape(nv,-1)
C=P[I].mean(1);N=np.cross(P[I[:,1]]-P[I[:,0]],P[I[:,2]]-P[I[:,0]]);N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9;N[((C-P.mean(0))*N).sum(1)<0]*=-1
tile=np.where(N[:,2]>-0.1,2,0);mp={};src=[];tl=[]
for f in range(len(I)):
  for k in range(3):
    key=(I[f,k],tile[f])
    if key not in mp:mp[key]=len(src);src.append(I[f,k]);tl.append(tile[f])
    I[f,k]=mp[key]
src=np.array(src);tl=np.array(tl);P2=P[src];U2=U[src].copy();U2[tl==0,0]/=3
x0,x1=P[:,0].min(),P[:,0].max();y0,y1=P[:,1].min(),P[:,1].max();f=tl==2
U2[f,0]=(1+(x1-P2[f,0])/(x1-x0))/3;U2[f,1]=(P2[f,1]-y0)/(y1-y0)
m.update(pos=np.round(P2,5).tolist(),uv=np.round(U2,5).tolist(),idx=I.flatten().tolist(),skinIndex=SI[src].flatten().tolist(),skinWeight=SW[src].flatten().tolist())
s0=np.asarray(Image.open(F_+'/mh2800.png').convert('RGBA')).astype(float);L=s0[...,:3].mean(2);d=np.clip(16+(L-40)*.45,8,60);H,W=L.shape
o=np.zeros_like(s0);o[...,0]=d;o[...,1]=d*.95;o[...,2]=d*1.03;o[...,3]=np.where(s0[...,3]>20,255,0);o[int(H*.235):int(H*.32),:,:3]=[196,18,40]
big=Image.new('RGBA',(W*3,H),(0,0,0,0));big.paste(Image.fromarray(o.astype('uint8')),(0,0))
fr=Image.new('RGBA',(W,H),(20,19,21,255));dr=ImageDraw.Draw(fr);dr.rectangle((0,0,W,int(H*.12)),fill=(196,18,40,255))
FT=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',110)
t=Image.new('RGBA',(W,140),(0,0,0,0));d2=ImageDraw.Draw(t);tw=d2.textlength('MIDORI',font=FT);d2.text(((W-tw)/2,8),'MIDORI',font=FT,fill=(225,28,58,255))
fr.alpha_composite(t.rotate(180),(0,int(H*.20)));big.paste(fr,(W,0));big.save(OUT+'kbx_shorts.png')
out={'shape':'kbx','meshes':[],'hide':[]}
for ff,tx,MM in [('3006','kbx_bra.jpg',None),('2800','kbx_shorts.png',M),('95','kbx_glove.jpg',None),('1988','kbx_shin.jpg',None)]:
  MM=MM or json.load(open(F_+'/'+ff+'.json'))
  for mm in MM['meshes']:mm['tex']=tx;out['meshes'].append(mm)
  out['hide']+=MM.get('hide',[])
json.dump(out,open('chars/midori/outfits/kbx.json','w'),separators=(',',':'));print('kbx.json',len(out['meshes']),'meshes')
