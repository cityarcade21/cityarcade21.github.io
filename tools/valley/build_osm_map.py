"""모뉴먼트 밸리(US-163) OSM -> 게임 지도 cities/valley/map.js (서울 도구 tools/seoul/build_osm_map.py를 고쳐 씀)
사용: BOX=36.95,-110.22,37.12,-109.95 bash tools/seoul/fetch_osm.sh 받을파일.json
      python3 tools/valley/build_osm_map.py 받을파일.json cities/valley
- 서울과 다른 점: 이름은 name(영어 지명), 없으면 ref(US 163). 영화·사업체 이름이 붙은 길 이름은 지운다(AVOID)
  비포장(dirt·gravel·ground·unpaved) 차도는 map.js gravel(엔진 자갈길 표준 [반폭, x0,z0,...])로 담는다. 원점은 계곡 가운데
- 좌표 0.1m 정수, x 동쪽, z 남쪽(북쪽이 -z), 돌리지 않음. 원점은 강남역 사거리
- 게임 범위는 아래 BOX(경위도 사각형). 밖으로 나가는 차도는 경계에서 30m만 남겨 바리케이드 자리로(drive=0)
- 거리 이름은 OSM name:en(게임 글자는 영어). 없으면 이름 없음
- 건물 높이: height > building:levels×3.3 > 짐작(아파트 15층 안팎, 그 밖은 넓이로 2~12층). 짐작한 건물 수를 마지막에 알려 준다
"""
import json,math,sys,os,hashlib
RAW,OUT=sys.argv[1],sys.argv[2]
lon0,lat0=-110.1100,37.0300          # 지도 원점(계곡 가운데쯤)
W,S,E,N=-110.215,36.975,-109.975,37.110   # US-163(공원 갈림길~북동쪽 전망 지점), 공원 도로, 서쪽 휴게소(실제 주유소 자리)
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
AVOID=("Ford","Gump","Goulding","View Hotel")
ROAD={'trunk':(0,11,20),'primary':(0,10,16),'secondary':(1,8,13),'tertiary':(1,7,11),
      'trunk_link':(1,7,8),'primary_link':(1,7,8),'secondary_link':(1,6.5,8),'tertiary_link':(1,6.5,8),
      'residential':(3,6,7),'unclassified':(3,6,7),'living_street':(3,6,6.5),'service':(3,6,6.5)}
ways=[]
for e in els:
    t=e.get('tags',{});hw=t.get('highway')
    if hw not in ROAD: continue
    if hw=='service' and (t.get('service') in('parking_aisle','driveway','drive-through') or 'name' not in t): continue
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
edges=[];stubs=0;UNP=[];_cur={'u':False}
GRAV=[]   # 자갈길 표준(engine.md, map.js gravel): [반폭(0.1m), x0,z0,x1,z1,...]
class EL(list):
    def append(self,x):
        if _cur['u'] and x[6]:
            UNP.append(len(self));pts=[nodes[x[0]]]+[(x[k],x[k+1]) for k in range(7,len(x),2)]+[nodes[x[1]]]
            GRAV.append([round(x[2]/2)]+[v for q in pts for v in q])
        super().append(x)
edges=EL()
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
    nm0=t.get('name') or t.get('ref','')
    if any(a in nm0 for a in AVOID): nm0=''
    nm0={'17-Mile Drive':'Valley Drive','US 163':'US-163','Kayenta-Utah State Line Highway':'US-163','Monument Valley Tribal Park Road':'Tribal Park Road','Monument Valley Tribal Park Road (County Road 421)':'Tribal Park Road','Monument Valley Road':'Navajo Route 42','Good Sam Park':''}.get(nm0,nm0)
    nm=name_id(nm0);_cur['u']=t.get('surface') in('dirt','gravel','ground','unpaved','sand','compacted')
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
bld=[];guess=0;known=0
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
        h=(1+round(x))*3.2 if a<400 else 7+x*3   # 사막 마을: 1~2층, 큰 건물(학교·휴게소)도 낮게
    if a<12 and h<5: continue
    bld.append([round(h*10)]+[v for q in rr for v in q])
D={'origin':[lon0,lat0],'rot':0,'box':[BX0,BZ0,BX1,BZ1],'curb':[BX0-60,BZ0-60,BX1+60,BZ1+60],'names':names,
   'nodes':[v for q in nodes for v in q],'edges':edges,'plaza':[],'park':[],'bld':bld,'gravel':GRAV}
os.makedirs(OUT,exist_ok=True)
js='/* 모뉴먼트 밸리 US-163 실제 지도(시험판). 출처: © OpenStreetMap contributors (ODbL). 좌표 단위 0.1m, 북쪽이 -z, 원점 계곡 가운데(-110.11, 37.03). tools/valley/build_osm_map.py로 만듦 */\nwindow.CITY_MAP='+json.dumps(D,separators=(',',':'),ensure_ascii=False)+';\n'
open(OUT+'/map.js','w').write(js)
de=[e for e in edges if e[6]]
print('box m',(BX1-BX0)/10,(BZ1-BZ0)/10,'nodes',len(nodes),'edges',len(edges),'drive',len(de),'stubs',stubs,'names',len(names),'bld',len(bld),'unpaved',len(UNP),'height known',known,'guessed',guess,'map.js KB',len(js)//1024)
