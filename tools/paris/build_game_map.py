"""파리 중심부 BD TOPO -> 게임 지도 (cities/paris/map.js + cities/paris/tiles/*.json). 사용: build_game_map.py 받은폴더 cities/paris
- 지도 파일은 map.js(window.CITY_MAP), 도시 설정은 손으로 쓴 city.js
- map.js: 맨해튼 cities/manhattan/map.js와 같은 꼴(names, nodes, edges, plaza, park, box, curb)에 water, tiles, eiffel을 더한다. 좌표 0.1m 정수, x 동쪽, z 남쪽(북쪽이 -z), 돌리지 않음
- tiles/t_i_j.json: 500m 칸마다 건물 [높이(0.1m), 종류, x0,z0,x1,z1,...] 과 녹지 [x0,z0,...]
"""
import json,glob,math,collections,os,sys
RAW,OUT=sys.argv[1],sys.argv[2]
lat0=48.8640; lon0=2.3205
kx=111320*math.cos(math.radians(lat0)); ky=110574
def P(c): return (round((c[0]-lon0)*kx*10), round(-(c[1]-lat0)*ky*10))
import numpy as np
# 경계: commune.json(파리 시 경계선)이 있으면 그 안쪽 40m, 없으면 받은 범위(위도 48.851~48.877, 경도 2.286~2.355)에서 40m 안쪽
CELL=100   # 0.1m 단위 -> 10m 칸으로 경계 안팎을 그림처럼 미리 칠해 둔다
if os.path.exists(RAW+'/commune.json'):
  g=json.load(open(RAW+'/commune.json'))['features'][0]['geometry']
  RINGS=[[P(c) for c in r] for poly in (g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']]) for r in poly]
else:
  _b=[float(v) for v in os.environ.get('BOX','48.8435,2.2860,48.8795,2.3550').split(',')]   # 받은 범위와 같은 BOX=위도0,경도0,위도1,경도1 (2026-12-07 남쪽을 48.8510→48.8435로 넓힘: 뤽상부르 공원·팡테옹)
  x0,x1=round((_b[1]-lon0)*kx*10),round((_b[3]-lon0)*kx*10);z0,z1=round(-(_b[2]-lat0)*ky*10),round(-(_b[0]-lat0)*ky*10)
  RINGS=[[(x0,z0),(x1,z0),(x1,z1),(x0,z1),(x0,z0)]]
GX0=min(q[0] for r in RINGS for q in r)-2000;GZ0=min(q[1] for r in RINGS for q in r)-2000
GW=(max(q[0] for r in RINGS for q in r)+2000-GX0)//CELL+1;GH=(max(q[1] for r in RINGS for q in r)+2000-GZ0)//CELL+1
RAWM=np.zeros((GH,GW),bool)
for j in range(GH):   # 줄마다 경계선과 만나는 점을 찾아 짝수-홀수로 칠한다
  z=GZ0+(j+.5)*CELL;xs=[]
  for r in RINGS:
    for a,c in zip(r,r[1:]):
      if (a[1]<=z)!=(c[1]<=z): xs.append(a[0]+(z-a[1])*(c[0]-a[0])/(c[1]-a[1]))
  xs.sort()
  for u,v in zip(xs[0::2],xs[1::2]): RAWM[j,max(0,int((u-GX0)/CELL)):max(0,int((v-GX0)/CELL))+1]=True
M=RAWM.copy()
for _ in range(4):   # 40m 안쪽으로 줄인다
  M[1:,:]&=M[:-1,:].copy();M[:-1,:]&=M[1:,:].copy();M[:,1:]&=M[:,:-1].copy();M[:,:-1]&=M[:,1:].copy()
def _in(m,p):
  i=int((p[0]-GX0)//CELL);j=int((p[1]-GZ0)//CELL)
  return 0<=i<GW and 0<=j<GH and bool(m[j,i])
inside=lambda p:_in(M,p)
in_city=lambda p:_in(RAWM,p)
ys,xs_=np.nonzero(M)
BX0,BX1=int(GX0+xs_.min()*CELL),int(GX0+(xs_.max()+1)*CELL);BZ0,BZ1=int(GZ0+ys.min()*CELL),int(GZ0+(ys.max()+1)*CELL)
CLIP=set()   # 경계에서 잘린 점(바리케이드 자리)
names=[];NI={}
def name_id(n):
    n=n or ''
    if n not in NI: NI[n]=len(names); names.append(n)
    return NI[n]
def clip_seg(a,b):
    """a->b 선분이 경계를 넘는 지점 (이분법)"""
    ia=inside(a);lo,hi=0.0,1.0
    for _ in range(14):
        m=(lo+hi)/2;q=(a[0]+(b[0]-a[0])*m,a[1]+(b[1]-a[1])*m)
        if inside(q)==ia: lo=m
        else: hi=m
    q=(round(a[0]+(b[0]-a[0])*hi),round(a[1]+(b[1]-a[1])*hi));CLIP.add(q);return (hi,q)
def split_inside(pts):
    """폴리라인을 상자 안/밖 조각으로 나눈다 -> [(inside?, pts)]"""
    out=[];cur=[pts[0]];ins=inside(pts[0])
    for b in pts[1:]:
        a=cur[-1]
        if inside(b)!=ins:
            c=clip_seg(a,b)
            q=c[1] if c else b
            cur.append(q);out.append((ins,cur));cur=[q];ins=not ins
        cur.append(b)
    out.append((ins,cur));return out
def trim(pts,L):
    o=[pts[0]];s=0
    for a,b in zip(pts,pts[1:]):
        d=math.hypot(b[0]-a[0],b[1]-a[1])
        if s+d>=L: t=(L-s)/d if d else 0; o.append((round(a[0]+(b[0]-a[0])*t),round(a[1]+(b[1]-a[1])*t))); return o
        o.append(b);s+=d
    return o
nodes=[];NK={}
def node(p):
    k=(p[0],p[1])
    if k not in NK: NK[k]=len(nodes); nodes.append(k)
    return NK[k]
edges=[];park=[];plaza=[]
DRIVE={'Route à 1 chaussée','Route à 2 chaussées','Rond-point','Bretelle','Type autoroutier','Route empierrée'}
for fn in sorted(glob.glob(RAW+'/troncon_de_route_*.json')):
  for f in json.load(open(fn))['features']:
    p=f['properties']
    if p['fictif'] or str(p['position_par_rapport_au_sol']).startswith('-'): continue
    pts=[P(c) for c in f['geometry']['coordinates']]
    dd=[pts[0]]
    for q in pts[1:]:
        if q!=dd[-1]: dd.append(q)
    pts=dd
    if len(pts)<2: continue
    nm=p['nom_voie_ban_gauche'] or p['nom_voie_ban_droite'] or ''
    nat=p['nature'];acc=p['acces_vehicule_leger']
    if nat in DRIVE and acc in ('Libre','A péage',None):
        lanes=p['nombre_de_voies'] or 1
        w=max(p['largeur_de_chaussee'] or 0, lanes*3.4, 7.0)
        if nat=='Route à 2 chaussées': w=max(w,14)
        w=min(w,40)
        sens=p['sens_de_circulation']
        ow=1 if sens in('Sens direct','Sens inverse') else 0
        if sens=='Sens inverse': pts=pts[::-1]
        imp=int(p['importance'] or 6)
        cls=0 if imp<=2 else 1 if imp<=4 else 3
        for ins,seg in split_inside(pts):
            if not ins:
                # 밖으로 나가는 길: 경계에서 30m만 남겨 바리케이드 자리로 (차는 못 감)
                if len(seg)>=2:
                    # 경계에 닿은 쪽 끝부터 30m
                    a_on=tuple(seg[0]) in CLIP
                    b_on=tuple(seg[-1]) in CLIP
                    if a_on and b_on: continue   # 경계를 따라 들락날락하는 길: 바리케이드 안 만듦
                    if a_on: stub=trim(seg,300)
                    elif b_on: stub=trim(seg[::-1],300)[::-1]
                    else: continue
                    if len(stub)>=2 and stub[0]!=stub[-1]:
                        edges.append([node(stub[0]),node(stub[-1]),round(w*10),0,name_id(nm),cls,0]+[v for q in stub[1:-1] for v in q])
                continue
            if len(seg)<2 or seg[0]==seg[-1]: continue
            edges.append([node(seg[0]),node(seg[-1]),round(w*10),ow,name_id(nm),cls,1]+[v for q in seg[1:-1] for v in q])
    elif nat in('Sentier','Chemin','Route à 1 chaussée','Route empierrée') and nat not in('Escalier',):
        # 보행로(공원 길, 보행자 거리): 걷는 길로만 그린다
        if not any(inside(q) for q in pts): continue
        w=2.6 if nat=='Sentier' else max(p['largeur_de_chaussee'] or 0,4)
        if acc=='Restreint aux ayants droit' and nat!='Sentier': continue
        park.append([round(w*10),name_id(nm)]+[v for q in pts for v in q])
# 건물, 녹지 -> 칸
T=5000
tiles=collections.defaultdict(lambda:{'b':[],'v':[]})
key=lambda x,z:(math.floor(x/T),math.floor(z/T))
E0=P((2.29452,48.85826))
for fn in sorted(glob.glob(RAW+'/batiment_*.json')):
  for f in json.load(open(fn))['features']:
    p=f['properties'];g=f['geometry']
    polys=g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']]
    for poly in polys:
      ring=[P(c) for c in poly[0]]
      if ring[0]==ring[-1]: ring=ring[:-1]
      rr=[ring[0]]
      for q in ring[1:]:
        if abs(q[0]-rr[-1][0])+abs(q[1]-rr[-1][1])>4: rr.append(q)
      if len(rr)<3: continue
      cx=sum(q[0] for q in rr)/len(rr);cz=sum(q[1] for q in rr)/len(rr)
      if not in_city((cx,cz)): continue
      nat=p['nature'];h=p['hauteur'] or (p['nombre_d_etages'] or 0)*3.2 or 9
      code={'Eglise':1,'Chapelle':1,'Monument':2,'Arc de triomphe':3,'Tour, donjon':4}.get(nat,0)
      if code==4 and abs(cx-E0[0])<1500 and abs(cz-E0[1])<1500: continue
      if p['construction_legere'] and h<4: continue
      tiles[key(cx,cz)]['b'].append([round(h*10),code]+[v for q in rr for v in q])
for fn in sorted(glob.glob(RAW+'/zone_de_vegetation_*.json')):
  for f in json.load(open(fn))['features']:
    g=f['geometry'];polys=g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']]
    for poly in polys:
      ring=[P(c) for c in poly[0]][:-1]
      if len(ring)<3: continue
      cx=sum(q[0] for q in ring)/len(ring);cz=sum(q[1] for q in ring)/len(ring)
      if not in_city((cx,cz)): continue
      tiles[key(cx,cz)]['v'].append([v for q in ring for v in q])
water=[]
for f in json.load(open(RAW+'/surface_hydrographique_0.json'))['features']:
  g=f['geometry'];polys=g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']]
  for poly in polys:
    if any(in_city(P(c)) for c in poly[0]): water.append([[v for c in r for v in P(c)] for r in poly])
os.makedirs(OUT+'/tiles',exist_ok=True)
for fn in glob.glob(OUT+'/tiles/*.json'): os.remove(fn)
idx={}
for (i,j),t in tiles.items():
  s=json.dumps(t,separators=(',',':'));open(f'{OUT}/tiles/t_{i}_{j}.json','w').write(s);idx[f'{i},{j}']=len(t['b'])
D={'origin':[lon0,lat0],'rot':0,'box':[BX0,BZ0,BX1,BZ1],'curb':[BX0-60,BZ0-60,BX1+60,BZ1+60],'names':names,
   'nodes':[v for q in nodes for v in q],'edges':edges,'plaza':plaza,'park':park,'bld':[],
   'water':water,'tile':T,'tiles':idx,'eiffel':list(E0)}
import fill_names; print('이름 채운 차도', fill_names.fill(D))   # 원형 교차로 등 이름 빈 조각 (tools/paris/fill_names.py)
js='/* 파리 실제 지도 (받은 범위, commune.json이 있으면 파리 시 경계 안). 출처: IGN BD TOPO (Etalab 2.0). 좌표 단위 0.1m, 북쪽이 -z. 건물은 tiles/ 칸 파일 */\nwindow.CITY_MAP='+json.dumps(D,separators=(',',':'),ensure_ascii=False)+';\n'
open(OUT+'/map.js','w').write(js)
de=[e for e in edges if e[6]]
print('nodes',len(nodes),'edges',len(edges),'drive',len(de),'park paths',len(park),'names',len(names),'tiles',len(idx),'map.js KB',len(js)//1024)
