"""호놀룰루(와이키키~다이아몬드 헤드) 게임 지도 만들기 (2026-12-05, 범위는 사용자 선택 ③: docs/mockups/honolulu_range3.png)
사용:
  BOX=21.250,-157.850,21.300,-157.790 bash tools/lofoten/fetch_osm.sh 받은파일.json   (mail.ru 서버가 잘 됨)
  해변(natural=beach): Overpass에 [out:json];(way["natural"="beach"](21.245,-157.85,21.30,-157.79);relation["natural"="beach"](같은 범위););out body geom; -> beach.json
  BEACH=beach.json python3 tools/honolulu/build_honolulu.py 받은파일.json cities/honolulu
하는 일:
  1. 알라와이 운하 바깥(북쪽·북동쪽) 주택가 건물을 뺀다(휴대폰 성능, 3,554채 -> 약 2,400채). 길은 남긴다
  2. tools/city/build_osm_city.py로 길·건물·녹지·물(운하)을 만든다(칸 파일 tiles/)
  3. 바다: OSM 해안선(natural=coastline)을 사각형으로 잘라 땅 고리를 만들고, 바다 = 사각형 - 땅. map.js water 맨 앞에 넣는다(로포텐 방식)
게임 범위(경도·위도): -157.842,21.253 ~ -157.803,21.290 (약 4.0×4.1km)
"""
import json,math,sys,os,subprocess,tempfile
import numpy as np
RAW,OUT=sys.argv[1:3]
BOX=(-157.842,21.253,-157.803,21.290);ORIGIN=((BOX[0]+BOX[2])/2,(BOX[1]+BOX[3])/2);MARGIN=700
here=os.path.dirname(os.path.abspath(__file__))
els=json.load(open(RAW))['elements']
# ---------- 1. 운하 바깥 건물 빼기 ----------
canal=[e for e in els if e.get('tags',{}).get('name')=='Ala Wai Canal'][0]['geometry']
cpts=[(p['lon'],p['lat']) for p in canal]
def canal_lat(x):
    ys=[y for X,y in cpts if abs(X-x)<0.0008];return max(ys) if ys else None
def beyond(x,y):
    if x>-157.8169: return y>21.2745 and x<-157.809
    c=canal_lat(x);return c is not None and y>c-0.0003 and x>-157.8412
keep=[];cut=0
for e in els:
    if e['type']=='way' and 'building' in e.get('tags',{}) and 'geometry' in e:
        g=e['geometry'];cx=sum(p['lon'] for p in g)/len(g);cy=sum(p['lat'] for p in g)/len(g)
        if beyond(cx,cy): cut+=1;continue
    keep.append(e)
print('운하 바깥 건물 뺌',cut)
tmp=tempfile.NamedTemporaryFile('w',suffix='.json',delete=False);json.dump({'elements':keep},tmp);tmp.close()
# ---------- 2. 공통 도구 ----------
subprocess.run([sys.executable,os.path.join(here,'..','city','build_osm_city.py'),tmp.name,OUT,'--box='+','.join(map(str,BOX)),'--origin='+','.join(map(str,ORIGIN)),
                '--names','name:en,name','--title','호놀룰루 와이키키~다이아몬드 헤드','--city-js','Honolulu'],check=True)
os.unlink(tmp.name)
js=open(OUT+'/map.js').read();head,body=js.split('window.CITY_MAP=',1);D=json.loads(body.rstrip().rstrip(';'))
lon0,lat0=ORIGIN;kx=111320*math.cos(math.radians(lat0));ky=110574
def P(lon,lat): return ((lon-lon0)*kx,-(lat-lat0)*ky)
bx0,bz0=P(BOX[0],BOX[3]);bx1,bz1=P(BOX[2],BOX[1])
X0,Z0,X1,Z1=bx0-MARGIN,bz0-MARGIN,bx1+MARGIN,bz1+MARGIN
# ---------- 3. 바다 (tools/lofoten/build_lofoten.py에서 가져옴) ----------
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
# ---------- 4. 모래사장 (map.js beach: [[x,z,x,z...](0.1m)], extras.js가 모래색 바닥과 파라솔로 그린다) ----------
D['beach']=[]
if os.environ.get('BEACH'):
  for e in json.load(open(os.environ['BEACH']))['elements']:
    gs=[e['geometry']] if e['type']=='way' else [m['geometry'] for m in e.get('members',[]) if m.get('role')=='outer' and 'geometry' in m]
    for g in gs:
      r=[P(q['lon'],q['lat']) for q in g]
      if any(X0<x<X1 and Z0<z<Z1 for x,z in r): D['beach'].append([v for x,z in r[:-1] if True for v in (round(x*10),round(z*10))])
  print('모래사장',len(D['beach']))
open(OUT+'/map.js','w').write(head.replace('*/','바다: tools/honolulu/build_honolulu.py */',1)+'window.CITY_MAP='+json.dumps(D,separators=(',',':'),ensure_ascii=False)+';\n')
print('map.js KB',os.path.getsize(OUT+'/map.js')//1024)
