"""아무 도시나 OSM 자료 -> 게임 지도(공통 도구). 서울 build_osm_map.py와 파리 칸 파일 꼴을 합친 것
사용:
  python3 tools/city/build_osm_city.py 받은파일.json cities/<id> --box 서,남,동,북 [--origin 경도,위도] [--no-tiles]
        [--names name:en,name] [--title "설명"] [--city-js 이름]
- 받은파일.json은 tools/city/fetch_osm.sh로 받는다(받는 범위는 게임 범위보다 200m쯤 넓게)
- 만드는 것: cities/<id>/map.js(window.CITY_MAP), 그리고 칸 모드(기본)면 cities/<id>/tiles/t_i_j.json(500m 칸: 건물·녹지)
  칸 모드는 파리처럼 가까운 칸만 그때그때 지어서 넓은 도시도 빨리 열린다. --no-tiles면 서울·맨해튼처럼 건물까지 map.js 한 파일
- 좌표 0.1m 정수, x 동쪽, z 남쪽(북쪽이 -z), 돌리지 않음. 원점은 --origin(없으면 범위 한가운데)
- 게임 범위 --box(경위도 사각형). 밖으로 나가는 차도는 경계에서 30m만 남겨 바리케이드 자리로(drive=0)
- 거리 이름: --names에 적은 OSM 태그를 차례로 본다(기본 name:en,name). 게임 글자는 영어라 영어가 아닌 도시는 name:en만 쓰는 게 낫다
- 건물 높이: height > building:levels×3.3+1 > 짐작(넓이·종류로). 짐작한 수를 마지막에 알려 준다
- 건물 종류 번호(칸 파일): 1 교회·성당, 2 기념물, 0 그 밖
- 자갈길: 차도의 OSM surface가 gravel·unpaved·dirt·compacted 등이면 map.js gravel(엔진이 자갈 무늬·미끄러짐·먼지)
- 물: natural=water(호수·강 넓이, relation 포함) -> map.js water [바깥, 구멍...]
- --city-js 이름: cities/<id>/city.js가 없으면 시작용 city.js를 만든다(id, 이름, 경위도, 출처). 모양·명소는 손으로 채운다
지도 출처 표시: © OpenStreetMap contributors (ODbL)
"""
import json,math,sys,os,hashlib,argparse,collections,glob
ap=argparse.ArgumentParser()
ap.add_argument('raw');ap.add_argument('out')
ap.add_argument('--box',required=True,help='서,남,동,북 (경도,위도,경도,위도)')
ap.add_argument('--origin',help='경도,위도 (기본: 범위 한가운데)')
ap.add_argument('--no-tiles',action='store_true')
ap.add_argument('--names',default='name:en,name')
ap.add_argument('--title',default='')
ap.add_argument('--city-js',dest='cityjs')
ap.add_argument('--cut',action='append',default=[],help='뺄 모서리 서,남,동,북 (여러 번 가능). 이 안의 차도는 경계 밖처럼 바리케이드로')
ap.add_argument('--max-levels',type=int,default=0,help='짐작한 건물 높이를 1~N층으로 (작은 마을)')
A=ap.parse_args()
W,S,E,N=map(float,A.box.split(','))
lon0,lat0=map(float,A.origin.split(',')) if A.origin else ((W+E)/2,(S+N)/2)
kx=111320*math.cos(math.radians(lat0)); ky=110574
def P(lon,lat): return (round((lon-lon0)*kx*10), round(-(lat-lat0)*ky*10))
BX0,BZ0=P(W,N); BX1,BZ1=P(E,S)
CUTS=[]
for c in A.cut:
    cw,cs,ce,cn=map(float,c.split(','));(a,b),(c2,d)=P(cw,cn),P(ce,cs);CUTS.append((a,b,c2,d))
inbox=lambda p: BX0<=p[0]<=BX1 and BZ0<=p[1]<=BZ1
inside=lambda p: inbox(p) and not any(a<p[0]<c and b<p[1]<d for a,b,c,d in CUTS)
near=lambda p,m: BX0-m<=p[0]<=BX1+m and BZ0-m<=p[1]<=BZ1+m
NAMETAGS=A.names.split(',')
els=json.load(open(A.raw))['elements']
names=[];NI={}
def name_id(n):
    n=n or ''
    if n not in NI: NI[n]=len(names); names.append(n)
    return NI[n]
name_id('')
def nm_of(t):
    for k in NAMETAGS:
        if t.get(k): return t[k]
    return ''
# ---------- 차도 ----------
# 차도 종류: (cls, 한 방향 폭 m, 양방향 폭 m). cls 0 큰길, 1 중간, 3 골목
ROAD={'motorway':(0,11,22),'trunk':(0,11,20),'primary':(0,10,16),'secondary':(1,8,13),'tertiary':(1,7,11),
      'motorway_link':(1,7,8),'trunk_link':(1,7,8),'primary_link':(1,7,8),'secondary_link':(1,6.5,8),'tertiary_link':(1,6.5,8),
      'residential':(3,6,7),'unclassified':(3,6,7),'living_street':(3,6,6.5),'service':(3,6,6.5)}
ways=[]
for e in els:
    if e['type']!='way': continue
    t=e.get('tags',{});hw=t.get('highway')
    if hw not in ROAD: continue
    if hw=='service' and (t.get('service') in('parking_aisle','driveway','drive-through') or not nm_of(t)): continue
    if t.get('access') in('private','no') or t.get('motor_vehicle')=='no' or t.get('tunnel') in('yes','building_passage') or t.get('area')=='yes': continue
    if t.get('layer','0').startswith('-'): continue
    ways.append(e)
use={}
for e in ways:
    for i,n in enumerate(e['nodes']): use[n]=use.get(n,0)+(2 if i in(0,len(e['nodes'])-1) else 1)
nodes=[];NK={}
def node(p):
    if p not in NK: NK[p]=len(nodes); nodes.append(p)
    return NK[p]
def clip(a,b):
    """a(안)->b(밖) 선분이 상자 경계를 지나는 점"""
    if CUTS:   # 뺀 모서리가 있으면 반 나누기로 경계 찾기
        lo,hi=0.0,1.0
        for _ in range(30):
            m=(lo+hi)/2
            if inside((a[0]+(b[0]-a[0])*m,a[1]+(b[1]-a[1])*m)): lo=m
            else: hi=m
        return (round(a[0]+(b[0]-a[0])*lo),round(a[1]+(b[1]-a[1])*lo))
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
GRAVEL_SURF={'gravel','fine_gravel','unpaved','dirt','compacted','ground','earth','pebblestone','sand'}
gravel=[];CURG=[False]   # 자갈길(엔진 NATURE_PLAN 8): [반폭(0.1m), x0,z0,x1,z1,...] -> map.js gravel
def add_edge(q,w,ow,nm,cls,drive):
    if drive and CURG[0] and len(q)>=2 and q[0]!=q[-1]: gravel.append([round(w*5)]+[v for p in q for v in p])
    if len(q)>=2 and q[0]!=q[-1]: edges.append([node(q[0]),node(q[-1]),round(w*10),int(ow),nm,cls,drive]+[v for p in q[1:-1] for v in p])
for e in ways:
    t=e['tags'];cls,w1,w2=ROAD[t['highway']];CURG[0]=t.get('surface') in GRAVEL_SURF
    ow=t.get('oneway') in('yes','-1','1') or (t['highway'].endswith('_link') or t['highway']=='motorway' or t.get('junction')=='roundabout') and t.get('oneway')!='no'
    pts=[P(g['lon'],g['lat']) for g in e['geometry']];ids=list(e['nodes'])
    if t.get('oneway')=='-1': pts=pts[::-1];ids=ids[::-1]
    try: lanes=int(t.get('lanes','0'))
    except ValueError: lanes=0
    w=w1 if ow else w2
    if lanes: w=max(lanes*3.3,6)
    w=min(w,24)
    nm=name_id(nm_of(t))
    segs=[];cur=[0]
    for i in range(1,len(pts)):
        cur.append(i)
        if i<len(pts)-1 and use.get(ids[i],0)>1: segs.append(cur);cur=[i]
    segs.append(cur)
    for sg in segs:
        q=[pts[i] for i in sg];dd=[q[0]]
        for p in q[1:]:
            if p!=dd[-1]: dd.append(p)
        q=dd
        if len(q)<2: continue
        ins=[inside(p) for p in q]
        if all(ins): add_edge(q,w,ow,nm,cls,1);continue
        if not any(ins): continue
        run=[q[0]];state=ins[0]
        for i in range(1,len(q)):
            if ins[i]==state: run.append(q[i]);continue
            c=clip(q[i-1],q[i]) if state else clip(q[i],q[i-1])
            run.append(c)
            if state: add_edge(run,w,ow,nm,cls,1)
            else:
                s=trim(run[::-1],300)[::-1];n0=len(edges);add_edge(s,w,0,nm,cls,0);stubs+=len(edges)-n0
            run=[c,q[i]];state=ins[i]
        if state: add_edge(run,w,ow,nm,cls,1)
        else:
            s=trim(run,300);n0=len(edges);add_edge(s,w,0,nm,cls,0);stubs+=len(edges)-n0
# ---------- 넓이(건물·녹지·물): way 하나, 또는 relation의 조각 이어 붙이기 ----------
def ring_of(geom):
    r=[P(g['lon'],g['lat']) for g in geom]
    if len(r)>1 and r[0]==r[-1]: r=r[:-1]
    rr=[r[0]] if r else []
    for q in r[1:]:
        if abs(q[0]-rr[-1][0])+abs(q[1]-rr[-1][1])>4: rr.append(q)
    return rr
def stitch(parts):
    """열린 조각들을 끝점끼리 이어 닫힌 고리들로"""
    parts=[list(p) for p in parts if len(p)>=2];out=[]
    while parts:
        cur=parts.pop(0)
        while cur[0]!=cur[-1]:
            for i,p in enumerate(parts):
                if p[0]==cur[-1]: cur+=p[1:];break
                if p[-1]==cur[-1]: cur+=p[::-1][1:];break
                if p[-1]==cur[0]: cur=p+cur[1:];break
                if p[0]==cur[0]: cur=p[::-1]+cur[1:];break
            else: break
            parts.pop(i)
        if cur[0]==cur[-1] and len(cur)>=4: out.append(cur)
    return out
def areas(e):
    """[(바깥 고리, [구멍 고리...])] (점은 0.1m 정수, 마지막 점 반복 없음)"""
    if e['type']=='way':
        if 'geometry' not in e: return []
        r=ring_of(e['geometry']);return [(r,[])] if len(r)>=3 else []
    if e['type']!='relation': return []
    m=e.get('members',[])
    def rings(role):
        raw=stitch([[(g['lon'],g['lat']) for g in x['geometry']] for x in m if x.get('type')=='way' and x.get('role','outer')==role and x.get('geometry')])
        return [r for r in (ring_of([{'lon':a,'lat':b} for a,b in q]) for q in raw) if len(r)>=3]
    outs=rings('outer');ins=rings('inner')
    def pin(p,r):
        c=False
        for a,b in zip(r,r[1:]+r[:1]):
            if (a[1]>p[1])!=(b[1]>p[1]) and p[0]<a[0]+(p[1]-a[1])*(b[0]-a[0])/(b[1]-a[1]): c=not c
        return c
    return [(o,[h for h in ins if pin(h[0],o)]) for o in outs]
def area(r): return abs(sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(r,r[1:]+r[:1])))/200   # m2
def cen(r): return (sum(q[0] for q in r)/len(r),sum(q[1] for q in r)/len(r))
flat=lambda r:[v for q in r for v in q]
def rnd(i,k=0): return int(hashlib.md5(f'{i}:{k}'.encode()).hexdigest()[:8],16)/0xffffffff
# 건물
bld=[];guess=0;known=0
for e in els:
    t=e.get('tags',{})
    if 'building' not in t: continue
    if t['building'] in('roof','construction','no','ruins') or t.get('location')=='underground' or t.get('layer','0').startswith('-'): continue
    for r,_ in areas(e):
        c=cen(r)
        if not near(c,1500): continue
        a=area(r);h=None
        try: h=float(t['height'].replace('m','').strip())
        except Exception: pass
        if not h:
            try: h=float(t['building:levels'])*3.3+1
            except Exception: pass
        if h: known+=1
        else:
            guess+=1;b=t['building'];x=rnd(e['id'])
            if b=='apartments': h=(6+x*10)*3
            elif b in('house','detached','semidetached_house','bungalow'): h=(2+x)*3.1
            elif b in('garage','garages','shed','kiosk','hut'): h=3
            elif a<120: h=(2+round(x*2))*3.2
            elif a<300: h=(3+round(x*3))*3.3
            elif a<900: h=(4+round(x*4))*3.4
            else: h=(5+round(x*5))*3.6
            if A.max_levels: h=min(h,(1+round(x*(A.max_levels-1)))*3.2+0.6)   # 작은 마을: 짐작 높이를 1~N층으로(엘 찰텐 2층)
        if a<12 and h<5: continue
        code=1 if t['building'] in('church','cathedral','chapel') or t.get('amenity')=='place_of_worship' and t.get('religion')=='christian' else 2 if t.get('historic') in('monument','memorial') else 0
        bld.append((c,round(h*10),code,r))
# 녹지, 물
veg=[];water=[]
for e in els:
    t=e.get('tags',{})
    isw=t.get('natural')=='water' or t.get('waterway')=='riverbank'
    isv=not isw and (t.get('leisure') in('park','garden') or t.get('landuse') in('grass','forest','recreation_ground','village_green','meadow') or t.get('natural')=='wood')
    if not(isw or isv) or 'building' in t: continue
    for r,holes in areas(e):
        if not any(near(q,600) for q in r): continue
        if isw: water.append([flat(r)]+[flat(h) for h in holes])
        else: veg.append((cen(r),flat(r)))
# ---------- 쓰기 ----------
os.makedirs(A.out,exist_ok=True)
D={'origin':[lon0,lat0],'rot':0,'box':[BX0,BZ0,BX1,BZ1],'curb':[BX0-60,BZ0-60,BX1+60,BZ1+60],'cut':[list(c) for c in CUTS],'names':names,
   'nodes':flat(nodes),'edges':edges,'plaza':[],'park':[],'bld':[],'water':water,'gravel':gravel}
T=5000
if A.no_tiles:
    D['bld']=[[h]+flat(r) for c,h,code,r in bld]
else:
    tiles=collections.defaultdict(lambda:{'b':[],'v':[]})
    key=lambda p:(math.floor(p[0]/T),math.floor(p[1]/T))
    for c,h,code,r in bld: tiles[key(c)]['b'].append([h,code]+flat(r))
    for c,r in veg: tiles[key(c)]['v'].append(r)
    os.makedirs(A.out+'/tiles',exist_ok=True)
    for fn in glob.glob(A.out+'/tiles/t_*.json'): os.remove(fn)
    idx={}
    for (i,j),t in tiles.items():
        open(f'{A.out}/tiles/t_{i}_{j}.json','w').write(json.dumps(t,separators=(',',':')));idx[f'{i},{j}']=len(t['b'])
    D['tile']=T;D['tiles']=idx
cid=os.path.basename(os.path.normpath(A.out))
js=f'/* {A.title or cid} 실제 지도. 출처: © OpenStreetMap contributors (ODbL). 좌표 단위 0.1m, 북쪽이 -z, 원점 경위도 {lon0},{lat0}. tools/city/build_osm_city.py로 만듦'+('' if A.no_tiles else '. 건물·녹지는 tiles/ 칸 파일')+' */\nwindow.CITY_MAP='+json.dumps(D,separators=(',',':'),ensure_ascii=False)+';\n'
open(A.out+'/map.js','w').write(js)
if A.cityjs and not os.path.exists(A.out+'/city.js'):
    NM=A.cityjs
    open(A.out+'/city.js','w').write(f'''/* 도시 설정: {NM} (tools/city/build_osm_city.py가 만든 시작판). 맨해튼과 같은 꼴(cities/manhattan/city.js 설명 참고)
   지도는 같은 폴더의 map.js. 게임에 보이는 글자는 모두 영어. index.html CITY-LOAD 목록에 한 줄 넣으면 ?city={cid}로 열린다 */
window.CITY={{
  id:'{cid}',
  name:'{NM}',
  label:'{NM.upper()}',
  area:'{NM}',
  tz:'UTC',                       // 바꾸기: 예) 'Asia/Tokyo'
  clock:'{NM.upper()}',
  lat:{lat0:.5f},lon:{lon0:.5f},
  features:{{plaza:false,park:false,landmarks:true}},
  bestKey:'{cid}-best',resumeKey:'{cid}-resume',
  goal:20000,
  blurb:'Real streets of {NM}.',
  credit:'Map data: © OpenStreetMap contributors (ODbL)',
  billboards:['{NM.upper()}','LIVE','CAFE','24H','TAXI'],
  places:['the old town','a corner cafe','the station','the market'],
  style:{{}},
  start:{{lon:{lon0:.5f},lat:{lat0:.5f}}},
  titleCam:[{lon0:.5f},{lat0:.5f}],
  landmarks:[]
}};
''')
de=[e for e in edges if e[6]]
print('범위 m',(BX1-BX0)/10,(BZ1-BZ0)/10,'| 갈림길',len(nodes),'길',len(edges),'차도',len(de),'바리케이드',stubs,'| 이름',len(names),
      '자갈길',len(gravel),'| 건물',len(bld),'(높이 앎',known,'짐작',guess,') 녹지',len(veg),'물',len(water),
      '| 칸' if not A.no_tiles else '',len(D.get('tiles',{})) if not A.no_tiles else '','| map.js KB',len(js)//1024)
