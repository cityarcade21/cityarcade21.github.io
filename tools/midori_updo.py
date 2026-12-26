# 메이 올림머리 2가지(메이8: up1 자료실 2477 쪽머리, up2 3542 헝클)를 미도리에게 옮긴 모델을 만든다(2026-12-18 미도리14, 사용자 "메이 올림머리 2종 적용해서 보여줘").
# python3 tools/midori_updo.py   → chars/midori/midori_up1_game.json·midori_up2_game.json + chars/midori/hair_up1.png·hair_up2.png
#  방법은 tools/midori_may_hair.py와 같음: 메이 hair 메시를 두 눈 사이 거리 비로 키워 미도리 두 눈 가운데에 놓고, 뼈 무게는 뼈 이름으로,
#  그림은 메이 그림의 밝기·투명값만 쓰고 미도리 검정 머리 평균색으로 칠함. 원래 midori_game.json은 건드리지 않음
import json,numpy as np
from PIL import Image
def head(M):
  E=np.array(next(m for m in M['meshes'] if m['name']=='eyes')['pos'],float).reshape(-1,3)
  return E.mean(0),np.linalg.norm(E[E[:,0]>0].mean(0)-E[E[:,0]<0].mean(0))
# 몸 그림 이음매 메우기: 긴 머리에 가려졌던 목 뒤 가운데 이음매에 그림 바깥 검정이 번져 세로 줄로 보였음 → 몸 uv 섬 밖을 가장 가까운 섬 안 색으로 채운 body_up.jpg(올림머리 모델만)
from PIL import ImageDraw
from scipy.ndimage import distance_transform_edt
_M=json.load(open('chars/midori/midori_game.json'));_b=next(m for m in _M['meshes'] if m['name']=='body');_im=Image.open('chars/midori/'+_b['tex']).convert('RGB');_S=_im.size[0]
_U=np.array(_b['uv']).reshape(-1,2);_F=np.array(_b['idx']).reshape(-1,3);_mk=Image.new('L',_im.size,0);_d=ImageDraw.Draw(_mk)
for f in _F:_d.polygon([(_U[i,0]*_S,(1-_U[i,1])*_S) for i in f],fill=255)
_in=np.array(_mk)>0
for _ in range(2):_in&=np.roll(_in,1,0)&np.roll(_in,-1,0)&np.roll(_in,1,1)&np.roll(_in,-1,1)   # 섬 가장자리 2화소도 번진 색이라 안쪽 색으로
_,(iy,ix)=distance_transform_edt(~_in,return_indices=True);_A=np.array(_im)[iy,ix];_P=np.array(_b['pos']).reshape(-1,3);_C=_P[_F].mean(1);_L=_A.mean(2);_sc=Image.new('L',_im.size,0);_d2=ImageDraw.Draw(_sc)   # 두피 칠(어두운 면, 머리 높이)을 고른 머리색으로 — 뒤통수 가운데 이음매 밝은 줄 없앰
for f,c in zip(_F,_C):
  q=[(_U[i,0]*_S,(1-_U[i,1])*_S) for i in f];xs=np.clip([int(x) for x,_ in q],0,_S-1);ys=np.clip([int(y) for _,y in q],0,_S-1)
  if c[1]>6.3 and _L[ys,xs].mean()<80:_d2.polygon(q,fill=255)
from PIL import ImageFilter
_m=np.array(_sc.filter(ImageFilter.MaxFilter(7)))>0;_dk=_m&(_L<120);_hc=np.median(_A[_m&(_L<60)],0);_A[_dk]=_hc+np.random.RandomState(3).normal(0,2,(_dk.sum(),1))
Image.fromarray(np.clip(_A,0,255).astype('uint8')).save('chars/midori/body_up.jpg',quality=90)
old=np.asarray(Image.open('chars/midori/hair.png').convert('RGBA')).astype(float);oc=old[old[...,3]>128][:,:3].mean(0)
for up in ('up1','up2'):
  MAY=json.load(open(f'chars/mayparker/maybare_{up}_game.json'));mh=next(m for m in MAY['meshes'] if m['name']=='hair');me,ms=head(MAY);MBN=[b['name'] for b in MAY['bones']]
  a=np.asarray(Image.open(f'chars/mayparker/uni/hair_{up}.png').convert('RGBA')).astype(float);L=a[...,:3].mean(2,keepdims=True);Lm=L[a[...,3]>128].mean()
  a[...,:3]=np.clip(L/Lm*oc,0,255);Image.fromarray(a.astype('uint8')).save(f'chars/midori/hair_{up}.png')
  M=json.load(open('chars/midori/midori_game.json'));e,s=head(M);k=s/ms;BN=[b['name'] for b in M['bones']]
  P=(np.array(mh['pos'],float).reshape(-1,3)-me)*k+e
  i=next(j for j,m in enumerate(M['meshes']) if m['name']=='hair');o=M['meshes'][i]
  nm=dict(mh);nm.update(pos=np.round(P,4).tolist(),skinIndex=[BN.index(MBN[x]) for x in mh['skinIndex']],tex=f'hair_{up}.png');nm.pop('n',None)
  for key in ('alpha','order','double'):
    if key in o:nm[key]=o[key]
  M['meshes'][i]=nm;M.pop('hairLen',None);next(m for m in M['meshes'] if m['name']=='body')['tex']='body_up.jpg'
  json.dump(M,open(f'chars/midori/midori_{up}_game.json','w'),separators=(',',':'));print(up,'배율',round(k,3),len(P),'점')
