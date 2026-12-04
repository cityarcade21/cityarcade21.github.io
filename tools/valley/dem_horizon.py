"""모뉴먼트 밸리 바위산 실루엣 만들기 (시안 3번 비교용, 나중에 하늘 그림 skyPaint 지평선 목록으로도 씀)
사용: python3 tools/valley/dem_horizon.py USGS_1_n37w111.tif USGS_1_n38w111.tif 출력폴더
- 자료: USGS 3DEP 1 arc-second(약 30m) 높이 자료. 미국 정부 저작물(퍼블릭 도메인)
  받는 곳: https://prd-tnm.s3.amazonaws.com/StagedProducts/Elevation/1/TIFF/current/n37w111/USGS_1_n37w111.tif (n38w111도)
- 보는 자리(US-163 위)에서 방위각 0.25도마다 지평선 올려본각(도)을 구한다 -> horizon.json
- 같은 자리에서 본 실루엣 그림(390 폭) -> horizon.png, 위에서 본 음영도 -> hillshade.png
필요: pip install tifffile imagecodecs numpy pillow
"""
import sys,json,math,os
import numpy as np,tifffile
from PIL import Image,ImageDraw
OUT=sys.argv[-1];os.makedirs(OUT,exist_ok=True)
tiles=[]
for f in sys.argv[1:-1]:
    t=tifffile.TiffFile(f);a=t.pages[0].asarray().astype(np.float32);tg=t.pages[0].tags
    tp=tg['ModelTiepointTag'].value;sc=tg['ModelPixelScaleTag'].value
    tiles.append((a,tp[3],tp[4],sc[0],sc[1]))
def H(lon,lat):
    for a,x0,y0,dx,dy in tiles:
        c=(lon-x0)/dx;r=(y0-lat)/dy
        if 0<=c<a.shape[1]-1 and 0<=r<a.shape[0]-1:
            i,j=int(r),int(c);fr,fc=r-i,c-j
            return (a[i,j]*(1-fr)*(1-fc)+a[i,j+1]*(1-fr)*fc+a[i+1,j]*fr*(1-fc)+a[i+1,j+1]*fr*fc)
    return None
# 보는 자리: US-163 북동쪽 구간(바위산을 남남서로 바라봄). 눈높이 1.5m
VLON,VLAT=float(os.environ.get('VLON',-110.047)),float(os.environ.get('VLAT',37.060))
h0=float(H(VLON,VLAT))+1.5
kx=111320*math.cos(math.radians(VLAT));ky=110574
az=np.arange(0,360,.25);ang=[];far=[]
for A in az:
    best=-90;bd=0;s=math.sin(math.radians(A));c=math.cos(math.radians(A))
    for d in range(60,40000,30):
        h=H(VLON+d*s/kx,VLAT+d*c/ky)
        if h is None: break
        e=math.degrees(math.atan2(h-h0-d*d/12742000,d))   # 지구 곡률
        if e>best: best=e;bd=d
    ang.append(round(float(best),3));far.append(bd)
json.dump({'view':[VLON,VLAT],'eye':round(h0,1),'step':.25,'elev':ang,'dist':far},open(OUT+'/horizon.json','w'))
# 실루엣 그림: 휴대폰 세로 화면 폭(390px, 가로 시야 약 31도 = 12.6px/도)으로 실제 비율 그대로(EX=1)와 과장(EX배)
CAZ=float(os.environ.get('CAZ',210));PX=12.6
for EX in (1,float(os.environ.get('EX',3))):
    W,Hh=390,260;im=Image.new('RGBA',(W,Hh),(0,0,0,0));d=ImageDraw.Draw(im);hy=200
    for x in range(W):
        A=(CAZ+(x-W/2)/PX)%360;k=int(A/.25)%len(ang);e=ang[k];dist=far[k]
        y=int(hy-e*PX*EX);sh=max(0,min(1,dist/15000));col=(int(150+70*sh),int(60+70*sh),int(40+60*sh))
        d.line([(x,y),(x,Hh)],fill=col)
    im.save(OUT+'/horizon_x%s.png'%('%g'%EX))
# 위에서 본 음영도(바위산 자리 확인용): 경도 -110.20~-110.00, 위도 36.93~37.10
lo0,lo1,la0,la1=-110.20,-110.00,36.93,37.10;N=600
g=np.zeros((N,N),np.float32)
for i in range(N):
    for j in range(N):
        v=H(lo0+(lo1-lo0)*j/N,la1-(la1-la0)*i/N);g[i,j]=v if v is not None else 0
gy,gx=np.gradient(g);sh=np.clip(.5+(-gx*.7-gy*.7)/30,0,1)
rgb=np.stack([sh*200+40,sh*120+30,sh*90+20],-1).astype(np.uint8)
Image.fromarray(rgb).save(OUT+'/hillshade.png')
print('eye m',round(h0),'max elev deg',max(ang),'at az',az[int(np.argmax(ang))],'dist',far[int(np.argmax(ang))])
