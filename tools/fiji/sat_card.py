"""피지 도시 카드·로딩 사진(위성) 만들기 (2026-12-06, 사용자 선택: 시안 docs/mockups/fiji_card_photos4.html 3번)
사용:
  pip install rasterio pyproj
  python3 tools/fiji/sat_card.py <작업폴더> img/cities
하는 일:
  1. earth-search(AWS 공개 STAC, 열쇠 없음)에서 센티넬-2 L2A(구름 6% 미만, 2022~2025) 장면을 찾는다(UTM 60K 격자 VE~XG 9칸)
  2. 칸마다 구름 적은 12장의 TCI(실제 색 그림)를 100m로 읽어, 같은 자리 값의 가운데 값(중앙값)을 쓴다 → 구름·빈 곳이 빠진 실제 화소
  3. 밝기만 올려(감마 0.72, 1.55배) 카드 480×270, 로딩 720×1560으로 자르고 시가토카에 분홍 점과 SIGATOKA 글자
출처 표시: Contains modified Copernicus Sentinel data (img/cities/CREDITS.md)
환경 변수: GDAL_DISABLE_READDIR_ON_OPEN=EMPTY_DIR CPL_VSIL_CURL_ALLOWED_EXTENSIONS=.tif (빨라짐)
"""
import json,sys,os,urllib.request
import numpy as np,rasterio,pyproj
from rasterio.merge import merge
from rasterio.enums import Resampling
from PIL import Image,ImageDraw,ImageFont
WORK,OUT=sys.argv[1:3];os.makedirs(WORK,exist_ok=True)
RES=100;X0,Y1=399960,8200000;W=int(320000/RES);H=int(330000/RES)   # UTM 60S(EPSG:32760) 범위: 동 399960~719960, 북 7870000~8200000
def stac(sq):
    q={"collections":["sentinel-2-l2a"],"query":{"mgrs:utm_zone":{"eq":60},"mgrs:latitude_band":{"eq":"K"},"mgrs:grid_square":{"eq":sq},"eo:cloud_cover":{"lt":6}},
       "datetime":"2022-01-01T00:00:00Z/2025-11-30T00:00:00Z","limit":100}
    r=urllib.request.Request('https://earth-search.aws.element84.com/v1/search',data=json.dumps(q).encode(),headers={'Content-Type':'application/json'})
    return json.load(urllib.request.urlopen(r,timeout=120))['features']
acc=np.zeros((H,W,3),np.float32);cnt=np.zeros((H,W),np.float32)
for sq in ['VE','VF','VG','WE','WF','WG','XE','XF','XG']:
    F=stac(sq);F.sort(key=lambda x:x['properties']['eo:cloud_cover']+(50 if x['properties'].get('s2:nodata_pixel_percentage',0)>=95 else 0))
    srcs=[rasterio.open('/vsicurl/'+x['assets']['visual']['href']) for x in F[:12]]
    if not srcs: continue
    stack=[]
    for s in srcs:
        a,tr=merge([s],bounds=srcs[0].bounds,res=RES,nodata=0,resampling=Resampling.average);stack.append(a.transpose(1,2,0).astype(np.float32))
    S=np.stack(stack);S[S.sum(-1)==0]=np.nan
    with np.errstate(all='ignore'): med=np.nanmedian(S,axis=0)
    c0=int((tr[2]-X0)/RES);r0=int((Y1-tr[5])/RES);h,w=med.shape[:2]
    rr=slice(max(r0,0),min(r0+h,H));cc=slice(max(c0,0),min(c0+w,W))
    sub=med[rr.start-r0:rr.stop-r0,cc.start-c0:cc.stop-c0];ok=~np.isnan(sub[...,0])
    acc[rr,cc][ok]+=sub[ok];cnt[rr,cc][ok]+=1;print(sq,len(srcs),flush=True)
img=np.where(cnt[...,None]>0,acc/np.maximum(cnt,1)[...,None],0).astype(np.uint8)
Image.fromarray(img).save(WORK+'/s2_median.png')
a=np.clip(1.55*(img.astype(np.float32)/255)**0.72,0,1);t=Image.fromarray((a*255).astype(np.uint8))
ex,ny=pyproj.Transformer.from_crs(4326,32760,always_xy=True).transform(177.508,-18.142);PX=((ex-X0)/RES,(Y1-ny)/RES)
k=3200/776;CB=tuple(int(v*k) for v in (262,272,752,548));LB=tuple(int(v*k) for v in (335,30,665,747))   # 카드·로딩 자르기(섬 가운데)
def pin(im,box):
    d=ImageDraw.Draw(im);sx=im.width/(box[2]-box[0]);x=(PX[0]-box[0])*sx;y=(PX[1]-box[1])*sx;r=max(4,im.width//100)
    d.ellipse((x-r*2.3,y-r*2.3,x+r*2.3,y+r*2.3),outline=(255,79,163),width=max(2,r//2));d.ellipse((x-r,y-r,x+r,y+r),fill=(255,79,163))
    f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',max(13,im.width//30));d.text((x-r*4,y+r*3),'SIGATOKA',font=f,fill='white',stroke_width=3,stroke_fill='black')
    return im
pin(t.crop(CB).resize((960,540),Image.LANCZOS),CB).resize((480,270),Image.LANCZOS).save(OUT+'/fiji.jpg',quality=90)
pin(t.crop(LB).resize((720,1560),Image.LANCZOS),LB).save(OUT+'/fiji_ld.jpg',quality=85)
print('끝')
