# Talk with Princess 얼굴 피부 그림(2026-12-30 사용자 "그림 속 얼굴을 크게 수정"): chars/bess/body.jpg에서 얼굴은 세로 약 200픽셀뿐이라 가까이 비추면 얼룩져 보인다.
# 얼굴 칸(RECT)만 4배로 키우고 입·턱 둘레 얼룩을 고르고 좌우 밝기를 맞춰 princess/face_skin.jpg로 낸다. 화면은 princess/face.js가 얼굴 면에만 이 그림을 입힌다(게임 그림은 그대로).
# python3 tools/princess_face.py   (RECT를 바꾸면 face.js의 FACE도 같이)
import os,numpy as np
from PIL import Image,ImageFilter
R=os.path.dirname(os.path.abspath(__file__))+'/../';X0,Y0,X1,Y1=800,369,1024,689;K=4;CY=(529.4-Y0)*K   # CY: 얼굴 가운데 줄(uv v=0.483)
im=Image.open(R+'chars/bess/body.jpg').convert('RGB').crop((X0,Y0,X1,Y1)).resize(((X1-X0)*K,(Y1-Y0)*K),Image.LANCZOS)
a=np.asarray(im).astype('f4');H,W=a.shape[:2]
blur=lambda r:np.asarray(im.filter(ImageFilter.GaussianBlur(r))).astype('f4')
sm=lambda t:np.clip(t,0,1)**2*(3-2*np.clip(t,0,1))
yy,xx=np.mgrid[0:H,0:W].astype('f4')
lipness=sm((blur(3)[...,0]-blur(3)[...,1]-68)/14);dark=sm((150-blur(2)[...,0])/30);keep=np.maximum(lipness,dark)
# 1) 얼굴 피부 전체: 작은 얼룩만 살짝 고름  2) 입·턱 둘레(가운데 x 962, 반지름 72×105, 원래 그림 기준): 세게 고르고 좌우 평균
soft=blur(5);strong=blur(16);m=np.round(2*CY-yy).astype(int);ok=(m>=0)&(m<H);sym=strong.copy();sym[ok]=(strong[ok]+strong[m[ok],xx[ok].astype(int)])/2
e=np.hypot((xx-(962-X0)*K)/(72*K),(yy-CY)/(105*K));w2=(.9*sm((1-e)/.35)*(1-keep))[...,None];w1=(.6*(1-keep))[...,None]
o=a+(soft-a)*w1;o=o+(sym-o)*w2
# 입술 테두리는 조금 또렷하게
sh=np.asarray(Image.fromarray(o.clip(0,255).astype('u1')).filter(ImageFilter.UnsharpMask(4,35,2))).astype('f4');o=o+(sh-o)*lipness[...,None]
Image.fromarray(o.clip(0,255).astype('u1')).save(R+'princess/face_skin.jpg',quality=90);print(W,H,os.path.getsize(R+'princess/face_skin.jpg'))
