"""서울 강남역 주변 OSM -> 게임 지도 cities/seoul/map.js (맨해튼과 같은 꼴: 칸 파일 없이 건물까지 한 파일)
사용: python3 tools/seoul/build_osm_map.py 받은파일.json cities/seoul
- 좌표 0.1m 정수, x 동쪽, z 남쪽(북쪽이 -z), 돌리지 않음. 원점은 강남역 사거리
- 게임 범위는 아래 BOX(경위도 사각형). 밖으로 나가는 차도는 경계에서 30m만 남겨 바리케이드 자리로(drive=0)
- 거리 이름은 OSM name:en(게임 글자는 영어). 없으면 이름 없음
- 건물 높이: height > building:levels×3.3 > 짐작(아파트 15층 안팎, 그 밖은 넓이로 2~12층). 짐작한 건물 수를 마지막에 알려 준다
"""
import json,math,sys,os,hashlib
RAW,OUT=sys.argv[1],sys.argv[2]
lon0,lat0=127.02760,37.49795          # 강남역 사거리
W,S,E,N=127.0205,37.4895,127.0375,37.5065   # 게임 범위 약 1.5km x 1.9km
kx=111320*math.cos(math.radians(lat0)); ky=110574
def P(lon,lat): return (round((lon-lon0)*kx*10), round(-(lat-lat0)*ky*10))
BX0,BZ0=P(W,N); BX1,BZ1=P(E,S)
inside=lambda p: BX0<=p[0]<=BX1 and BZ0<=p[1]<=BZ1
els=json.load(open(RAW))['elements']
names=[];NI={}
def name_id(n):
    n=n or ''
    if n not in NI: NI[n]=len(names); names.append(n)
    return NI[n]
name_id('')
# 차도 종류: (cls, 한 방향 폭 m, 양방향 폭 m)
ROAD={'trunk':(0,11,20),'primary':(0,10,16),'secondary':(1,8,13),'tertiary':(1,7,11),
      'trunk_link':(1,7,8),'primary_link':(1,7,8),'secondary_link':(1,6.5,8),'tertiary_link':(1,6.5,8),
      'residential':(3,6,7),'unclassified':(3,6,7),'living_street':(3,6,6.5),'service':(3,6,6.5)}
ways=[]
for e in els:
    t=e.get('tags',{});hw=t.get('highway')
    if hw not in ROAD: continue
    if hw=='service' and (t.get('service') in('parking_aisle','driveway','drive-through') or 'name:en' not in t): continue
    if t.get('access') in('private','no') or t.get('motor_vehicle')=='no' or t.get('tunnel') in('yes','building_passage') or t.get('area')=='yes': continue
    if t.get('layer','0').startswith('-'): continue
    ways.append(e)
# 갈림길: 두 길 이상이 쓰는 점, 길 끝
use={}
for e in ways:
    for i,n in enumerate(e['nodes']): use[n]=use.get(n,0)+(2 if i in(0,len(e['nodes'])-1) else 1)
nodes=[];NK={}
def node(p):
    if p not in NK: NK[p]=len(nodes); nodes.append(p)
    return NK[p]
def clip(a,b):
    """a(안)->b(밖) 선분이 상자 경계를 지나는 점"""
    t=1.0
    for k,lo,hi in((0,BX0,BX1),(1,BZ0,BZ1)):
        d=b[k]-a[k]
        if d>0 and b[k]>hi: t=min(t,(hi-a[k])/d)
        if d<0 and b[k]<lo: t=min(t,(lo-a[k])/d)
    return (round(a[0]+(b[0]-a[0])*t),round(a[1]+(b[1]-a[1])*t))
def trim(pts,L):
    o=[pts[0]];s=0
    for a,b in zip(pts,pts[1:]):
        d=math.hypot(b[0]-a[0],b[1]-a[1])
        if s+d>=L: t=(L-s)/d if d else 0; o.append((round(a[0]+(b[0]-a[0])*t),round(a[1]+(b[1]-a[1])*t))); return o
        o.append(b);s+=d
    return o
edges=[];stubs=0
for e in ways:
    t=e['tags'];cls,w1,w2=ROAD[t['highway']]
    ow=t.get('oneway') in('yes','-1','1') or t['highway'].endswith('_link') and t.get('oneway')!='no'
    pts=[P(g['lon'],g['lat']) for g in e['geometry']];ids=list(e['nodes'])
    if t.get('oneway')=='-1': pts=pts[::-1];ids=ids[::-1]
    try: lanes=int(t.get('lanes','0'))
    except ValueError: lanes=0
    w=w1 if ow else w2
    if lanes: w=max(lanes*3.3,6)
    w=min(w,24)
    nm=name_id(t.get('name:en',''))
    # 갈림길마다 자르기
    segs=[];cur=[0]
    for i in range(1,len(pts)):
        cur.append(i)
        if i<len(pts)-1 and use.get(ids[i],0)>1: segs.append(cur);cur=[i]
    segs.append(cur)
    for sg in segs:
        q=[pts[i] for i in sg]
        dd=[q[0]]
        for p in q[1:]:
            if p!=dd[-1]: dd.append(p)
        q=dd
        if len(q)<2: continue
        ins=[inside(p) for p in q]
        if all(ins):
            edges.append([node(q[0]),node(q[-1]),round(w*10),int(ow),nm,cls,1]+[v for p in q[1:-1] for v in p]);continue
        if not any(ins): continue
        # 상자를 넘는 조각: 안쪽 부분은 차도, 바깥 30m는 바리케이드 자리
        run=[q[0]];state=ins[0]
        for i in range(1,len(q)):
            if ins[i]==state: run.append(q[i]);continue
            c=clip(q[i-1],q[i]) if state else clip(q[i],q[i-1])
            run.append(c)
            if state and len(run)>=2 and run[0]!=run[-1]:
                edges.append([node(run[0]),node(run[-1]),round(w*10),int(ow),nm,cls,1]+[v for p in run[1:-1] for v in p])
            elif not state:
                s=trim(run[::-1],300)[::-1]
                if len(s)>=2 and s[0]!=s[-1]: edges.append([node(s[0]),node(s[-1]),round(w*10),0,nm,cls,0]+[v for p in s[1:-1] for v in p]);stubs+=1
            run=[c,q[i]];state=ins[i]
        if state and len(run)>=2 and run[0]!=run[-1]:
            edges.append([node(run[0]),node(run[-1]),round(w*10),int(ow),nm,cls,1]+[v for p in run[1:-1] for v in p])
        elif not state and len(run)>=2:
            s=trim(run,300)
            if len(s)>=2 and s[0]!=s[-1]: edges.append([node(s[0]),node(s[-1]),round(w*10),0,nm,cls,0]+[v for p in s[1:-1] for v in p]);stubs+=1
# 건물
def area(r):
    return abs(sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(r,r[1:]+r[:1])))/200   # m2 (0.1m 단위 -> /100, /2)
def rnd(i,k=0): return int(hashlib.md5(f'{i}:{k}'.encode()).hexdigest()[:8],16)/0xffffffff
bld=[];bcode=[];guess=0;known=0
# 건물 종류 번호(bcode, bld와 같은 순서): 1 아파트, 2 업무·상업(office·commercial·retail·hotel), 3 교회, 0 그 밖. cities/seoul/extras.js가 모양을 고를 때 쓴다
KIND={'apartments':1,'office':2,'commercial':2,'retail':2,'hotel':2,'church':3}
for e in els:
    t=e.get('tags',{})
    if 'building' not in t or 'geometry' not in t and 'geometry' not in e: continue
    if t['building'] in('roof','construction','no') or t.get('location')=='underground' or t.get('layer','0').startswith('-'): continue
    r=[P(g['lon'],g['lat']) for g in e['geometry']]
    if r[0]==r[-1]: r=r[:-1]
    rr=[r[0]]
    for q in r[1:]:
        if abs(q[0]-rr[-1][0])+abs(q[1]-rr[-1][1])>4: rr.append(q)
    if len(rr)<3: continue
    cx=sum(q[0] for q in rr)/len(rr);cz=sum(q[1] for q in rr)/len(rr)
    if not(BX0-1500<=cx<=BX1+1500 and BZ0-1500<=cz<=BZ1+1500): continue
    a=area(rr);h=None
    try: h=float(t['height'].replace('m','').strip())
    except Exception: pass
    if not h:
        try: h=float(t['building:levels'])*3.3+1
        except Exception: pass
    if h: known+=1
    else:
        guess+=1;b=t['building'];x=rnd(e['id'])
        if b=='apartments': h=(12+x*10)*2.9
        elif b in('house','detached'): h=(2+x)*3.1
        elif a<120: h=(2+round(x*2))*3.2
        elif a<300: h=(3+round(x*3))*3.3
        elif a<900: h=(5+round(x*4))*3.4
        else: h=(7+round(x*6))*3.6
    if a<12 and h<5: continue
    bld.append([round(h*10)]+[v for q in rr for v in q]);bcode.append(3 if t.get('amenity')=='place_of_worship' and t.get('religion')=='christian' else KIND.get(t['building'],0))
D={'origin':[lon0,lat0],'rot':0,'box':[BX0,BZ0,BX1,BZ1],'curb':[BX0-60,BZ0-60,BX1+60,BZ1+60],'names':names,
   'nodes':[v for q in nodes for v in q],'edges':edges,'plaza':[],'park':[],'bld':bld,'bcode':bcode}
os.makedirs(OUT,exist_ok=True)
js='/* 서울 강남역 주변 실제 지도. 출처: © OpenStreetMap contributors (ODbL). 좌표 단위 0.1m, 북쪽이 -z, 원점 강남역 사거리. tools/seoul/build_osm_map.py로 만듦 */\nwindow.CITY_MAP='+json.dumps(D,separators=(',',':'),ensure_ascii=False)+';\n'
open(OUT+'/map.js','w').write(js)
de=[e for e in edges if e[6]]
print('box m',(BX1-BX0)/10,(BZ1-BZ0)/10,'nodes',len(nodes),'edges',len(edges),'drive',len(de),'stubs',stubs,'names',len(names),'bld',len(bld),'height known',known,'guessed',guess,'map.js KB',len(js)//1024)
