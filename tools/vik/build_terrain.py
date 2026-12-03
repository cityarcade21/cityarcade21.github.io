"""비크 지형(언덕·절벽) -> cities/vik/terrain.js (window.CITY_TERRAIN). cities/vik/extras.js가 땅 그물로 만든다
사용: python3 tools/vik/build_terrain.py 높이자료폴더 cities/vik
- 높이 자료: Copernicus GLO-30 (30m, 무료. © DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018, provided under COPERNICUS by the European Union and ESA)
  받기: https://copernicus-dem-30m.s3.amazonaws.com/Copernicus_DSM_COG_10_N63_00_W020_00_DEM/Copernicus_DSM_COG_10_N63_00_W020_00_DEM.tif (W019도 같은 꼴)
- 게임 길은 평평하다(높이 0). 그래서 땅 높이 = (실제 높이 - 가까운 길의 실제 높이) 이고, 길과 건물 가까이는 0으로 눌러 평평하게 만든다
  (길 가장자리에서 36m 안은 0, 95m에서 제 높이. 그물 간격 25m의 세모가 길 위를 덮지 않게). 오르막 쪽은 언덕·절벽이 그대로 서고, 내리막 쪽은 0(길 높이)에서 멈춘다
- 칸마다 땅 종류: 0 풀·이끼, 1 바위·자갈, 2 검은 모래, 3 바다(그물에서 뺀다)
"""
import json,math,sys,os,base64
import numpy as np
from PIL import Image,ImageDraw
DEM,OUT=sys.argv[1],sys.argv[2]
s=open(OUT+'/map.js').read();M=json.loads(s[s.index('=')+1:].rstrip().rstrip(';'))
lon0,lat0=M['origin'];kx=111320*math.cos(math.radians(lat0));ky=110574
STEP=25.0
bx=[v/10 for v in M['box']];PAD=250
x0,z0,x1,z1=bx[0]-PAD,bx[1]-PAD,bx[2]+PAD,bx[3]+PAD
nx=int((x1-x0)/STEP)+1;nz=int((z1-z0)/STEP)+1
X,Z=np.meshgrid(x0+np.arange(nx)*STEP,z0+np.arange(nz)*STEP)
LON=lon0+X/kx;LAT=lat0-Z/ky
# 높이 자료 읽기 (1도 칸 두 개: W020은 경도 -20~-19, W019는 -19~-18. 위도 63~64, 위쪽 줄이 64도)
tiles={}
for w in (20,19):
    a=np.array(Image.open(f'{DEM}/Copernicus_DSM_COG_10_N63_00_W0{w}_00_DEM.tif'),dtype=np.float32);tiles[w]=a
def dem(lon,lat):
    out=np.zeros(lon.shape,np.float32)
    for w,a in tiles.items():
        m=(lon>=-w)&(lon<-w+1)
        if not m.any(): continue
        H,W=a.shape;c=(lon[m]+w)*W-.5;r=(64-lat[m])*H-.5
        c0=np.clip(np.floor(c).astype(int),0,W-2);r0=np.clip(np.floor(r).astype(int),0,H-2);fc=np.clip(c-c0,0,1);fr=np.clip(r-r0,0,1)
        out[m]=a[r0,c0]*(1-fc)*(1-fr)+a[r0,c0+1]*fc*(1-fr)+a[r0+1,c0]*(1-fc)*fr+a[r0+1,c0+1]*fc*fr
    return out
H=dem(LON,LAT)
# 땅 종류: 그물 점 하나 = 그림 한 칸으로 다각형을 칠한다
cls=Image.new('L',(nx,nz),0);d=ImageDraw.Draw(cls)
P=lambda f:[((f[i]/10-x0)/STEP,(f[i+1]/10-z0)/STEP) for i in range(0,len(f),2)]
N=M['nat']
for f in N['rock']:
    if len(f)>=6: d.polygon(P(f),fill=1)
d.polygon(P(N['sea']),fill=3)
for f in N['stack']:
    if len(f)>=6: d.polygon(P(f),fill=3)   # 기둥 바위는 extras.js가 따로 세운다
for f in N['beach']:
    if len(f)>=6: d.polygon(P(f),fill=2)
C=np.array(cls,dtype=np.uint8)
C[(C==3)&(H>2.5)]=1   # 해안선 그림이 거칠어 땅을 바다로 칠한 곳(절벽 끝)은 바위로
# 검은 모래: OSM 해변 다각형이 좁아서, 바다에서 300m 안의 낮은 땅(실제 높이 7m 아래)도 모래로 (비크 앞 해변은 폭이 100~200m)
near=(C==3)
for _ in range(12):
    n2=near.copy();n2[1:]|=near[:-1];n2[:-1]|=near[1:];n2[:,1:]|=near[:,:-1];n2[:,:-1]|=near[:,1:];near=n2
C[near&(C!=3)&(H<7)]=2
# 길 위의 점(5m마다)과 그 자리 실제 높이, 길 반폭
nd=M['nodes'];pts=[];hws=[]
for e in M['edges']:
    a,b=e[0],e[1];q=[(nd[2*a]/10,nd[2*a+1]/10)]+[(e[i]/10,e[i+1]/10) for i in range(7,len(e),2)]+[(nd[2*b]/10,nd[2*b+1]/10)]
    for (ax,az),(bx_,bz) in zip(q,q[1:]):
        L=math.hypot(bx_-ax,bz-az);n=max(1,int(L/5))
        for k in range(n): t=k/n;pts.append((ax+(bx_-ax)*t,az+(bz-az)*t));hws.append(e[2]/20)
    pts.append(q[-1]);hws.append(e[2]/20)
RP=np.array(pts);RH=dem(lon0+RP[:,0]/kx,lat0-RP[:,1]/ky);RW=np.array(hws)
# 건물 (중심, 반지름)
BC=[];BR=[]
CHURCH=[(-19.00282,63.42051),(-19.0476,63.41886)]   # 언덕 위 교회 둘레는 누르지 않는다(extras.js가 땅 높이에 세운다)
CH=[((lo-lon0)*kx,-(la-lat0)*ky) for lo,la in CHURCH]
for b in M['bld']:
    f=b[1:];xs=np.array(f[0::2])/10;zs=np.array(f[1::2])/10;cx,cz=xs.mean(),zs.mean()
    if min(math.hypot(cx-a,cz-c) for a,c in CH)<14: continue
    BC.append((cx,cz));BR.append(np.hypot(xs-cx,zs-cz).max())
BC=np.array(BC);BR=np.array(BR)
V=np.stack([X.ravel(),Z.ravel()],1);n=len(V)
droad=np.full(n,1e9);base=np.zeros(n);wsum=np.zeros(n);dbld=np.full(n,1e9);near_h=np.zeros(n)
for i in range(0,n,1500):
    v=V[i:i+1500];dd=np.hypot(v[:,None,0]-RP[None,:,0],v[:,None,1]-RP[None,:,1])
    k=dd.argmin(1);droad[i:i+1500]=dd[np.arange(len(v)),k]-RW[k];near_h[i:i+1500]=RH[k]
    w=1/(dd+30)**3;base[i:i+1500]=(w*RH[None,:]).sum(1)/w.sum(1)
    db=np.hypot(v[:,None,0]-BC[None,:,0],v[:,None,1]-BC[None,:,1])-BR[None,:];dbld[i:i+1500]=db.min(1)
ss=lambda a,b,x:np.clip((x-a)/(b-a),0,1)**2*(3-2*np.clip((x-a)/(b-a),0,1))
ramp=np.minimum(ss(36,95,droad),ss(3,25,dbld))   # 그물 한 칸(25m)의 대각선보다 넓게 눌러야 세모 하나가 길을 덮지 않는다
h=(H.ravel()-base)*ramp
h=np.maximum(h,0)   # 엔진 바닥판(높이 -0.08)보다 낮으면 보라색 바닥이 비친다
c=C.ravel()
rb=ss(36,60,droad)[c==2];h[c==2]=np.minimum(np.maximum(h[c==2],.6*rb),np.maximum(.6*rb,h[c==2]*.3))   # 모래는 낮게, 바다(높이 .35)보다는 위. 길 가까이는 길 높이(0)
h[c==3]=-4
q=np.round(h*8).astype(np.int16)
js=('/* 비크 지형. tools/vik/build_terrain.py로 만듦. 높이: Copernicus GLO-30 (© DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018, provided under COPERNICUS by the European Union and ESA).\n'
    '   x0,z0: 첫 점(m), step: 간격(m), nx·nz: 점 수, h: Int16(높이×8, 길=0) base64, c: Uint8 땅 종류(0 풀 1 바위 2 모래 3 바다) base64 */\n'
    'window.CITY_TERRAIN='+json.dumps({'x0':x0,'z0':z0,'step':STEP,'nx':nx,'nz':nz,'h':base64.b64encode(q.tobytes()).decode(),'c':base64.b64encode(c.astype(np.uint8).tobytes()).decode()},separators=(',',':'))+';\n')
open(OUT+'/terrain.js','w').write(js)
print('grid',nx,nz,'h min/max',float(h.min()),float(h.max()),'classes',np.bincount(c,minlength=4).tolist(),'KB',len(js)//1024)
