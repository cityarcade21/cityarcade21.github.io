# 메이 올림머리 바탕 모델(2026-12-18 메이8): 맨몸 모델 maybare_game.json의 긴 머리를 자료실 올림머리로 바꿈
# python3 tools/may_updo.py <MakeHuman 출력 폴더(o<번호>/game/hero_game.json·hair.png 있는 곳)> <번호> <up이름>
#  ① 메이 확정 모습(looks MAY)에 hair만 h<번호>로 바꿔 make_may.sh → decimate(COVERS=none, hair 4000) → textures_game 한 결과를 씀
#  ② 맨몸 모델은 긴 머리 밑 머리통 면을 지워 두었으므로, 새 모델에서 맨몸 모델에 없는 머리 면만 head2 조각으로 붙임
#  ③ 긴 머리용 두피 칠(머리색)이 드러나는 귀 옆·뒷목은 살색으로 지움(얼굴 앞은 건드리지 않음)
import json,sys,shutil,numpy as np
from PIL import Image,ImageDraw,ImageFilter
from scipy.spatial import cKDTree
src,n,up=sys.argv[1:4];D='chars/mayparker/'
B=json.load(open(D+'maybare_game.json'));G=json.load(open(f'{src}/o{n}/game/hero_game.json'))
assert [b['name'] for b in G['bones']]==[b['name'] for b in B['bones']]
bb=next(m for m in B['meshes'] if m['name']=='body');g=next(m for m in G['meshes'] if m['name']=='body')
BP=np.array(bb['pos']);BF=np.array(bb['idx']).reshape(-1,3);GP=np.array(g['pos']);GF=np.array(g['idx']).reshape(-1,3)
d,_=cKDTree(BP[BF].mean(1)).query(GP[GF].mean(1));miss=(d>.02)&(GP[GF].mean(1)[:,1]>6.3)
F2=GF[miss];u=np.unique(F2);mp=-np.ones(len(GP),int);mp[u]=np.arange(len(u))
hd={'name':'head2','tex':f'uni/bodybare_{up}.jpg','pos':[g['pos'][i] for i in u],'uv':[g['uv'][i] for i in u],'idx':mp[F2].ravel().tolist(),
    'skinIndex':sum((g['skinIndex'][4*i:4*i+4] for i in u),[]),'skinWeight':sum((g['skinWeight'][4*i:4*i+4] for i in u),[])}
h=next(m for m in G['meshes'] if m['name']=='hair');h=dict(h,tex=f'uni/hair_{up}.png');shutil.copy(f'{src}/o{n}/game/hair.png',D+f'uni/hair_{up}.png')
ht=cKDTree(np.array(h['pos']))
im=Image.open(D+'bodybare.jpg').convert('RGB');S=im.size[0];A=np.array(im).astype(float);mask=Image.new('L',im.size,0);Dr=ImageDraw.Draw(mask)
for P,F,U in((BP,BF,np.array(bb['uv'])),(GP,F2,np.array(g['uv']))):
  dd,_=ht.query(P);C=P[F].mean(1);unc=(C[:,1]>6.9)&(dd[F].mean(1)>.02)&((C[:,2]<.75)|(np.abs(C[:,0])>.6))&(C[:,1]<8.3)
  for f in F[unc]:Dr.polygon([(U[i][0]*S,(1-U[i][1])*S) for i in f],fill=255)
m=np.array(mask.filter(ImageFilter.MaxFilter(5)))>0;dist=np.linalg.norm(A-np.array([100,66,44.]),axis=2)
w=np.clip((140-dist)/50,0,1)*m;A=A*(1-w[...,None])+np.array([212,163,128.])*w[...,None]
Image.fromarray(A.clip(0,255).astype(np.uint8)).save(D+f'uni/bodybare_{up}.jpg',quality=90)
bb['tex']=f'uni/bodybare_{up}.jpg'
B['meshes']=[hd if False else m for m in B['meshes']];i=[m['name'] for m in B['meshes']].index('hair');B['meshes'][i]=h;B['meshes'].insert(1,hd)
json.dump(B,open(D+f'maybare_{up}_game.json','w'),separators=(',',':'));print(up,'head2',len(u),'tris',int(miss.sum()))
