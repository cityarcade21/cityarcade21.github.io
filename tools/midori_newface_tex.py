# 미도리 새 얼굴 그림(2026-12-18 미도리15, 사용자 "완전히 다른 얼굴로 아이라인 시커멓게 칠한거만 가져오지말고")
# python3 -I tools/midori_newface_tex.py <후보 A|B|C|D> <저장 꼬리표, 예: _nfA (시안) 또는 '' (진짜 파일 덮어쓰기)> [바탕 body.jpg 이름, 기본 body.jpg] [only]
# 2026-12-18 사용자 D 확정 → 적용함: D '' body.jpg 한 번 + D '' body_up.jpg only 한 번. 다시 돌리지 말 것(화장이 또 덮이고 속눈썹이 더 옅어짐)
# ① 얼굴 피부: 지금 그림은 눈가 검은 아이라인·짙은 눈화장·빨간 입술·진한 볼터치 → 케이 맨얼굴 피부(같은 MakeHuman uv)를 미도리 피부색에 맞춰 얼굴 자리에 덮음
# ② 후보마다 입술색·볼터치 ③ 속눈썹(옅고 가늘게·갈색) ④ 눈썹 색 ⑤ 눈동자 색
import sys,os,colorsys,numpy as np
from PIL import Image,ImageFilter
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..');M=R+'/chars/midori/'
CAND,TAG=sys.argv[1],sys.argv[2];BASE=sys.argv[3] if len(sys.argv)>3 else 'body.jpg'
def sm(t):t=np.clip(t,0,1);return t*t*(3-2*t)
P={ # 입술 RGB, 입술 세기, 볼 RGB, 볼 세기, 속눈썹 진하기(알파 배율), 속눈썹 색, 눈썹 색, 눈동자 색(RGB)
 'A':dict(lip=(214,128,128),la=.85,blush=(236,160,160),ba=.18,lash=.55,lc=(70,48,38),brow=(88,64,50),iris=(92,58,36)),
 'B':dict(lip=(240,120,105),la=.85,blush=(248,165,140),ba=.25,lash=.7,lc=(60,40,32),brow=(110,78,55),iris=(150,105,50)),
 'E':dict(lip=(200,95,95),la=.9,blush=(225,150,140),ba=.15,lash=.8,lc=(40,28,22),brow=(70,50,38),iris=(70,110,140)),
 'F':dict(lip=(245,140,140),la=.8,blush=(250,170,170),ba=.3,lash=.6,lc=(60,40,32),brow=(105,75,55),iris=(110,72,40)),
 'G':dict(lip=(175,90,95),la=.9,blush=(215,145,135),ba=.12,lash=.75,lc=(35,25,20),brow=(50,36,28),iris=(55,38,26)),
 'H':dict(lip=(225,115,120),la=.9,blush=(240,155,150),ba=.25,lash=.6,lc=(65,44,34),brow=(95,68,50),iris=(120,80,45)),
 'I':dict(lip=(205,105,115),la=.85,blush=(230,150,150),ba=.15,lash=.8,lc=(35,25,20),brow=(60,42,32),iris=(75,50,32)),
 'J':dict(lip=(215,135,130),la=.7,blush=(235,165,160),ba=.15,lash=.45,lc=(40,30,25),brow=(45,34,28),iris=(50,34,24)),
 'K':dict(lip=(170,100,100),la=.8,blush=(205,140,130),ba=.1,lash=.7,lc=(30,22,18),brow=(55,40,30),iris=(85,95,80)),
 'L':dict(lip=(240,130,130),la=.85,blush=(250,150,150),ba=.35,lash=.6,lc=(60,40,32),brow=(100,72,52),iris=(110,72,40)),
 'M':dict(lip=(190,100,95),la=.85,blush=(215,145,125),ba=.15,lash=.85,lc=(30,22,18),brow=(40,28,22),iris=(80,95,60)),
 'N':dict(lip=(150,85,80),la=.8,blush=(180,110,90),ba=.12,lash=.85,lc=(25,18,15),brow=(30,22,18),iris=(45,30,20)),
 'O':dict(lip=(215,130,130),la=.7,blush=(240,170,165),ba=.25,lash=.5,lc=(120,95,70),brow=(165,135,95),iris=(80,130,175)),
 'P':dict(lip=(235,110,125),la=.9,blush=(245,160,165),ba=.25,lash=.75,lc=(45,30,25),brow=(85,60,45),iris=(100,65,40)),
 'Q':dict(lip=(195,125,120),la=.6,blush=(215,155,145),ba=.08,lash=.45,lc=(50,36,28),brow=(50,36,28),iris=(65,45,30)),
 'R':dict(lip=(200,95,100),la=.95,blush=(225,145,140),ba=.2,lash=.85,lc=(30,22,18),brow=(70,50,38),iris=(95,60,35)),
 'C':dict(lip=(200,110,120),la=.7,blush=(215,150,150),ba=.12,lash=.8,lc=(45,32,28),brow=(60,45,38),iris=(70,120,75)),
 'D':dict(lip=(195,115,100),la=.7,blush=(205,130,100),ba=.2,lash=.8,lc=(50,35,28),brow=(70,50,38),iris=(135,95,45)),
}[CAND]
a=np.asarray(Image.open(M+BASE).convert('RGB')).astype(np.float32);H,W=a.shape[:2];s=W/1024
k=np.asarray(Image.open(R+'/chars/kay/body.jpg').convert('RGB').resize((W,H),Image.LANCZOS)).astype(np.float32)
yy,xx=np.mgrid[0:H,0:W]/s
# 얼굴 자리(uv 그림에서 얼굴은 옆으로 누움: 이마 왼쪽, 턱 오른쪽). 케이 그림의 머리털(어두운 갈색) 자리는 뺌
face=sm(1-np.hypot((xx-905)/120,(yy-530)/215))**.6
kl=k.mean(2);face*=sm((kl-150)/25)
face=np.asarray(Image.fromarray((face*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(6*s))).astype(np.float32)/255
ref=(face>.9)
skinM=np.median(a[int(300*s):int(700*s),int(960*s):int(1000*s)].reshape(-1,3),0)   # 미도리 턱밑 피부(화장 없는 곳)
skinK=np.median(k[int(300*s):int(700*s),int(960*s):int(1000*s)].reshape(-1,3),0)
kk=np.clip(k*(skinM/skinK),0,255)
o=a*(1-face[...,None])+kk*face[...,None]
# 입술: 케이 입술(붉은 기) 자리를 새 색으로
r,g,b=k[...,0],k[...,1],k[...,2];lipm=sm(((r-g)-30)/25)*sm(1-np.hypot((xx-932)/30,(yy-530)/45))
lipm=np.asarray(Image.fromarray((lipm*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.5*s))).astype(np.float32)/255
lum=o.mean(2,keepdims=True)/o[ref].mean()
lc=np.array(P['lip'])*np.clip(lum,.6,1.15);o=o*(1-lipm[...,None]*P['la'])+lc*lipm[...,None]*P['la']
for cy in(455,605):
    bm=np.exp(-(((xx-915)/38)**2+((yy-cy)/32)**2));bm*=face
    o=o*(1-bm[...,None]*P['ba'])+np.array(P['blush'])*bm[...,None]*P['ba']
Image.fromarray(np.clip(o,0,255).astype(np.uint8)).save(M+BASE.replace('.jpg',TAG+'.jpg'),quality=92)
if len(sys.argv)>4:print('몸 그림만',BASE);sys.exit()   # 넷째 값(아무거나): 속눈썹·눈썹·눈동자는 건너뜀(두 번 처리 막기)
# 속눈썹: 색을 갈색으로, 알파를 옅게(가늘어 보이게 알파 문턱도 올림)
L=np.asarray(Image.open(M+'lashes.png').convert('RGBA')).astype(np.float32)
al=L[...,3]/255;al=np.clip((al-.25)/.75,0,1)*P['lash'];L[...,:3]=P['lc'];L[...,3]=al*255
Image.fromarray(L.astype(np.uint8)).save(M+'lashes'+TAG+'.png')
Bw=np.asarray(Image.open(M+'brows.png').convert('RGBA')).astype(np.float32);Bw[...,:3]=P['brow'];Image.fromarray(Bw.astype(np.uint8)).save(M+'brows'+TAG+'.png')
# 눈동자: 채도 있는 어두운 갈색 점(홍채)만 새 색으로(동공 검정·흰자는 그대로)
E=np.asarray(Image.open(M+'eyes.png').convert('RGBA')).astype(np.float32);e=E[...,:3]
mx,mn=e.max(2),e.min(2);sat=(mx-mn)/(mx+1);irs=sm((sat-.15)/.1)*sm((mx-30)/20)
el=e.mean(2,keepdims=True)/90;ic=np.array(P['iris'])*np.clip(el,.4,1.6)
E[...,:3]=e*(1-irs[...,None])+ic*irs[...,None];Image.fromarray(np.clip(E,0,255).astype(np.uint8)).save(M+'eyes'+TAG+'.png')
print('저장',CAND,TAG)
