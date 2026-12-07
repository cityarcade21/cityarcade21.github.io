# 카지노 인물 한 명씩 다듬기(2026-12-07 사용자 선택 6 "전부", 진단표 docs/mockups/casino_people_diag_*.png)
# 실행(저장소 맨 위): python3 tools/casino/people_fix.py — 항상 BASE 커밋의 GLB 머리 그림에서 다시 만들므로 여러 번 돌려도 같다
import io,os,sys,subprocess,numpy as np
from PIL import Image,ImageOps
sys.path.insert(0,os.path.dirname(__file__));import glbimg
BASE='6351bbf';M='casino/models/'
def ell(cx,cy,rx,ry,soft=.5):
  y,x=np.mgrid[0:512,0:512];d=np.sqrt(((x-cx)/rx)**2+((y-cy)/ry)**2);return np.clip((1-d)/soft,0,1)[...,None]
FACE=(256,175,88,98);LIPS=(256,207,30,13);EYES=[(220,141),(292,141)];CHEEK=[(205,188),(307,188)]
def sat(a,m,k):g=a.mean(2,keepdims=True);return a+((g+(a-g)*k)-a)*m
def gain(a,m,k):return a+(a*k-a)*m
def lips(a,k):  # pull lip colour toward the skin around it
  skin=a[215:225,236:276].reshape(-1,3).mean(0);m=ell(*LIPS);return a+((a*.55+skin*.45)-a)*m*k
FIX={
 'vip_roux':lambda a:gain(lips(sat(a,ell(*LIPS),.7),.8),ell(*FACE),1.07),
 'vip_pemberton':lambda a:gain(gain(gain(a,ell(220,146,26,12),1.12),ell(292,146,26,12),1.12),ell(*FACE),1.06),
 'Female_Adult_07_dealer':lambda a:gain(gain(gain(a,ell(220,146,26,12),1.12),ell(292,146,26,12),1.12),ell(*FACE),1.06),
 'Female_Adult_13_dealer2':lambda a:sat(sat(a,ell(205,188,30,22,1),.55),ell(307,188,30,22,1),.55),
 'vip_brandt':lambda a:gain(gain(sat(a,ell(*FACE),.8),ell(220,141,28,14),1.15),ell(292,141,28,14),1.15),
 'vip_hale':lambda a:lips(a,.5),
}
for f,fn in FIX.items():
  src='/tmp/_pf_'+f+'.glb';open(src,'wb').write(subprocess.check_output(['git','show',BASE+':'+M+f+'.glb']))
  d,_=glbimg.get(src);a=np.asarray(ImageOps.flip(Image.open(io.BytesIO(d)).convert('RGB'))).astype(float)
  c=Image.fromarray(np.clip(fn(a),0,255).astype('uint8'))
  for q in range(90,40,-3):
    bb=io.BytesIO();ImageOps.flip(c).save(bb,'JPEG',quality=q)
    if bb.tell()<=len(d):break
  glbimg.put(src,bb.getvalue(),M+f+'.glb');os.remove(src);print(f,q,len(d),bb.tell())

# --- 취향 항목(2026-12-07 사용자 선택, 시안 docs/mockups/casino_people_taste_*.png): Dr. Hale 화장 3번(밝게+분홍 볼·입술), 16번 손님(Female_Adult_01) 머리 갈색 2번. Vivian 옷깃은 1번 그대로
import people_var as V
def jpg(im,limit):
  for q in range(90,40,-3):
    bb=io.BytesIO();im.save(bb,'JPEG',quality=q)
    if bb.tell()<=limit:return bb.getvalue()
def png(im,limit):
  bb=io.BytesIO();im.save(bb,'PNG',optimize=True)
  if bb.tell()>limit:
    bb=io.BytesIO();im.quantize(255,method=Image.FASTOCTREE).save(bb,'PNG',optimize=True)
  return bb.getvalue()
f='vip_hale';d=glbimg.get_i(M+f+'.glb',1);glbimg.put_i(M+f+'.glb',1,jpg(V.hale(Image.open(io.BytesIO(d)),2),40357),M+f+'.glb')  # 40357 = slot size at BASE
f='Female_Adult_01';src='/tmp/_pf_'+f+'.glb';open(src,'wb').write(subprocess.check_output(['git','show',BASE+':'+M+f+'.glb']))
h=glbimg.get_i(src,1);o=glbimg.get_i(src,2);c=V.HAIR['brown']
glbimg.put_i(src,1,jpg(V.hair_head(Image.open(io.BytesIO(h)),c),len(h)),src);glbimg.put_i(src,2,png(V.hair_op(Image.open(io.BytesIO(o)),c),len(o)),M+f+'.glb');os.remove(src);print('taste ok')
