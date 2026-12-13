# 자막 자리 고르기(2026-12-13 감독14, 사용자 규칙 "자막은 얼굴이나 가슴을 가리지 않는다")
# 그림에서 살색(얼굴·가슴·몸, 금발·금 장식도 함께 잡힘 = 넉넉하게 피함)을 찾고, 자막 상자가 그 위에 얹히지 않는 자리를 고른다.
# 순서: 쇼츠 안전 영역(y 1440~1530) 안에서 살색이 거의 없는 자리 → 없으면 그림 아래 검은 칸(PH~1920 가운데).
# 한 자막 조각은 처음 프레임에서 정한 자리를 끝까지 쓴다(글자가 뛰지 않게). 쓰는 법: y=pick(그림 PIL, 글자 폭, PH, 조각 키)
import numpy as np
_C={}
def skin(a):
  a=a.astype(int); r,g,b=a[...,0],a[...,1],a[...,2]
  return (r>95)&(g>40)&(b>20)&(r>g)&(g>=b)&(r-b>30)
def pick(pic,tw,PH,key=None,x0=475,H=1920,bh=90,lim=0.02):
  if key is not None and key in _C: return _C[key]
  a=np.asarray(pic.convert('RGB')); m=skin(a); x1,x2=max(0,int(x0-tw/2-20)),min(a.shape[1],int(x0+tw/2+20)); y=None
  for yc in (1485,1440,1530):
    y1,y2=int(yc-bh/2),int(yc+bh/2)
    if y2<=PH and m[y1:y2,x1:x2].mean()<lim: y=yc; break
  if y is None: y=(PH+H)//2 if H-PH>=bh else 1485
  if key is not None: _C[key]=y
  return y
