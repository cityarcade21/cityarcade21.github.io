# 메이(mayparker) 머리 모양을 미도리에게 옮긴다(2026-12-17 미도리10, 사용자 "메이 헤어스타일을 미도리에게 복제").
# python3 tools/midori_may_hair.py chars/midori/*_game.json
#  메이 may_game.json의 hair 메시를 미도리 머리 크기·자리에 맞춰(두 눈 사이 거리 비로 고르게, 두 눈 가운데 기준) 바꿔 넣음.
#  뼈 무게는 뼈 이름으로 옮김. 색은 미도리 검정 머리 그대로(메이 그림의 밝기·투명값만 쓰고 미도리 원래 평균색으로 칠함) → chars/midori/hair.png
#  되돌리기: git에서 chars/midori/hair.png·*_game.json을 이 커밋 앞 것으로
import json,sys,numpy as np
from PIL import Image
MAY=json.load(open('chars/mayparker/may_game.json'))
def head(M):
  b=next(m for m in M['meshes'] if m['name']=='body');P=np.array(b['pos'],float).reshape(-1,3);n=len(b['skinIndex'])//len(P)
  SI=np.array(b['skinIndex']).reshape(-1,n);SW=np.array(b['skinWeight']).reshape(-1,n);hb=[b_['name'] for b_ in M['bones']].index('head')
  w=(SW*(SI==hb)).sum(1);H=P[w>.5];e=np.array(next(m for m in M['meshes'] if m['name']=='eyes')['pos'],float).reshape(-1,3).mean(0)
  E=np.array(next(m for m in M['meshes'] if m['name']=='eyes')['pos'],float).reshape(-1,3);d=E[E[:,0]>0].mean(0)-E[E[:,0]<0].mean(0)
  return e,np.linalg.norm(d)   # 크기 = 두 눈 사이 거리(같은 배율로 키움)
mh=next(m for m in MAY['meshes'] if m['name']=='hair');me,ms=head(MAY);MBN=[b['name'] for b in MAY['bones']]
# 그림: 메이 머리 그림의 밝기를 미도리 검정 머리 평균색으로
old=np.asarray(Image.open('chars/midori/hair.png').convert('RGBA')).astype(float);oc=old[old[...,3]>128][:,:3].mean(0)
a=np.asarray(Image.open('chars/mayparker/hair.png').convert('RGBA')).astype(float);L=a[...,:3].mean(2,keepdims=True);Lm=L[a[...,3]>128].mean()
a[...,:3]=np.clip(L/Lm*oc,0,255);Image.fromarray(a.astype('uint8')).save('chars/midori/hair.png')
for f in sys.argv[1:]:
  M=json.load(open(f));e,s=head(M);k=s/ms;BN=[b['name'] for b in M['bones']]
  P=(np.array(mh['pos'],float).reshape(-1,3)-me)*k+e
  SI=[BN.index(MBN[i]) for i in mh['skinIndex']]
  i=next(j for j,m in enumerate(M['meshes']) if m['name']=='hair');o=M['meshes'][i]
  nm=dict(mh);nm.update(pos=np.round(P,4).tolist(),skinIndex=SI,tex=o.get('tex','hair.png'));nm.pop('n',None)
  for key in ('alpha','order','double'):
    if key in o:nm[key]=o[key]
  M['meshes'][i]=nm;json.dump(M,open(f,'w'),separators=(',',':'));print(f,'머리 배율',np.round(k,3))
