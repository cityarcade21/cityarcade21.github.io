"""로포텐(레이네·함뇌위) 게임 지도 만들기
사용:
  bash tools/lofoten/fetch_osm.sh 받은파일.json
  curl -o 지형.tif https://copernicus-dem-30m.s3.amazonaws.com/Copernicus_DSM_COG_10_N67_00_E013_00_DEM/Copernicus_DSM_COG_10_N67_00_E013_00_DEM.tif
  pip install tifffile imagecodecs
  python3 tools/lofoten/build_lofoten.py 받은파일.json 지형.tif cities/lofoten
하는 일:
  1. tools/city/build_osm_city.py로 길·건물(--max-levels 2: 높이 모르는 집은 1~2층, 엘 찰텐과 같은 옵션)을 만든다(--no-tiles, 한 파일)
  2. 바다: OSM 해안선(natural=coastline, 땅이 진행 방향 왼쪽)을 지형 범위 사각형으로 잘라 땅 고리를 만들고,
     바다 = 사각형에서 땅 고리를 뺀 것. map.js water 맨 앞에 [바깥, 구멍...]으로 넣는다
  3. 지형: Copernicus GLO-30(30m 위성 지형, 무료) 높이를 32m 칸으로. 차도·건물 가까이(8m 안)는 평평하게(0), 60m까지 서서히 올라간다
     엔진 땅은 평평하므로 차도와 마을은 바닷가 높이 그대로, 산은 그 둘레에서 솟는다. map.js terrain {x0,z0,step,nx,nz,h(base64 uint16, 0.25m 단위, 0=바다)}
  4. 터널 입구: 터널(tunnel=yes) 차도가 게임 범위 안에서 끝나는 자리 -> map.js tunnels [[x,z,dx,dz,이름]] (좌표 m, d는 터널 안쪽 방향)
게임 범위(경도·위도): 13.060,67.9235 ~ 13.145,67.9525 (남쪽 람스비크 터널 입구 ~ 북쪽 함뇌위 터널 입구). 지형·바다는 둘레 2.5km 더
지도 출처: © OpenStreetMap contributors (ODbL), 지형: Copernicus DEM GLO-30 (© DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018, ESA 제공)
"""
import json,math,sys,os,subprocess,base64
import numpy as np,tifffile
RAW,DEM,OUT=sys.argv[1:4]
BOX=(13.060,67.9235,13.145,67.9525);ORIGIN=(13.0888,67.9330);MARGIN=2500
here=os.path.dirname(os.path.abspath(__file__))
subprocess.run([sys.executable,os.path.join(here,'..','city','build_osm_city.py'),RAW,OUT,'--box',','.join(map(str,BOX)),'--origin',','.join(map(str,ORIGIN)),
                '--names','name','--no-tiles','--max-levels','2','--title','로포텐 레이네·함뇌위','--city-js','Lofoten'],check=True)
js=open(OUT+'/map.js').read();head,body=js.split('window.CITY_MAP=',1);D=json.loads(body.rstrip().rstrip(';'))
# 길 폭: OSM에 차로 수가 없으면 공통 도구가 큰길을 20m로 잡는데, 실제 E10은 6~7m라 길가 집이 아스팔트 위에 올라온다(차가 집에 걸려 멈춤).
# 실제에 가깝게 큰길 8m, 중간 7m, 골목 5.5m를 넘지 않게 줄인다(e[2]는 폭×10, e[5]는 종류)
WMAX={0:80,1:70,3:55}
for e in D['edges']: e[2]=min(e[2],WMAX.get(e[5],60))
# 차도 위에 걸친 건물(OSM에서 길과 살짝 겹친 창고 등)은 차를 막으므로 뺀다
_N=[(D['nodes'][i]/10,D['nodes'][i+1]/10) for i in range(0,len(D['nodes']),2)];_S=[]
for e in D['edges']:
    _p=[_N[e[0]]]+[(e[k]/10,e[k+1]/10) for k in range(7,len(e),2)]+[_N[e[1]]];_S+=[(a,b,e[2]/20) for a,b in zip(_p,_p[1:])]
def _onroad(b):
    P=[(b[i]/10,b[i+1]/10) for i in range(1,len(b),2)]
    for (ax,az),(bx,bz),hw in _S:
        dx,dz=bx-ax,bz-az;L2=dx*dx+dz*dz or 1e-9
        for x,z in P:
            u=max(0,min(1,((x-ax)*dx+(z-az)*dz)/L2))
            if math.hypot(x-ax-u*dx,z-az-u*dz)<hw-.5: return True
    return False
_n0=len(D['bld']);D['bld']=[b for b in D['bld'] if not _onroad(b)];print('차도에 걸친 건물 뺌',_n0-len(D['bld']))
lon0,lat0=ORIGIN;kx=111320*math.cos(math.radians(lat0));ky=110574
def P(lon,lat): return ((lon-lon0)*kx,-(lat-lat0)*ky)          # 게임 좌표 m (x 동, z 남)
def LL(x,z): return (lon0+x/kx,lat0-z/ky)
bx0,bz0=P(BOX[0],BOX[3]);bx1,bz1=P(BOX[2],BOX[1])
X0,Z0,X1,Z1=bx0-MARGIN,bz0-MARGIN,bx1+MARGIN,bz1+MARGIN
els=json.load(open(RAW))['elements']
# ---------- 바다 ----------
# 계산은 y가 위(북)인 좌표 (x, -z)에서: 땅이 왼쪽, 사각형 둘레는 반시계로 돌면 안쪽이 왼쪽
coast=[[ (P(g['lon'],g['lat'])[0],-P(g['lon'],g['lat'])[1]) for g in e['geometry']] for e in els if e['type']=='way' and e.get('tags',{}).get('natural')=='coastline']
# 조각 잇기(방향 그대로: 앞 조각 끝 = 다음 조각 시작)
def key(p): return (round(p[0],2),round(p[1],2))
chains=[c[:] for c in coast]
merged=True
while merged:
    merged=False;st={key(c[0]):i for i,c in enumerate(chains)}
    for i,c in enumerate(chains):
        j=st.get(key(c[-1]))
        if j is not None and j!=i and key(c[0])!=key(c[-1]):
            chains[i]=c+chains[j][1:];chains.pop(j);merged=True;break
YB0,YB1=-Z1,-Z0   # y 범위
def inside(p): return X0<=p[0]<=X1 and YB0<=p[1]<=YB1
def cross(a,b):
    """a,b 사이에서 사각형 경계와 만나는 점(들)과 t"""
    out=[]
    for k,v in ((0,X0),(0,X1),(1,YB0),(1,YB1)):
        d=b[k]-a[k]
        if d==0: continue
        t=(v-a[k])/d
        if 0<t<=1:
            q=(a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t)
            if X0-1e-6<=q[0]<=X1+1e-6 and YB0-1e-6<=q[1]<=YB1+1e-6: out.append((t,q))
    return sorted(out)
def perim(q):   # 둘레 위치(반시계): 아래(서→동) 0~1, 오른쪽(남→북) 1~2, 위(동→서) 2~3, 왼쪽(북→남) 3~4
    x,y=q;W,H=X1-X0,YB1-YB0
    if abs(y-YB0)<1e-3: return (x-X0)/W
    if abs(x-X1)<1e-3: return 1+(y-YB0)/H
    if abs(y-YB1)<1e-3: return 2+(X1-x)/W
    return 3+(YB1-y)/H
CORNER=[(X1,YB0),(X1,YB1),(X0,YB1),(X0,YB0)]   # 둘레 위치 1,2,3,4(=0)
rings=[];pieces=[];bad=0
for c in chains:
    closed=key(c[0])==key(c[-1])
    if closed and all(inside(p) for p in c): rings.append(c[:-1]);continue
    cur=[c[0]] if inside(c[0]) else None;started_in=cur is not None
    for a,b in zip(c,c[1:]):
        xs=cross(a,b)
        for t,q in xs:
            if cur is None: cur=[q];started_in=False
            else:
                cur.append(q)
                if not started_in: pieces.append(cur)
                else: bad+=1
                cur=None
        if cur is not None and inside(b): cur.append(b)
    if cur is not None: bad+=1
for pc in pieces: pc_in,pc_out=perim(pc[0]),perim(pc[-1]);pc.insert(0,pc_in);pc.insert(1,pc_out)
# 조각 이어 땅 고리 만들기
left=list(range(len(pieces)))
while left:
    i=left.pop(0);ring=list(pieces[i][2:]);start_in=pieces[i][0];out=pieces[i][1]
    for _ in range(len(pieces)+2):
        # out에서 반시계로 가장 가까운 들어오는 자리
        cands=[(((pieces[j][0]-out)%4),j) for j in left]+[(((start_in-out)%4),i)]
        dist,j=min(cands)
        # 지나는 모서리 넣기
        cs=sorted([((cp-out)%4,CORNER[cp-1]) for cp in (1,2,3,4) if 0<(cp-out)%4<dist])
        ring+= [q for _,q in cs]
        if j==i: break
        left.remove(j);ring+=pieces[j][2:];out=pieces[j][1]
    rings.append(ring)
def area(r): return sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(r,r[1:]+r[:1]))/2
def simplify(r,tol=3.0):
    if len(r)<8: return r
    pts=np.array(r);keep=np.zeros(len(pts),bool);keep[0]=keep[-1]=True;st=[(0,len(pts)-1)]
    while st:
        a,b=st.pop();
        if b<=a+1: continue
        A,B=pts[a],pts[b];d=B-A;L=np.hypot(*d) or 1e-9
        v=pts[a+1:b]-A;dd=np.abs(d[0]*v[:,1]-d[1]*v[:,0])/L;k=int(np.argmax(dd))
        if dd[k]>tol: m=a+1+k;keep[m]=True;st+=[(a,m),(m,b)]
    return [tuple(p) for p in pts[keep]]
land=[simplify(r) for r in rings]
land=[r for r in land if len(r)>=3 and area(r)>30]
print('해안선 조각',len(coast),'이음',len(chains),'둘레 조각',len(pieces),'못 이은 끝',bad,'| 땅 고리',len(land),'(반시계',sum(area(r)>0 for r in land),')')
g10=lambda x,y:[round(x*10),round(-y*10)]
E=60   # 바깥 사각형을 자른 범위보다 조금 크게(땅 고리가 바깥 고리에 닿으면 삼각형 나누기가 깨진다)
sea=[[v for p in [(X0-E,YB0-E),(X1+E,YB0-E),(X1+E,YB1+E),(X0-E,YB1+E)] for v in g10(*p)]]+[[v for p in r for v in g10(*p)] for r in land]   # 납작한 [x,z,x,z...] (0.1m)
D['water']=[sea]+D['water']
# ---------- 터널 입구 ----------
tun=[]
for e in els:
    t=e.get('tags',{})
    if e['type']!='way' or t.get('tunnel')!='yes' or t.get('highway') not in('trunk','primary','secondary'): continue
    g=[P(q['lon'],q['lat']) for q in e['geometry']]
    for a,b in ((g[0],g[1]),(g[-1],g[-2])):
        if bx0<=a[0]<=bx1 and bz0<=a[1]<=bz1:
            # 입구에서 터널 안쪽으로 30m 들어간 쪽 방향
            k=1;c=g[0] if a is g[0] else g[-1];seq=g if a is g[0] else g[::-1];s=0;q=seq[0]
            for p in seq[1:]:
                s+=math.hypot(p[0]-q[0],p[1]-q[1]);q=p
                if s>30: break
            dx,dz=q[0]-c[0],q[1]-c[1];L=math.hypot(dx,dz) or 1
            tun.append([round(c[0],1),round(c[1],1),round(dx/L,3),round(dz/L,3),t.get('name','')])
NODE=[(D['nodes'][i]/10,D['nodes'][i+1]/10) for i in range(0,len(D['nodes']),2)]
tun=[t for t in tun if any(math.hypot(t[0]-n[0],t[1]-n[1])<3 for n in NODE)]   # 차도와 이어진 끝만(터널 조각끼리 이음매는 뺌)
D['tunnels']=tun;print('터널 입구',tun)
# ---------- 다리 ----------
# 차도 다리(bridge=yes)의 중심선과 폭. 폭은 가장 가까운 게임 차도에서 가져온다. map.js bridges [[반폭, x,z, x,z ...]] (m)
EP=[]
for e in D['edges']:
    pts=[NODE[e[0]]]+[(e[k]/10,e[k+1]/10) for k in range(7,len(e),2)]+[NODE[e[1]]];EP.append((e[2]/20,pts))
br=[]
for e in els:
    t=e.get('tags',{})
    if e['type']!='way' or t.get('bridge')!='yes' or t.get('highway') not in('trunk','primary','secondary','tertiary','residential','unclassified'): continue
    g=[P(q['lon'],q['lat']) for q in e['geometry']]
    if not any(bx0<=x<=bx1 and bz0<=z<=bz1 for x,z in g): continue
    mx,mz=g[len(g)//2] if len(g)>2 else ((g[0][0]+g[-1][0])/2,(g[0][1]+g[-1][1])/2)
    def sd(pts):
        best=1e9
        for (ax,az),(bx,bz) in zip(pts,pts[1:]):
            dx,dz=bx-ax,bz-az;L2=dx*dx+dz*dz or 1e-9;u=max(0,min(1,((mx-ax)*dx+(mz-az)*dz)/L2));best=min(best,math.hypot(mx-ax-u*dx,mz-az-u*dz))
        return best
    hw=min(EP,key=lambda ep:sd(ep[1]))[0]   # 다리 가운데에서 가장 가까운 차도 선분의 반폭
    br.append([round(hw,1)]+[round(v,1) for p in g for v in p])
D['bridges']=br;print('다리',len(br),[b[0] for b in br])
# ---------- 지형 ----------
tf=tifffile.TiffFile(DEM);pg=tf.pages[0];Hd=pg.asarray().astype(np.float32)
tl=pg.tags['ModelTiepointTag'].value;sc=pg.tags['ModelPixelScaleTag'].value
STEP=32;nx=int((X1-X0)//STEP)+1;nz=int((Z1-Z0)//STEP)+1
xs=X0+np.arange(nx)*STEP;zs=Z0+np.arange(nz)*STEP;GX,GZ=np.meshgrid(xs,zs)
lon=lon0+GX/kx;lat=lat0-GZ/ky
c=(lon-tl[3])/sc[0];r=(tl[4]-lat)/sc[1]
c0=np.clip(np.floor(c).astype(int),0,Hd.shape[1]-2);r0=np.clip(np.floor(r).astype(int),0,Hd.shape[0]-2);fc=c-c0;fr=r-r0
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
for b in D['bld']:
    p=np.array(b[1:]).reshape(-1,2)/10;cx,cz=p.mean(0);rad=np.hypot(*(p-[cx,cz]).T).max()
    m=(np.abs(GX-cx)<rad+80)&(np.abs(GZ-cz)<rad+80)
    if m.any(): dist[m]=np.minimum(dist[m],np.hypot(GX[m]-cx,GZ[m]-cz)-rad)
ramp=np.clip((dist-8)/52,0,1);ramp=ramp*ramp*(3-2*ramp)
hh=np.maximum(h-2,0)*ramp
q=np.where(sea_m,0,np.clip(np.round(hh*4)+1,1,65535)).astype('<u2')
D['terrain']={'x0':X0,'z0':Z0,'step':STEP,'nx':nx,'nz':nz,'h':base64.b64encode(q.tobytes()).decode()}
print('지형 칸',nx,'x',nz,'최고',round(float(hh.max())),'m, 바다 칸',int(sea_m.sum()))
open(OUT+'/map.js','w').write(head.replace('*/','지형: Copernicus DEM GLO-30. tools/lofoten/build_lofoten.py */',1)+'window.CITY_MAP='+json.dumps(D,separators=(',',':'),ensure_ascii=False)+';\n')
print('map.js KB',os.path.getsize(OUT+'/map.js')//1024)
