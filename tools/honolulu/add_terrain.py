"""호놀룰루 다이아몬드 헤드 분화구 지형을 map.js에 넣기 (2026-12-05, 사용자 선택 시안 ② 높이 1.5배: docs/mockups/honolulu_crater.html)
사용:
  curl -o 지형.tif https://copernicus-dem-30m.s3.amazonaws.com/Copernicus_DSM_COG_10_N21_00_W158_00_DEM/Copernicus_DSM_COG_10_N21_00_W158_00_DEM.tif
  pip install tifffile imagecodecs
  python3 tools/honolulu/add_terrain.py 지형.tif cities/honolulu
하는 일 (로포텐 방식, tools/lofoten/build_lofoten.py의 지형 부분):
  - Copernicus GLO-30 높이를 분화구 둘레 사각형(지도 동쪽 끝 바깥까지)만 32m 칸으로 잘라 1.5배
  - 건물 가까이 8m 안은 0, 60m까지 서서히. 차도는 가장자리에서 40m까지 0, 그 뒤 60m에 걸쳐 올라간다(지형 세모가 길을 덮지 않게)
  - 분화구 중심에서 1200~1500m 사이에서 0으로 줄이고 5m 아래는 0(나무·건물 자국 지우기)
  - 사각형 가장자리 150m는 0으로 줄여 끊김이 없게
  - map.js에 terrain {x0,z0,step,nx,nz,h(base64 uint16, 0.25m 단위, 0=바다)} 를 넣는다(이미 있으면 바꾼다). 지도를 다시 만들면(build_honolulu.py) 이것도 다시 돌린다
지형: Copernicus DEM GLO-30 (© DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018, ESA 제공)
"""
import json,math,sys,os,base64,glob
import numpy as np,tifffile
DEM,OUT=sys.argv[1:3]
SCALE=1.5;STEP=32
SMOOTH=float(os.environ.get('SMOOTH','0'))   # 봉우리 둥글게: 높이를 이웃 칸과 섞는 정도(칸 수, 0=안 함)
ROADFLAT=float(os.environ.get('ROADFLAT','40'))   # 차도 중심선에서 이 거리까지는 평평(칸 대각선 45m 안쪽 꼭짓점이 길 위 세모를 만든다)
RAMP=float(os.environ.get('RAMP','60'))       # 차도·건물에서 이 거리(m)까지 서서히 올라감
SLOPE=float(os.environ.get('SLOPE','0'))     # 차도 옆 비탈 기울기 상한(높이/거리, 0=없음). 높이 = min(높이, SLOPE×(차도 거리-8m))
DUMP=os.environ.get('DUMP')                    # 시안용: 높이 칸을 .npy로 저장하고 map.js는 안 고침
AREA=(-157.8225,21.2500,-157.7905,21.2830)   # 분화구 둘레(경도·위도). 동쪽 끝은 지도 범위(-157.803) 바깥 풍경
src=open(OUT+'/map.js').read();i0=src.index('window.CITY_MAP=')
head=src[:i0];D=json.loads(src[i0+len('window.CITY_MAP='):].rstrip().rstrip(';'))
lon0,lat0=D['origin'];kx=111320*math.cos(math.radians(lat0));ky=110574
def P(lon,lat): return ((lon-lon0)*kx,-(lat-lat0)*ky)
X0,Z1=P(AREA[0],AREA[1]);X1,Z0=P(AREA[2],AREA[3]);X0=math.floor(X0/STEP)*STEP;Z0=math.floor(Z0/STEP)*STEP
nx=int((X1-X0)//STEP)+1;nz=int((Z1-Z0)//STEP)+1
xs=X0+np.arange(nx)*STEP;zs=Z0+np.arange(nz)*STEP;GX,GZ=np.meshgrid(xs,zs)
tf=tifffile.TiffFile(DEM);pg=tf.pages[0];Hd=pg.asarray().astype(np.float32)
tl=pg.tags['ModelTiepointTag'].value;sc=pg.tags['ModelPixelScaleTag'].value
lon=lon0+GX/kx;lat=lat0-GZ/ky
c=(lon-tl[3])/sc[0];r=(tl[4]-lat)/sc[1]
c0=np.floor(c).astype(int);r0=np.floor(r).astype(int);fc=c-c0;fr=r-r0
h=(Hd[r0,c0]*(1-fc)*(1-fr)+Hd[r0,c0+1]*fc*(1-fr)+Hd[r0+1,c0]*(1-fc)*fr+Hd[r0+1,c0+1]*fc*fr)
sea_m=h<=0.5
# 차도·건물까지 거리
dist=np.full(h.shape,1e9,np.float32)
nodes=D['nodes'];N=[(nodes[i]/10,nodes[i+1]/10) for i in range(0,len(nodes),2)]
for e in D['edges']:
    pts=[N[e[0]]]+[(e[k]/10,e[k+1]/10) for k in range(7,len(e),2)]+[N[e[1]]];hw=e[2]/20
    for a,b in zip(pts,pts[1:]):
        ax,az=a;dx,dz=b[0]-ax,b[1]-az;L2=dx*dx+dz*dz or 1e-9
        m=(GX>min(ax,b[0])-80)&(GX<max(ax,b[0])+80)&(GZ>min(az,b[1])-80)&(GZ<max(az,b[1])+80)
        if not m.any(): continue
        t=np.clip(((GX[m]-ax)*dx+(GZ[m]-az)*dz)/L2,0,1);d=np.hypot(GX[m]-ax-t*dx,GZ[m]-az-t*dz)-hw
        dist[m]=np.minimum(dist[m],d)
droad=dist.copy()   # 차도까지만 거리(비탈 기울기 상한용. 비탈 위 외딴 건물 때문에 골이 파이지 않게)
edge=np.minimum.reduce([GX-X0,X0+(nx-1)*STEP-GX,GZ-Z0,Z0+(nz-1)*STEP-GZ]);fade=np.clip(edge/150,0,1)
cx,cz=P(-157.8045,21.2648);rr=np.hypot(GX-cx,GZ-cz);core=np.clip((1500-rr)/300,0,1)   # 분화구 중심에서 1200m까지 그대로(레아히 봉이 약 910m), 1500m에서 0(시내 쪽 나무·건물 자국 지우기: GLO-30은 나무 높이도 들어 있음)
raw=np.maximum(h-5,0)*SCALE*fade*core
def cell(x,z): return min(max(int(round((z-Z0)/STEP)),0),nz-1),min(max(int(round((x-X0)/STEP)),0),nx-1)
HILL=os.environ.get('HILLB','1')=='1'   # 비탈 위 외딴 건물(차도에서 120m 넘게, 그 자리 언덕 60m 넘게): 둘레를 깎지 않고 지도에서 뺀다(언덕에 묻히므로). 0이면 예전처럼 둘레를 깎음. 2026-12-05 사용자 선택(시안 비탈 ②)으로 기본 1
def hillside(p):
    cx,cz=p.mean(0);j,i=cell(cx,cz);return HILL and raw[j,i]>60 and droad[j,i]>120
gone=0
for f in sorted(glob.glob(OUT+'/tiles/*.json')):
    T=json.load(open(f));keep=[]
    for b in T['b']:
        p=np.array(b[2:]).reshape(-1,2)/10
        if hillside(p): gone+=1;continue
        keep.append(b);cx,cz=p.mean(0);rad=np.hypot(*(p-[cx,cz]).T).max()
        m=(np.abs(GX-cx)<rad+80)&(np.abs(GZ-cz)<rad+80)
        if m.any(): dist[m]=np.minimum(dist[m],np.hypot(GX[m]-cx,GZ[m]-cz)-rad)
    if len(keep)<len(T['b']) and not DUMP:
        T['b']=keep;open(f,'w').write(json.dumps(T,separators=(',',':')))
        k=os.path.basename(f)[2:-5].replace('_',',');D['tiles'][k]=len(keep)
print('비탈 위 외딴 건물 뺌',gone)
ramp=np.clip((dist-8)/(RAMP-8),0,1)
rr_=np.clip((droad-ROADFLAT)/60,0,1);ramp=np.minimum(ramp,rr_);ramp=ramp*ramp*(3-2*ramp)   # 차도는 ROADFLAT(m)까지 0: 지형 칸(32m) 세모가 길 위를 덮지 않게(0.180에서 길 위로 최대 4.8m 덮였음)
base=np.maximum(h-5,0)
if SMOOTH>0:   # 가우스 섞기(분리형). 높은 곳일수록 많이 섞어 봉우리 끝만 둥글게
    r=int(SMOOTH*3);k=np.exp(-0.5*(np.arange(-r,r+1)/SMOOTH)**2);k/=k.sum();pad=np.pad(base,r,mode='edge')
    sm=np.apply_along_axis(lambda v:np.convolve(v,k,'valid'),1,pad);sm=np.apply_along_axis(lambda v:np.convolve(v,k,'valid'),0,sm)
    w=np.clip((base-80)/80,0,1);base=base*(1-w)+sm*w
hh=base*SCALE*ramp*fade*core
if SLOPE>0: hh=np.minimum(hh,np.maximum(droad-8,0)*SLOPE)
if DUMP: np.savez(DUMP,hh=hh,x0=X0,z0=Z0,step=STEP);print('저장',DUMP,'최고',round(float(hh.max())));sys.exit()
q=np.where(sea_m,0,np.clip(np.round(hh*4)+1,1,65535)).astype('<u2')
D['terrain']={'x0':int(X0),'z0':int(Z0),'step':STEP,'nx':nx,'nz':nz,'h':base64.b64encode(q.tobytes()).decode()}
print('지형 칸',nx,'x',nz,'최고',round(float(hh.max())),'m, 바다 칸',int(sea_m.sum()),'건물 뺌',gone)
if '지형: Copernicus' not in head: head=head.replace('*/','지형: Copernicus DEM GLO-30, tools/honolulu/add_terrain.py */',1)
open(OUT+'/map.js','w').write(head+'window.CITY_MAP='+json.dumps(D,separators=(',',':'),ensure_ascii=False)+';\n')
print('map.js KB',os.path.getsize(OUT+'/map.js')//1024)
