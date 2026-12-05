#!/usr/bin/env python3
"""차도 안으로 들어온 건물을 차도 가장자리까지 깎는다 (2026-12-05).
  python3 tools/city/clip_buildings.py cities/<id> [--margin 0.4] [--dry]
- 왜: 실제 골목은 3~4m인데 게임 차도는 가장 좁아도 6m라, 오래된 골목 동네(카트만두 타멜)는 건물이 차도 안까지 2~3m 들어온다.
  그러면 차가 건물 앞면을 뚫고 달리고, 카메라에는 벽이 화면 절반을 가린다.
- 하는 일: map.js의 길(모든 edges, 폭 w) 둘레 띠(반폭 + margin m)를 건물 윤곽에서 빼낸다. 남은 조각이 6㎡보다 작으면 버린다.
  칸 도시는 tiles/t_i_j.json의 b를, 한 파일 도시는 map.js의 bld를 고쳐 쓴다(건물은 원래 있던 칸에 그대로 둔다).
- build_osm_city.py로 지도를 다시 만든 뒤에는 이 도구를 다시 돌려야 한다. shapely가 필요하다(pip install shapely).
"""
import sys,json,re,glob,argparse,os
from shapely.geometry import LineString,Polygon,MultiPolygon
from shapely.ops import unary_union
from shapely.strtree import STRtree
ap=argparse.ArgumentParser();ap.add_argument('dir');ap.add_argument('--margin',type=float,default=0.4);ap.add_argument('--dry',action='store_true');A=ap.parse_args()
src=open(A.dir+'/map.js',encoding='utf-8').read()
i0=src.index('window.CITY_MAP=')+len('window.CITY_MAP=');i1=src.rindex('}')+1
M=json.loads(src[i0:i1])
N=M['nodes'];node=lambda i:(N[2*i],N[2*i+1])
bands=[]
for e in M['edges']:
    pts=[node(e[0])]+[(e[k],e[k+1]) for k in range(7,len(e),2)]+[node(e[1])]
    if len(pts)>=2 and LineString(pts).length>0: bands.append(LineString(pts).buffer(e[2]/2+A.margin*10,cap_style=1,join_style=1,resolution=4))
tree=STRtree(bands)
st={'all':0,'cut':0,'gone':0,'split':0,'area':0.0}
def clip(h,code,flat,head):
    st['all']+=1
    pts=list(zip(flat[0::2],flat[1::2]))
    if len(pts)<3: return [head+flat]
    P=Polygon(pts)
    if not P.is_valid: P=P.buffer(0)
    if P.is_empty: return [head+flat]
    near=[bands[k] for k in tree.query(P) if bands[k].intersects(P)]
    if not near: return [head+flat]
    D=P.difference(unary_union(near))
    lost=P.area-D.area
    if lost<50: return [head+flat]          # 0.5㎡보다 적게 닿으면 그대로
    st['cut']+=1;st['area']+=lost/100
    parts=[g for g in (D.geoms if isinstance(D,MultiPolygon) else [D]) if isinstance(g,Polygon) and g.area>=600]
    out=[]
    for g in parts:
        g=g.simplify(2,preserve_topology=True)
        if g.is_empty or g.area<600: continue
        r=[(round(x),round(y)) for x,y in list(g.exterior.coords)[:-1]]
        if len(r)>=3: out.append(head+[v for q in r for v in q])
    if not out: st['gone']+=1
    elif len(out)>1: st['split']+=len(out)-1
    return out
if M.get('tiles'):
    for fn in sorted(glob.glob(A.dir+'/tiles/t_*.json')):
        T=json.load(open(fn));nb=[]
        for b in T['b']: nb+=clip(b[0],b[1],b[2:],b[:2])
        T['b']=nb
        k=re.match(r't_(-?\d+)_(-?\d+)\.json',os.path.basename(fn));M['tiles'][f'{k[1]},{k[2]}']=len(nb)
        if not A.dry: open(fn,'w').write(json.dumps(T,separators=(',',':')))
else:
    nb=[];codes=M.get('bcode');nc=[]
    for n,b in enumerate(M['bld']):
        r=clip(b[0],0,b[1:],b[:1]);nb+=r
        if codes: nc+=[codes[n]]*len(r)
    M['bld']=nb
    if codes: M['bcode']=nc
if not A.dry: open(A.dir+'/map.js','w',encoding='utf-8').write(src[:i0]+json.dumps(M,separators=(',',':'),ensure_ascii=False)+src[i1:])
print(f"건물 {st['all']} | 깎음 {st['cut']} | 없어짐 {st['gone']} | 나뉘어 늘어남 {st['split']} | 깎인 넓이 {st['area']:.0f}㎡"+(' (시험, 저장 안 함)' if A.dry else ''))
