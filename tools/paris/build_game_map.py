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
# 경계: 자료 범위(위도 48.851~48.877, 경도 2.286~2.355)에서 40m 안쪽
BX0,BX1=round((2.2860-lon0)*kx*10)+400, round((2.3550-lon0)*kx*10)-400
BZ0,BZ1=round(-(48.8770-lat0)*ky*10)+400, round(-(48.8510-lat0)*ky*10)-400
inside=lambda p: BX0<=p[0]<=BX1 and BZ0<=p[1]<=BZ1
names=[];NI={}
def name_id(n):
    n=n or ''
    if n not in NI: NI[n]=len(names); names.append(n)
    return NI[n]
def clip_seg(a,b):
    """a->b 선분이 상자를 넘는 지점 t (0~1). 여러 면을 넘으면 처음 것"""
    best=None
    for k,c in ((0,BX0),(0,BX1),(1,BZ0),(1,BZ1)):
        if (a[k]-c)*(b[k]-c)<0:
            t=(c-a[k])/(b[k]-a[k]); q=(a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t)
            o=1-k
            lo,hi=(BZ0,BZ1) if k==0 else (BX0,BX1)
            if lo-1<=q[o]<=hi+1 and (best is None or t<best[0]): best=(t,(round(q[0]),round(q[1])))
    return best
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
                if seg and inside(seg[0]) or (seg and clip_seg(seg[0],seg[-1]) is None and not any(inside(q) for q in seg)):
                    pass
                if len(seg)>=2:
                    # 경계에 닿은 쪽 끝부터 30m
                    a_on=any(abs(seg[0][0]-c)<2 for c in(BX0,BX1)) or any(abs(seg[0][1]-c)<2 for c in(BZ0,BZ1))
                    b_on=any(abs(seg[-1][0]-c)<2 for c in(BX0,BX1)) or any(abs(seg[-1][1]-c)<2 for c in(BZ0,BZ1))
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
      if not (BX0-1100<=cx<=BX1+1100 and BZ0-1100<=cz<=BZ1+1100): continue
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
      tiles[key(cx,cz)]['v'].append([v for q in ring for v in q])
water=[]
for f in json.load(open(RAW+'/surface_hydrographique_0.json'))['features']:
  g=f['geometry'];polys=g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']]
  for poly in polys: water.append([[v for c in r for v in P(c)] for r in poly])
os.makedirs(OUT+'/tiles',exist_ok=True)
for fn in glob.glob(OUT+'/tiles/*.json'): os.remove(fn)
idx={}
for (i,j),t in tiles.items():
  s=json.dumps(t,separators=(',',':'));open(f'{OUT}/tiles/t_{i}_{j}.json','w').write(s);idx[f'{i},{j}']=len(t['b'])
D={'origin':[lon0,lat0],'rot':0,'box':[BX0,BZ0,BX1,BZ1],'curb':[BX0-60,BZ0-60,BX1+60,BZ1+60],'names':names,
   'nodes':[v for q in nodes for v in q],'edges':edges,'plaza':plaza,'park':park,'bld':[],
   'water':water,'tile':T,'tiles':idx,'eiffel':list(E0)}
js='/* 파리 중심부 실제 지도 (개선문·에펠탑 ~ 루브르·노트르담). 출처: IGN BD TOPO (Etalab 2.0). 좌표 단위 0.1m, 북쪽이 -z. 건물은 tiles/ 칸 파일 */\nwindow.CITY_MAP='+json.dumps(D,separators=(',',':'),ensure_ascii=False)+';\n'
open(OUT+'/map.js','w').write(js)
de=[e for e in edges if e[6]]
print('nodes',len(nodes),'edges',len(edges),'drive',len(de),'park paths',len(park),'names',len(names),'tiles',len(idx),'map.js KB',len(js)//1024)
