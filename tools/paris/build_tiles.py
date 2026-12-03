import json,glob,math,collections,os
lat0=48.8640; lon0=2.3205
kx=111320*math.cos(math.radians(lat0)); ky=110574
def P(c): return (round((c[0]-lon0)*kx*10), round(-(c[1]-lat0)*ky*10))  # 0.1m ints, x east, z south
T=5000 # 500m tiles in 0.1m
tiles=collections.defaultdict(lambda:{'b':[],'r':[],'v':[]})
def key(x,z): return (math.floor(x/T), math.floor(z/T))
LMK=[]
for fn in glob.glob('raw/batiment_*.json'):
  for f in json.load(open(fn))['features']:
    p=f['properties']; g=f['geometry']
    polys=g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']]
    nat=p['nature']
    for poly in polys:
      ring=[P(c) for c in poly[0]]
      if ring[0]==ring[-1]: ring=ring[:-1]
      # simplify: drop points <0.4m from previous
      rr=[ring[0]]
      for q in ring[1:]:
        if abs(q[0]-rr[-1][0])+abs(q[1]-rr[-1][1])>4: rr.append(q)
      if len(rr)<3: continue
      cx=sum(q[0] for q in rr)/len(rr); cz=sum(q[1] for q in rr)/len(rr)
      h=p['hauteur'] or (p['nombre_d_etages'] or 0)*3.2 or 9
      code={'Eglise':1,'Chapelle':1,'Monument':2,'Arc de triomphe':3,'Tour, donjon':4}.get(nat,0)
      if code==4 and abs(cx- P((2.29452,48.85826))[0])<1500 and abs(cz-P((2.29452,48.85826))[1])<1500: continue  # Eiffel replaced
      if code==3 and h>40: LMK.append(['arc',rr]); 
      tiles[key(cx,cz)]['b'].append([round(h*10),code,[v for q in rr for v in q]])
for fn in glob.glob('raw/troncon_de_route_*.json'):
  for f in json.load(open(fn))['features']:
    p=f['properties']
    if p['nature'] in('Escalier','Bac ou liaison maritime') or p['position_par_rapport_au_sol'] not in('0',0): continue
    pts=[P(c) for c in f['geometry']['coordinates']]
    w=p['largeur_de_chaussee'] or (p['nombre_de_voies'] or 1)*3.2
    k={'Sentier':1,'Chemin':1,'Piste cyclable':1,'Rond-point':2}.get(p['nature'],0)
    if k==1: w=2.5
    # split into tiles by segment midpoint
    cur=None;seg=[]
    for a,b in zip(pts,pts[1:]):
      kk=key((a[0]+b[0])/2,(a[1]+b[1])/2)
      if kk!=cur:
        if seg: tiles[cur]['r'].append([round(w*10),k,[v for q in seg for v in q]])
        cur=kk;seg=[a]
      seg.append(b)
    if seg: tiles[cur]['r'].append([round(w*10),k,[v for q in seg for v in q]])
for f in json.load(open('raw/zone_de_vegetation_0.json'))['features']:
  g=f['geometry']; polys=g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']]
  for poly in polys:
    ring=[P(c) for c in poly[0]][:-1]
    if len(ring)<3: continue
    cx=sum(q[0] for q in ring)/len(ring); cz=sum(q[1] for q in ring)/len(ring)
    tiles[key(cx,cz)]['v'].append([v for q in ring for v in q])
water=[]
for f in json.load(open('raw/surface_hydrographique_0.json'))['features']:
  g=f['geometry']; polys=g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']]
  for poly in polys: water.append([[v for c in r for v in P(c)] for r in poly])
idx={}
tot=0
for (i,j),t in tiles.items():
  fn=f'tiles/t_{i}_{j}.json'; s=json.dumps(t,separators=(',',':')); open(fn,'w').write(s); tot+=len(s)
  idx[f'{i},{j}']=[len(t['b']),len(t['r']),len(s)]
E0=P((2.29452,48.85826))
json.dump({'tile':T,'idx':idx,'water':water,'eiffel':E0,'arc':LMK[:1],'origin':[lon0,lat0]},open('tiles/index.json','w'),separators=(',',':'))
print('tiles',len(tiles),'total KB',tot//1024,'index KB',os.path.getsize('tiles/index.json')//1024)
print(sorted(idx.items(),key=lambda x:-x[1][0])[:5])
