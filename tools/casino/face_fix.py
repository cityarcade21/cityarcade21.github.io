# 카지노 인물 얼굴 그림 다듬기(2026-12-07 사용자 선택 3: 피부 매끈+화장, 남자는 매끈만, 시안 docs/mockups/casino_vip_face.png)
# 실행(저장소 맨 위): python3 tools/casino/face_fix.py  — Rocketbox 원본은 /home/user/microsoft/microsoft-rocketbox(희소 체크아웃, 각 Textures 폴더)
# GLB 안 머리 그림(위아래 뒤집힘)을 꺼내 고치고 같은 자리에 다시 넣음(glbimg.py). 얼굴 굴곡 그림 models/nm/<이름>_head_n.jpg도 얼굴만 부드럽게 다시 만듦
# 두 번 돌리면 두 번 보정되므로, 다시 할 때는 git에서 GLB를 되돌린 뒤 돌릴 것
import sys,glob,numpy as np
from PIL import Image,ImageFilter,ImageOps
def ell(cx,cy,rx,ry,soft=.25):
  y,x=np.mgrid[0:512,0:512];d=np.sqrt(((x-cx)/rx)**2+((y-cy)/ry)**2);return np.clip((1-d)/soft,0,1)
def edit(col,nrm,lv,L=None):
  L=L or dict(face=(256,175,88,98),lips=(256,207,30,13),eyes=[(220,141),(292,141)],cheek=[(205,188),(307,188)])
  a=np.asarray(col).astype(float);n=np.asarray(nrm).astype(float)
  fm=np.maximum(ell(*L['face']),0)
  # skin smoothing (edge-preserving): blend toward blur where change is small
  if lv>=2:
    b=np.asarray(col.filter(ImageFilter.GaussianBlur(3))).astype(float)
    diff=np.abs(b-a).mean(2);w=(fm*np.clip(1-(diff-6)/14,0,1)*.75)[...,None]
    a=a+(b-a)*w
    bn=np.asarray(nrm.filter(ImageFilter.GaussianBlur(4))).astype(float);n=n+(bn-n)*(fm*.65)[...,None]
  if lv>=3:
    lm=ell(*L['lips'],soft=.5)[...,None];lip=a*np.array([1.08,.86,.9]);a=a+(lip-a)*lm*.8
    for (x,y) in L['eyes']:
      em=ell(x,y-3,24,9,soft=.6)[...,None];a=a*(1-em*.13)
    for (x,y) in L['cheek']:
      cm=ell(x,y,24,18,soft=1)[...,None];a=a+(a*np.array([1.06,.95,.95])-a)*cm*.7
  if lv>=4:
    cx,cy,rx,ry=L['face'];hm=1-np.clip(ell(cx,cy,rx*1.35,ry*1.3,soft=.15)*4,0,1);hm[255:350]=0
    g=np.asarray(col.convert('L')).astype(float);bl=np.asarray(col.convert('L').filter(ImageFilter.GaussianBlur(3))).astype(float)
    tex=np.asarray(Image.fromarray(np.abs(g-bl).astype('uint8')).filter(ImageFilter.GaussianBlur(4))).astype(float);hm=hm*np.clip((tex-2)/4,0,1)
    m=a.mean(2,keepdims=True);h=(a-m)*1.18+m;h=(h-128)*1.12+128
    a=a+(h-a)*hm[...,None]*.9
  return Image.fromarray(np.clip(a,0,255).astype('uint8')),Image.fromarray(np.clip(n,0,255).astype('uint8'))

import io,os,sys,glob
sys.path.insert(0,os.path.dirname(__file__));import glbimg
RB='/home/user/microsoft/microsoft-rocketbox/Assets/Avatars/'
SRC={'Business_Male_01_vip':'Professions/Business_Male_01','Female_Adult_01':'Adults/Female_Adult_01','Female_Adult_01_bartender':'Adults/Female_Adult_01','Female_Adult_03':'Adults/Female_Adult_03','Female_Adult_07_dealer':'Adults/Female_Adult_07','Female_Adult_08':'Adults/Female_Adult_08','Female_Adult_13_dealer2':'Adults/Female_Adult_13','Female_Party_01':'Adults/Female_Party_01','Female_Party_02':'Adults/Female_Party_02','Male_Adult_06':'Adults/Male_Adult_06','Male_Adult_09':'Adults/Male_Adult_09','Male_Adult_12':'Adults/Male_Adult_12','Male_Adult_13':'Adults/Male_Adult_13','Police_Male_06':'Professions/Police_Male_06',
 'vip_roux':'Professions/Business_Female_02','vip_lou':'Adults/Male_Adult_17','vip_aldridge':'Professions/Business_Male_04','vip_vivian':'Professions/Business_Female_04','vip_count':'Professions/Business_Male_05','vip_hale':'Professions/Business_Female_03','vip_lin':'Professions/Business_Female_01','vip_brandt':'Professions/Pilot_Male_03','vip_rosa':'Adults/Female_Adult_11','vip_tex':'Professions/Business_Male_07','vip_pemberton':'Adults/Female_Adult_09'}
MALE={'Business_Male_01_vip','Male_Adult_06','Male_Adult_09','Male_Adult_12','Male_Adult_13','Police_Male_06','vip_lou','vip_aldridge','vip_count','vip_brandt','vip_tex'}
M='casino/models/'
for f,p in SRC.items():
  d,_=glbimg.get(M+f+'.glb');col=ImageOps.flip(Image.open(io.BytesIO(d)).convert('RGB'))
  nrm=Image.open(glob.glob(RB+p+'/Textures/*_head_normal.tga')[0]).convert('RGB').resize((512,512),Image.LANCZOS)
  c,n=edit(col,nrm,2 if f in MALE else 3)
  for q in range(90,40,-4):
    bb=io.BytesIO();ImageOps.flip(c).save(bb,'JPEG',quality=q)
    if bb.tell()<=len(d):break
  glbimg.put(M+f+'.glb',bb.getvalue(),M+f+'.glb')
  ImageOps.flip(n).save(M+'nm/'+p.split('/')[1]+'_head_n.jpg',quality=82)
  print(f,q,len(d),bb.tell())
