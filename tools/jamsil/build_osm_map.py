"""잠실 석촌호수 주변 OSM -> 게임 지도 cities/jamsil/map.js (서울 도구 tools/seoul/build_osm_map.py를 고친 것, 2026-12-05)
사용: RIVER=호수파일.json python3 tools/jamsil/build_osm_map.py 받은파일.json cities/jamsil
- RIVER 파일: relation 9856886(석촌호수, out geom)과 걷는 길(footway·steps·path·cycleway, out geom)을 함께 받은 것
- 좌표 0.1m 정수, x 동쪽, z 남쪽. 원점은 석촌호수 가운데(송파대로가 동호·서호 사이를 지나는 곳)
- 게임 범위: 원점 기준 동서 -1000~1000m, 남북 -1000~900m 사각형
- 물: 석촌호수(동호·서호). 'walk': 호수 둘레 60m 안의 걷는 길 [종류(0 보행로·1 계단·2 자전거길), x,z,...]. extras.js가 산책로·난간·계단을 그린다
"""
import json,math,sys,os,hashlib
RAW,OUT=sys.argv[1],sys.argv[2]
lon0,lat0=127.10350,37.50950          # 석촌호수 가운데
kx=111320*math.cos(math.radians(lat0)); ky=110574
def P(lon,lat): return (round((lon-lon0)*kx*10), round(-(lat-lat0)*ky*10))
DPOLY_M=[[-1000,-1000],[1000,-1000],[1000,900],[-1000,900]]
POLY=[(x*10,-y*10) for x,y in DPOLY_M]
BX0=min(p[0] for p in POLY);BX1=max(p[0] for p in POLY);BZ0=min(p[1] for p in POLY);BZ1=max(p[1] for p in POLY)
def inside(p):
    x,z=p;c=False
    for (ax,az),(bx,bz) in zip(POLY,POLY[1:]+POLY[:1]):
        if (az>z)!=(bz>z) and x<ax+(z-az)*(bx-ax)/(bz-az): c=not c
    return c
BLD_NEAR=float(os.environ.get('BLD_NEAR','100'))   # 건물은 큰길(trunk·primary·secondary·tertiary)에서 이 거리(m) 안만. 0이면 거르지 않음
els=json.load(open(RAW))['elements']
# 관계로 된 건물(롯데월드타워 같은 큰 건물, BREL 파일: relation["building"] out geom): 바깥 고리를 이어 붙여 건물 하나로 넣는다
def _stitch(parts):
    parts=[list(p) for p in parts if len(p)>=2];out=[]
    while parts:
        cur=parts.pop(0)
        while cur[0]!=cur[-1]:
            for i,q in enumerate(parts):
                if q[0]==cur[-1]: cur+=q[1:];break
                if q[-1]==cur[-1]: cur+=q[::-1][1:];break
            else: break
            parts.pop(i)
        if cur[0]==cur[-1] and len(cur)>=4: out.append(cur)
    return out
if os.environ.get('BREL'):
    for e in json.load(open(os.environ['BREL']))['elements']:
        if e.get('type')!='relation': continue
        rings=_stitch([[(g['lon'],g['lat']) for g in m['geometry']] for m in e['members'] if m.get('type')=='way' and m.get('role') in('outer','outline','') and m.get('geometry')])
        def _a(r): return abs(sum(x0*z1-x1*z0 for (x0,z0),(x1,z1) in zip(r,r[1:])))
        rings=sorted(rings,key=_a)[-1:]   # 가장 큰 고리 하나(타워는 층마다 줄어드는 고리가 겹쳐 있음. 모양은 extras.js)
        for k,r in enumerate(rings):
            els.append({'type':'way','id':e['id']*10+k,'tags':e['tags'],'geometry':[{'lon':a,'lat':b} for a,b in r]})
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
def in_old(x,z): return True   # 잠실은 전부 거르지 않음   # 옛 지도(강남역 구역): 건물 거르기·램프 빼기를 하지 않는다(2026-12-04 사용자 선택)
EXPRESS={'강변북로','올림픽대로','경부고속도로','내부순환로'}   # 강변 고속도로·고가: 넓힌 곳에서는 뺀다(다리와 교차점 없이 겹치므로)
ways=[];dropped=0
for e in els:
    t=e.get('tags',{});hw=t.get('highway')
    if hw not in ROAD: continue
    if hw=='service' and (t.get('service') in('parking_aisle','driveway','drive-through') or 'name:en' not in t): continue
    if t.get('access') in('private','no') or t.get('motor_vehicle')=='no' or t.get('tunnel') in('yes','building_passage') or t.get('area')=='yes': continue
    if t.get('layer','0').startswith('-'): continue
    # 넓힌 곳(옛 지도 밖에만 있는 길): 램프(_link)와 강변 고속도로는 빼고, 다리는 곧게(2026-12-04 사용자 선택)
    if (hw.endswith('_link') or t.get('name') in EXPRESS or '고가' in t.get('name','')) and not any(in_old(*P(g['lon'],g['lat'])) for g in e['geometry']): dropped+=1;continue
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
    """a(안)->b(밖) 선분이 다각형 경계를 처음 지나는 점"""
    best=1.0
    for (px,pz),(qx,qz) in zip(POLY,POLY[1:]+POLY[:1]):
        rx,rz=b[0]-a[0],b[1]-a[1];sx,sz=qx-px,qz-pz;den=rx*sz-rz*sx
        if not den: continue
        t=((px-a[0])*sz-(pz-a[1])*sx)/den;u=((px-a[0])*rz-(pz-a[1])*rx)/den
        if 0<=t<=1 and 0<=u<=1: best=min(best,t)
    return (round(a[0]+(b[0]-a[0])*best),round(a[1]+(b[1]-a[1])*best))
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
def inside_r(p,r):
    c=False
    for a,b in zip(r,r[1:]+r[:1]):
        if (a[1]>p[1])!=(b[1]>p[1]) and p[0]<a[0]+(p[1]-a[1])*(b[0]-a[0])/(b[1]-a[1]): c=not c
    return c
def area(r):
    return abs(sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(r,r[1:]+r[:1])))/200   # m2 (0.1m 단위 -> /100, /2)
def rnd(i,k=0): return int(hashlib.md5(f'{i}:{k}'.encode()).hexdigest()[:8],16)/0xffffffff
# 큰길 선분 칸 나누기(100m 거르기용)
MAJ={'trunk','primary','secondary','tertiary'};G={};GS=1000
for e in ways:
    if e['tags']['highway'] not in MAJ: continue
    q=[P(g['lon'],g['lat']) for g in e['geometry']]
    for a,b in zip(q,q[1:]):
        for i in range(min(a[0],b[0])//GS,max(a[0],b[0])//GS+1):
            for j in range(min(a[1],b[1])//GS,max(a[1],b[1])//GS+1): G.setdefault((i,j),[]).append((a,b))
def near_major(x,z,R):
    R*=10;R2=R*R
    for i in range(int((x-R)//GS),int((x+R)//GS)+1):
        for j in range(int((z-R)//GS),int((z+R)//GS)+1):
            for a,b in G.get((i,j),()):
                dx,dz=b[0]-a[0],b[1]-a[1];L=dx*dx+dz*dz or 1;t=max(0,min(1,((x-a[0])*dx+(z-a[1])*dz)/L))
                if (a[0]+dx*t-x)**2+(a[1]+dz*t-z)**2<=R2: return True
    return False
bld=[];bcode=[];guess=0;known=0;far=0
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
    if not inside((cx,cz)): continue
    if BLD_NEAR and not in_old(cx,cz) and not near_major(cx,cz,BLD_NEAR): far+=1;continue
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
# 물(한강): RIVER 파일(rel natural=water, out geom)의 바깥 고리들을 이어 붙여 box(+300m)로 자른다(Sutherland-Hodgman, 사각형은 볼록이라 됨)
water=[]
RIVER=os.environ.get('RIVER')
if RIVER:
    def stitch(parts):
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
    M=3000;CB=(BX0-M,BZ0-M,BX1+M,BZ1+M)
    def cliprect(r):
        for k,c,keep in ((0,CB[0],1),(0,CB[2],-1),(1,CB[1],1),(1,CB[3],-1)):
            o=[]
            for a,b in zip(r,r[1:]+r[:1]):
                ia=(a[k]-c)*keep>=0;ib=(b[k]-c)*keep>=0
                if ia: o.append(a)
                if ia!=ib:
                    t=(c-a[k])/(b[k]-a[k]);o.append((round(a[0]+(b[0]-a[0])*t),round(a[1]+(b[1]-a[1])*t)))
            r=o
            if len(r)<3: return []
        return r
    def simp(r,tol=15):   # 1.5m보다 가까운 점은 뺀다
        if not r: return r
        o=[r[0]]
        for q in r[1:]:
            if abs(q[0]-o[-1][0])+abs(q[1]-o[-1][1])>tol: o.append(q)
        return o
    for e in json.load(open(RIVER))['elements']:
        if e.get('type')!='relation' or e.get('tags',{}).get('name')!='석촌호수': continue
        m=e.get('members',[])
        rings=lambda role:[simp(cliprect([P(a,b) for a,b in q[:-1]])) for q in stitch([[(g['lon'],g['lat']) for g in x['geometry']] for x in m if x.get('type')=='way' and x.get('role','outer')==role and x.get('geometry')])]
        outs=[r for r in rings('outer') if len(r)>=3];ins=[r for r in rings('inner') if len(r)>=3]
        for o in outs:
            water.append([[v for q in o for v in q]]+[[v for q in h for v in q] for h in ins if inside_r(h[0],o)])
# 램프를 빼서 떨어져 나간 작은 길 조각은 지운다(차가 갇히지 않게). 가장 큰 덩어리만 남김
UF=list(range(len(nodes)))
def uf(a):
    while UF[a]!=a: UF[a]=UF[UF[a]];a=UF[a]
    return a
for e in edges: UF[uf(e[0])]=uf(e[1])
import collections
BIG=collections.Counter(uf(e[0]) for e in edges if e[6]).most_common(1)[0][0]
n0=len(edges);edges=[e for e in edges if uf(e[0])==BIG]
used=sorted({e[k] for e in edges for k in (0,1)});RM={o:i for i,o in enumerate(used)};nodes=[nodes[o] for o in used]
for e in edges: e[0]=RM[e[0]];e[1]=RM[e[1]]
print('cut islands edges',n0-len(edges))
# 다리 자리는 물을 띠 모양으로 잘라 낸다(물이 길 위를 덮지 않게, 2026-12-04). 다리 길 점들의 방향·폭으로 띠를 정하고,
# 물 다각형을 띠 왼쪽 반평면·오른쪽 반평면으로 각각 잘라 두 조각으로 나눈다(강을 한 번만 가로지르는 곧은 다리라 됨)
def halfclip(r,nx,nz,c):   # n·p >= c 인 쪽만
    o=[]
    for a,b in zip(r,r[1:]+r[:1]):
        da=a[0]*nx+a[1]*nz-c;db=b[0]*nx+b[1]*nz-c
        if da>=0: o.append(a)
        if (da>=0)!=(db>=0): t=da/(da-db);o.append((round(a[0]+(b[0]-a[0])*t),round(a[1]+(b[1]-a[1])*t)))
    return o if len(o)>=3 else []
bridges=[];cutinfo=[]   # 잠실은 진짜 다리가 아니라 땅 밑 물길이라 난간 정보(bridges)는 내보내지 않는다
HOLES0=[h for w in water for h in w[1:]]
if water:
    WR=[[(w[0][i],w[0][i+1]) for i in range(0,len(w[0]),2)] for w in water]
    groups={}
    for e in edges:
        if not e[6]: continue
        pts=[nodes[e[0]]]+[(e[7+i],e[8+i]) for i in range(0,len(e)-7,2)]+[nodes[e[1]]]
        dense=[]
        for u,v in zip(pts,pts[1:]):
            n=max(1,int(math.hypot(v[0]-u[0],v[1]-u[1])//20))
            dense+=[(u[0]+(v[0]-u[0])*k/n,u[1]+(v[1]-u[1])*k/n) for k in range(n)]
        wet=[q for q in dense+[pts[-1]] if any(inside_r(q,r) for r in WR)]   # 2m마다 찍어 본다(잠실: 꼭짓점이 물 밖인 짧은 물길)
        if wet: groups.setdefault({'Dongho Bridge':'Dongho-ro','Nonhyeon-ro':'Dongho-ro'}.get(names[e[4]],names[e[4]]),[]).append((wet,e[2]))
    for nm,G in groups.items():
        P2=[q for wet,_ in G for q in wet];hw=max(w for _,w in G)/2
        if len(P2)<2: continue
        mx=sum(q[0] for q in P2)/len(P2);mz=sum(q[1] for q in P2)/len(P2)   # 주성분 방향 = 다리 방향
        sxx=sum((q[0]-mx)**2 for q in P2);szz=sum((q[1]-mz)**2 for q in P2);sxz=sum((q[0]-mx)*(q[1]-mz) for q in P2)
        th=0.5*math.atan2(2*sxz,sxx-szz);nx,nz=-math.sin(th),math.cos(th)
        d=[q[0]*nx+q[1]*nz for q in P2];c0=min(d)-hw-45;c1=max(d)+hw+45   # 길 가장자리 + 보도 4.5m
        # 다리 정보(extras.js가 난간·가운데 분리대를 세운다): 방향(tx,tz), 가로 위치 c0·c1(난간), 가운데 cm(분리대, 없으면 null), 세로 범위 s0~s1(물 위 + 양쪽 15m). 단위 0.1m
        tx,tz=nz,-nx;sv=[q[0]*tx+q[1]*tz for q in P2];ds=sorted(set(round(v) for v in d));gap=max(((b-a,(a+b)/2) for a,b in zip(ds,ds[1:])),default=(0,0))
        cutinfo.append([round(tx,4),round(tz,4),round(c0+20),round(c1-20),round(gap[1]) if gap[0]>60 else None,round(min(sv)-150),round(max(sv)+150)])
        new=[]
        for w in WR: new+= [r for r in (halfclip(w,nx,nz,c1),halfclip(w,-nx,-nz,-c0)) if r]
        WR=new;print('water cut',nm,'width m',round((c1-c0)/10,1))
    if cutinfo:   # 자른 조각마다 그 안에 든 섬 고리를 다시 붙인다
        water=[[[v for q in r for v in q]]+[h for h in HOLES0 if inside_r((h[0],h[1]),r)] for r in WR]
# 물 위 건물은 뺀다
if water:
    WH=[[[(r[i],r[i+1]) for i in range(0,len(r),2)] for r in w] for w in water]   # 섬(안쪽 고리) 위 건물은 남긴다
    wet=lambda p:any(inside_r(p,w[0]) and not any(inside_r(p,h) for h in w[1:]) for w in WH)
    keep=[i for i,b in enumerate(bld) if not wet((sum(b[1::2])/len(b[1::2]),sum(b[2::2])/len(b[2::2])))]
    print('bld in water',len(bld)-len(keep));bld=[bld[i] for i in keep];bcode=[bcode[i] for i in keep]
# 차도 가운데 선이 지나가는 건물은 뺀다(2026-12-04, 동호대교 북단 옥수역 쪽 건물이 길을 막고 있었음). 2m 간격으로 길 위 점을 찍어 건물 안에 들면 뺀다
BB=[(min(b[1::2]),max(b[1::2]),min(b[2::2]),max(b[2::2])) for b in bld]
def on_road(i):
    r=list(zip(bld[i][1::2],bld[i][2::2]));x0,x1,z0,z1=BB[i]
    for e in edges:
        if not e[6]: continue
        pts=[nodes[e[0]]]+[(e[7+j],e[8+j]) for j in range(0,len(e)-7,2)]+[nodes[e[1]]]
        for a,b in zip(pts,pts[1:]):
            if max(a[0],b[0])<x0 or min(a[0],b[0])>x1 or max(a[1],b[1])<z0 or min(a[1],b[1])>z1: continue
            n=max(1,int(math.hypot(b[0]-a[0],b[1]-a[1])//20))
            for k in range(n+1):
                if inside_r((a[0]+(b[0]-a[0])*k/n,a[1]+(b[1]-a[1])*k/n),r): return True
    return False
keep=[i for i in range(len(bld)) if not on_road(i)]
print('bld on road',len(bld)-len(keep));bld=[bld[i] for i in keep];bcode=[bcode[i] for i in keep]
# 큰 섬(가장 큰 안쪽 고리) 위 건물은 뺀다: 놀이기구 건물이 상자 빌딩으로 나와 성(extras.js)을 가림
if water:
    isl=max((h for w in water for h in w[1:]),key=lambda h:area([(h[i],h[i+1]) for i in range(0,len(h),2)]),default=None)
    if isl:
        IR=[(isl[i],isl[i+1]) for i in range(0,len(isl),2)]
        keep=[i for i,b in enumerate(bld) if not inside_r((sum(b[1::2])/len(b[1::2]),sum(b[2::2])/len(b[2::2])),IR)]
        print('bld on island',len(bld)-len(keep));bld=[bld[i] for i in keep];bcode=[bcode[i] for i in keep]
# 걷는 길(호수 둘레 60m 안): extras.js가 산책로·계단을 그린다
walk=[]
if RIVER and water:
    WR=[[(w[0][i],w[0][i+1]) for i in range(0,len(w[0]),2)] for w in water]
    def dseg(p,a,b):
        dx,dz=b[0]-a[0],b[1]-a[1];L=dx*dx+dz*dz or 1;t=max(0,min(1,((p[0]-a[0])*dx+(p[1]-a[1])*dz)/L))
        return math.hypot(a[0]+dx*t-p[0],a[1]+dz*t-p[1])
    def dwater(p): return min(dseg(p,a,b) for r in WR for a,b in zip(r,r[1:]+r[:1]))
    KW={'footway':0,'path':0,'pedestrian':0,'steps':1,'cycleway':2}
    for e in json.load(open(RIVER))['elements']:
        t=e.get('tags',{});k=KW.get(t.get('highway'))
        if e.get('type')!='way' or k is None or t.get('layer','0').startswith('-') or t.get('tunnel'): continue
        q=[P(g['lon'],g['lat']) for g in e['geometry']]
        if not all(inside(p) for p in q) or min(dwater(p) for p in q)>600: continue
        if k==2 and t.get('layer','0')!='0': continue
        walk.append([k+ (10 if t.get('bridge') else 0)]+[v for p in q for v in p])
    print('walk ways',len(walk))
# 같은 윤곽이 두 번 있으면(타워 외곽선이 길·관계 양쪽에 있음) 높은 것 하나만
seen={}
for i,b in enumerate(bld):
    k=tuple(b[1:]);j=seen.get(k)
    if j is None or bld[j][0]<b[0]: seen[k]=i
keep=sorted(seen.values());print('dup outlines',len(bld)-len(keep));bld=[bld[i] for i in keep];bcode=[bcode[i] for i in keep]
D={'origin':[lon0,lat0],'rot':0,'box':[BX0,BZ0,BX1,BZ1],'curb':[BX0-60,BZ0-60,BX1+60,BZ1+60],'names':names,
   'poly':[v for q in POLY for v in q],'nodes':[v for q in nodes for v in q],'edges':edges,'plaza':[],'park':[],'bld':bld,'bcode':bcode,'water':water,'bridges':bridges,'walk':walk}
os.makedirs(OUT,exist_ok=True)
js='/* 잠실 석촌호수 주변 실제 지도. 출처: © OpenStreetMap contributors (ODbL). 좌표 단위 0.1m, 북쪽이 -z, 원점 석촌호수 가운데. tools/jamsil/build_osm_map.py로 만듦 */\nwindow.CITY_MAP='+json.dumps(D,separators=(',',':'),ensure_ascii=False)+';\n'
open(OUT+'/map.js','w').write(js)
de=[e for e in edges if e[6]]
print('water rings',len(water),'pts',sum(len(w[0])//2 for w in water),'dropped ramps/express',dropped)
print('box m',(BX1-BX0)/10,(BZ1-BZ0)/10,'nodes',len(nodes),'edges',len(edges),'drive',len(de),'stubs',len(edges)-len(de),'names',len(names),'bld',len(bld),'far(dropped)',far,'height known',known,'guessed',guess,'map.js KB',len(js)//1024)
