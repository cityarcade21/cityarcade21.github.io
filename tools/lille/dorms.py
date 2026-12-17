"""릴 기숙사 건물 고르기(2026-12-10 릴4). 사용:
  OSM에서 building=dormitory(+이름 'Résidence Galois') 윤곽을 받아(out body geom) dorm.json으로 저장한 뒤
  python3 tools/lille/dorms.py dorm.json cities/lille
게임 칸(tiles) 건물 중 무게중심(꼭짓점 평균)이 기숙사 윤곽 안에 있는 것을 골라 종류를 붙이고,
extras.js의 `const DORMS=[...]` 한 줄을 바꾼다. 한 항목 = [x*10, z*10, 종류, 높이*10(0=그대로)]
종류: G = Résidence Galois A~D(흰 판 벽, 실제 사진), C = 옛 4~5층 평지붕(Camus 모양: 벽돌+흰 계단실+빨간 금속판),
      V = 낮고 긴 새 기숙사(Vinci 모양: 벽돌 + 회색 경사 지붕 + 흰 처마)"""
import json,math,os,re,sys,glob
src,city=sys.argv[1],sys.argv[2]
lat0,lon0=50.618,3.136;kx=111320*math.cos(math.radians(lat0));ky=110574
P=lambda la,lo:((lo-lon0)*kx,-(la-lat0)*ky)
def kind(n,lv):
    if re.search(r'Galois - [ABCD]',n):return 'G'
    if re.search(r'Vinci|Village Galois|Gustave Eiffel',n):return 'V'
    if re.search(r'Camus|Bachelard|Boucher|Pythagore',n):return 'C'
    return None
polys=[]
for e in json.load(open(src))['elements']:
    t=e.get('tags',{});k=kind(t.get('name',''),t.get('building:levels'))
    if not k:continue
    ways=[e['geometry']] if e['type']=='way' else [m['geometry'] for m in e.get('members',[]) if m.get('role')=='outer' and 'geometry' in m]
    for g in ways:polys.append((k,[P(q['lat'],q['lon']) for q in g],t.get('name')))
def inside(Q,x,z):
    c=False;j=len(Q)-1
    for i in range(len(Q)):
        xi,zi=Q[i];xj,zj=Q[j]
        if (zi>z)!=(zj>z) and x<(xj-xi)*(z-zi)/(zj-zi)+xi:c=not c
        j=i
    return c
out=[];names={}
for f in glob.glob(os.path.join(city,'tiles','t_*.json')):
    for r in json.load(open(f))['b']:
        c=r[2:];pts=[(c[i]/10,c[i+1]/10) for i in range(0,len(c),2)]
        if len(pts)>1 and pts[0]==pts[-1]:pts=pts[:-1]
        cx=sum(p[0] for p in pts)/len(pts);cz=sum(p[1] for p in pts)/len(pts)
        for k,Q,n in polys:
            if inside(Q,cx,cz):
                h=0
                if k=='G':h=156          # 사진: 5층(1층 + 4층) 평지붕
                out.append([round(cx*10),round(cz*10),k,h]);names[n]=names.get(n,0)+1;break
out.sort()
js=os.path.join(city,'extras.js');s=open(js).read()
line='const DORMS='+json.dumps(out,separators=(',',':'))+';'
s=re.sub(r'const DORMS=\[.*?\];',lambda m:line,s) if 'const DORMS=' in s else s
open(js,'w').write(s)
print(len(out),'채',{k:sum(1 for o in out if o[2]==k) for k in 'GCV'});print(names)
if 'const DORMS=' not in s:print(line[:200])
