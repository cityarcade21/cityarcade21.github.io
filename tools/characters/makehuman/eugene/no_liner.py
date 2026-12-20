# 아이라인 지우기(2026-12-18 유진3, 사용자 "유진 아이라인 제거해서 얼굴 클로즈업")
# python3 -I no_liner.py <출력 폴더> <눈가 세기 0~1> <속눈썹 진하기 배율> [속눈썹 색 r,g,b]
#   ① skin.jpg: 눈 구멍 둘레(눈꺼풀 가장자리)의 짙은 갈색 테를 둘레 피부색으로 밝힘. 1024 그림에서 눈 자리 = (858,487)·(858,572) 근처
#   ② lashes_nfA.png: 알파에 배율을 곱하고(가늘어 보이게 문턱도 올림) 색을 바꿈
import sys,numpy as np
from PIL import Image,ImageFilter
O,K,LA=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]);LC=[int(x) for x in sys.argv[4].split(',')] if len(sys.argv)>4 else None
im=np.asarray(Image.open(O+'/skin.jpg').convert('RGB')).astype(float);H,W=im.shape[:2];s=W/1024
yy,xx=np.mgrid[0:H,0:W]
blur=np.asarray(Image.fromarray(im.astype(np.uint8)).filter(ImageFilter.GaussianBlur(14*s))).astype(float)
for cy in(487,572):
    # 눈 둘레 타원(눈 안쪽 흰자 자리는 눈알이 덮으므로 함께 칠해도 보이지 않음)
    m=np.exp(-(((xx-858*s)/(22*s))**2+((yy-cy*s)/(34*s))**2)*2.2)
    ring=(np.abs(xx-858*s)<40*s)&(np.abs(yy-cy*s)<55*s)&(m<.15)
    ref=np.median(im[ring],0)
    lum=im.mean(2);dark=np.clip((ref.mean()-lum)/50,0,1)   # 둘레보다 어두운 만큼
    w=(m*dark*K)[...,None]
    im=im*(1-w)+ref*w
Image.fromarray(np.clip(im,0,255).astype(np.uint8)).save(O+'/skin.jpg',quality=93)
L=np.asarray(Image.open(O+'/lashes_nfA.png').convert('RGBA')).astype(float)
a=L[...,3]/255;a=np.clip((a-.2)/.8,0,1)*LA if LA<1 else a;L[...,3]=np.clip(a,0,1)*255
if LC:L[...,:3]=LC
Image.fromarray(L.astype(np.uint8),'RGBA').save(O+'/lashes_nfA.png')
print('아이라인 지움',K,LA,LC)
