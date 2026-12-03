"""아이슬란드 비크 OSM -> 게임 지도 cities/vik/map.js (서울 tools/seoul/build_osm_map.py를 고친 것)
사용: python3 tools/vik/build_osm_map.py 받은파일.json cities/vik   (받기: bash tools/vik/fetch_osm.sh 받은파일.json)
- 좌표 0.1m 정수, x 동쪽, z 남쪽(북쪽이 -z), 돌리지 않음. 원점은 비크 마을 중심(OSM place=village)
- 게임 범위는 아래 BOX. 밖으로 나가는 차도는 경계에서 30m만 남겨 바리케이드 자리로(drive=0)
- 거리 이름: name:en이 없어서 OSM name(아이슬란드어 그대로. ð·þ·á 등은 표지판·미니맵에 그대로 나온다)
- 건물 높이: height > building:levels×3.2 > 짐작(작은 마을이라 집 1~2층, 큰 창고·호텔 2~3층)
- 자연(엔진은 모르고 cities/vik/extras.js가 쓴다): nat.sea 바다(해안선 남쪽), nat.beach 검은 모래, nat.stack 바다 위 바위(islet),
  nat.green 풀밭·숲·농지, nat.rock 맨 바위·자갈 비탈, nat.cliff 절벽 선, nat.river 시내 선
"""
import json,math,sys,os,hashlib
RAW,OUT=sys.argv[1],sys.argv[2]
lon0,lat0=-19.00547,63.41882          # 비크 마을 중심
W,S,E,N=-19.063,63.3975,-18.958,63.4565   # 게임 범위 약 5.2km x 6.5km (마을, 1번 순환도로, 215번 도로와 레이니스퍄라 해변, 바다 위 기둥 바위)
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
ROAD={'trunk':(0,8,8),'primary':(0,10,16),'secondary':(1,8,13),'tertiary':(1,7,11),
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
    nm=name_id(t.get('name:en',t.get('name','')))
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
# 큰 길 그물에 이어지지 않은 짧은 조각은 달리는 길에서 뺀다(차가 갇히지 않게)
par={}
def fd(a):
    while par.get(a,a)!=a: a=par[a]
    return a
for e in edges:
    if e[6]: par[fd(e[0])]=fd(e[1])
cnt={}
for e in edges:
    if e[6]: r=fd(e[0]);cnt[r]=cnt.get(r,0)+1
if cnt:
    big=max(cnt,key=cnt.get)
    for e in edges:
        if e[6] and fd(e[0])!=big: e[6]=0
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
        if a<40: h=3+x
        elif a<200: h=(1+round(x))*3.2+1.5
        elif a<900: h=(1+round(x*1.4))*3.4+1.5
        else: h=(2+round(x))*3.6+1
    if a<8: continue
    bld.append([round(h*10)]+[v for q in rr for v in q])
# ---------- 자연 ----------
def ring(g): return [P(q['lon'],q['lat']) for q in g]
def flat(r): return [v for q in r for v in q]
def simp(r,tol=15):   # 1.5m 안쪽 점 줄이기
    o=[r[0]]
    for q in r[1:]:
        if abs(q[0]-o[-1][0])+abs(q[1]-o[-1][1])>tol: o.append(q)
    return o
EXT=(BX0-8000,BZ0-8000,BX1+8000,BZ1+8000)
nearbox=lambda r: any(EXT[0]<=q[0]<=EXT[2] and EXT[1]<=q[1]<=EXT[3] for q in r)
coast=[];nat={'beach':[],'stack':[],'green':[],'rock':[],'cliff':[],'river':[]}
def polys(e):
    if e['type']=='way' and 'geometry' in e: return [ring(e['geometry'])]
    if e['type']=='relation': return [ring(m['geometry']) for m in e.get('members',[]) if m.get('role')=='outer' and 'geometry' in m]
    return []
for e in els:
    t=e.get('tags',{});n=t.get('natural');lu=t.get('landuse');ww=t.get('waterway')
    if n=='coastline' and e['type']=='way':
        r=ring(e['geometry'])
        if e['nodes'][0]==e['nodes'][-1] and len(r)>2:   # 닫힌 해안선 = 바다 위 바위(islet)
            if nearbox(r): nat['stack'].append(flat(simp(r[:-1],8)))
        else: coast.append((e['nodes'][0],e['nodes'][-1],r))
        continue
    kind='beach' if n in('beach','sand') else 'green' if n in('wood','grassland','scrub','heath','wetland') or lu in('grass','farmland','meadow','forest','cemetery','farmyard') else 'rock' if n in('bare_rock','scree','shingle') else None
    if kind:
        for r in polys(e):
            if len(r)>3 and nearbox(r): nat[kind].append(flat(simp(r[:-1] if r[0]==r[-1] else r)))
    elif n=='cliff' or ww in('river','stream'):
        r=ring(e['geometry']) if 'geometry' in e else []
        if len(r)>1 and nearbox(r): nat['cliff' if n=='cliff' else 'river'].append(flat(simp(r,20)))
# 해안선 잇기(OSM 해안선은 땅이 왼쪽. 여기선 서→동으로 흐르고 바다가 남쪽)
segs={a:(b,r) for a,b,r in coast};ends={b for a,b,r in coast}
chains=[]
for a in [a for a in segs if a not in ends]:
    pts=[];cur=a
    while cur in segs:
        b,r=segs.pop(cur);pts+=r if not pts else r[1:];cur=b
    chains.append(pts)
chains.sort(key=len,reverse=True)
sea=[]
if chains:
    c=[q for q in chains[0] if EXT[0]<=q[0]<=EXT[2] and EXT[1]-20000<=q[1]<=EXT[3]]
    c=simp(c,20)
    # 해안선 양 끝을 범위 바깥까지 늘리고, 남쪽 끝 모서리로 닫는다
    sea=[(EXT[0],c[0][1])]+c+[(EXT[2],c[-1][1]),(EXT[2],EXT[3]+200000),(EXT[0],EXT[3]+200000)]   # 남쪽으로 20km(수평선까지)
    sea=flat(sea)
print('coast chains',[len(c) for c in chains],'sea pts',len(sea)//2,{k:len(v) for k,v in nat.items()})
nat['sea']=sea
D={'origin':[lon0,lat0],'rot':0,'box':[BX0,BZ0,BX1,BZ1],'curb':[BX0-60,BZ0-60,BX1+60,BZ1+60],'names':names,
   'nodes':[v for q in nodes for v in q],'edges':edges,'plaza':[],'park':[],'bld':bld,'nat':nat,'water':[sea] if sea else []}   # 바다를 엔진 물에도 넣는다(미니맵, 걸어서 못 들어감)
os.makedirs(OUT,exist_ok=True)
js='/* 아이슬란드 비크 실제 지도. 출처: © OpenStreetMap contributors (ODbL). 좌표 단위 0.1m, 북쪽이 -z, 원점 비크 마을 중심. tools/vik/build_osm_map.py로 만듦 */\nwindow.CITY_MAP='+json.dumps(D,separators=(',',':'),ensure_ascii=False)+';\n'
open(OUT+'/map.js','w').write(js)
de=[e for e in edges if e[6]]
print('box m',(BX1-BX0)/10,(BZ1-BZ0)/10,'nodes',len(nodes),'edges',len(edges),'drive',len(de),'stubs',stubs,'names',len(names),'bld',len(bld),'height known',known,'guessed',guess,'map.js KB',len(js)//1024)
