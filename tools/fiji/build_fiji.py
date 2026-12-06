"""피지 시가토카(코럴 코스트) 게임 지도 만들기 (2026-12-05)
사용:
  bash tools/fiji/fetch_osm.sh 받은파일.json
  python3 tools/fiji/build_fiji.py 받은파일.json cities/fiji
  python3 tools/nature/build_nature.py cities/fiji --dem <높이자료폴더> --hz-km 30 (지형·하늘 지평선, terrain.js)
하는 일:
  1. tools/city/build_osm_city.py로 길·건물·강(natural=water relation)을 만든다(--no-tiles, 높이 모르는 집은 1~2층)
  2. 큰길 폭을 실제에 가깝게 줄이고(퀸스 로드 2차로), 차도에 걸친 건물을 뺀다(로포텐 도구와 같은 규칙)
  3. 바다: OSM 해안선(땅이 진행 방향 왼쪽)을 범위 사각형으로 잘라 땅 고리를 만들고, 바다 = 사각형 - 땅. map.js water 맨 앞과 nat.sea
  4. 모래언덕·해변(natural=sand|beach) -> map.js nat.beach (build_nature.py가 땅을 모래색으로 칠함)
게임 범위(경도·위도): 177.49,-18.185 ~ 177.56,-18.135 (시가토카 읍내~강 하구 모래언덕~코로토고). 바다는 둘레 2km 더
지도 출처: © OpenStreetMap contributors (ODbL)
"""
import json,math,sys,os,subprocess
import numpy as np
RAW,OUT=sys.argv[1:3]
BOX=(177.49,-18.185,177.56,-18.135);ORIGIN=(177.5080,-18.1420);MARGIN=2000   # 원점: 시가토카 읍내(강 다리 서쪽)
here=os.path.dirname(os.path.abspath(__file__))
subprocess.run([sys.executable,os.path.join(here,'..','city','build_osm_city.py'),RAW,OUT,'--box',','.join(map(str,BOX)),'--origin',','.join(map(str,ORIGIN)),
                '--names','name:en,name','--no-tiles','--max-levels','2','--title','피지 시가토카·코럴 코스트','--city-js','Fiji'],check=True)
js=open(OUT+'/map.js').read();head,body=js.split('window.CITY_MAP=',1);D=json.loads(body.rstrip().rstrip(';'))
# ---------- 길 폭·길 위 건물 ----------
WMAX={0:80,1:70,3:55}   # e[2]는 폭×10, e[5]는 종류(0 큰길 1 중간 3 골목)
for e in D['edges']: e[2]=min(e[2],WMAX.get(e[5],60))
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
bx0,bz0=P(BOX[0],BOX[3]);bx1,bz1=P(BOX[2],BOX[1])
X0,Z0,X1,Z1=bx0-MARGIN,bz0-MARGIN,bx1+MARGIN,bz1+MARGIN
els=json.load(open(RAW))['elements']
# ---------- 바다 (tools/lofoten/build_lofoten.py와 같은 방법) ----------
coast=[[ (P(g['lon'],g['lat'])[0],-P(g['lon'],g['lat'])[1]) for g in e['geometry']] for e in els if e['type']=='way' and e.get('tags',{}).get('natural')=='coastline']
def key(p): return (round(p[0],2),round(p[1],2))
chains=[c[:] for c in coast];merged=True
while merged:
    merged=False;st={key(c[0]):i for i,c in enumerate(chains)}
    for i,c in enumerate(chains):
        j=st.get(key(c[-1]))
        if j is not None and j!=i: chains[i]=c+chains[j][1:];chains.pop(j);merged=True;break
YB0,YB1=-Z1,-Z0
def inside(p): return X0<=p[0]<=X1 and YB0<=p[1]<=YB1
def cross(a,b):
    out=[]
    for k,v in ((0,X0),(0,X1),(1,YB0),(1,YB1)):
        d=b[k]-a[k]
        if d==0: continue
        t=(v-a[k])/d
        if 0<t<=1:
            q=(a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t)
            if X0-1e-6<=q[0]<=X1+1e-6 and YB0-1e-6<=q[1]<=YB1+1e-6: out.append((t,q))
    return sorted(out)
def perim(q):
    x,y=q;W,H=X1-X0,YB1-YB0
    if abs(y-YB0)<1e-3: return (x-X0)/W
    if abs(x-X1)<1e-3: return 1+(y-YB0)/H
    if abs(y-YB1)<1e-3: return 2+(X1-x)/W
    return 3+(YB1-y)/H
CORNER=[(X1,YB0),(X1,YB1),(X0,YB1),(X0,YB0)]
rings=[];pieces=[];bad=0
for c in chains:
    closed=key(c[0])==key(c[-1])
    if closed and all(inside(p) for p in c): rings.append(c[:-1]);continue
    cur=[c[0]] if inside(c[0]) else None;started_in=cur is not None
    for a,b in zip(c,c[1:]):
        for t,q in cross(a,b):
            if cur is None: cur=[q];started_in=False
            else:
                cur.append(q)
                if not started_in: pieces.append(cur)
                else: bad+=1
                cur=None
        if cur is not None and inside(b): cur.append(b)
    if cur is not None: bad+=1
for pc in pieces: a_,b_=perim(pc[0]),perim(pc[-1]);pc.insert(0,a_);pc.insert(1,b_)
left=list(range(len(pieces)))
while left:
    i=left.pop(0);ring=list(pieces[i][2:]);start_in=pieces[i][0];out=pieces[i][1]
    for _ in range(len(pieces)+2):
        cands=[(((pieces[j][0]-out)%4),j) for j in left]+[(((start_in-out)%4),i)]
        dist,j=min(cands)
        cs=sorted([((cp-out)%4,CORNER[cp-1]) for cp in (1,2,3,4) if 0<(cp-out)%4<dist])
        ring+=[q for _,q in cs]
        if j==i: break
        left.remove(j);ring+=pieces[j][2:];out=pieces[j][1]
    rings.append(ring)
def area(r): return sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(r,r[1:]+r[:1]))/2
def simplify(r,tol=3.0):
    if len(r)<8: return r
    pts=np.array(r);keep=np.zeros(len(pts),bool);keep[0]=keep[-1]=True;st=[(0,len(pts)-1)]
    while st:
        a,b=st.pop()
        if b<=a+1: continue
        A,B=pts[a],pts[b];d=B-A;L=np.hypot(*d) or 1e-9
        v=pts[a+1:b]-A;dd=np.abs(d[0]*v[:,1]-d[1]*v[:,0])/L;k=int(np.argmax(dd))
        if dd[k]>tol: m=a+1+k;keep[m]=True;st+=[(a,m),(m,b)]
    return [tuple(p) for p in pts[keep]]
land=[r for r in (simplify(r) for r in rings) if len(r)>=3 and area(r)>30]
print('해안선 조각',len(coast),'이음',len(chains),'둘레 조각',len(pieces),'못 이은 끝',bad,'| 땅 고리',len(land))
g10=lambda x,y:[round(x*10),round(-y*10)]
E=60
sea=[[v for p in [(X0-E,YB0-E),(X1+E,YB0-E),(X1+E,YB1+E),(X0-E,YB1+E)] for v in g10(*p)]]+[[v for p in r for v in g10(*p)] for r in land]
D['water']=[sea]+D['water']
# ---------- 모래언덕·해변 ----------
def ring_of(e):
    if e['type']=='way': return [[P(g['lon'],g['lat']) for g in e['geometry']]]
    return [[P(g['lon'],g['lat']) for g in m['geometry']] for m in e.get('members',[]) if m.get('role')=='outer' and m.get('geometry')]
beach=[]
for e in els:
    if e.get('tags',{}).get('natural') not in('sand','beach'): continue
    for r in ring_of(e):
        if len(r)<4 or not any(X0<=x<=X1 and Z0<=z<=Z1 for x,z in r): continue
        r=[(x,-z) for x,z in r];r=simplify(r[:-1] if key(r[0])==key(r[-1]) else r,2.0)
        beach.append([v for p in r for v in g10(*p)])
nat=D.get('nat') or {};nat['beach']=beach;D['nat']=nat
print('모래·해변',len(beach))
open(OUT+'/map.js','w').write(head.replace('*/','바다·모래: tools/fiji/build_fiji.py */',1)+'window.CITY_MAP='+json.dumps(D,separators=(',',':'),ensure_ascii=False)+';\n')
print('map.js KB',os.path.getsize(OUT+'/map.js')//1024)
