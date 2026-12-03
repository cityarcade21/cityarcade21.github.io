"""맨해튼 게임(index.html)을 읽어 파리판(paris/index.html)을 만든다.
사용: python3 tools/paris/make_paris_game.py   (저장소 맨 위에서)

맨해튼 쪽에서 차 조작·버튼·인물 등을 고친 뒤 이 스크립트를 다시 돌리면 파리판에도 반영된다.
바꿀 곳을 못 찾으면 멈추고 어느 부분인지 알려 준다(맨해튼 코드가 바뀌어 맞춰야 할 때).

파리판에서 달라지는 것
- 지도: paris/paris.js(도로 그래프 전체) + paris/tiles/(500m 칸마다 건물·녹지)
- 도로 바닥, 건물, 가로수, 가로등, 거리 소품을 칸 단위로 만들고, 멀어지면 지운다
- 미니맵: 차 주변 1.4km만 그림 한 장에 그리고, 300m 넘게 움직이면 다시 그린다
- 다른 차·행인·미션 자리는 차 주변 450m 안의 도로에서 고른다
- 파리 시간과 날씨, 파리 명소, 에펠탑·개선문 모양
"""
import re, sys, os

SRC = 'index.html'
OUT = 'paris/index.html'
s = open(SRC, encoding='utf-8').read()


def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n < 1 or (count and n != count):
        sys.exit(f'바꿀 곳을 못 찾음({n}곳): {old[:90]!r}')
    s = s.replace(old, new)


def cut(start, end):
    """start부터 end 앞까지 잘라 내 돌려준다(start 포함, end 제외)"""
    global s
    i = s.find(start)
    if i < 0:
        sys.exit(f'시작 표시를 못 찾음: {start[:80]!r}')
    j = s.find(end, i)
    if j < 0:
        sys.exit(f'끝 표시를 못 찾음: {end[:80]!r}')
    part = s[i:j]
    s = s[:i] + s[j:]
    return part


def sub(text, old, new, count=1):
    n = text.count(old)
    if n < 1 or (count and n != count):
        sys.exit(f'칸 코드에서 바꿀 곳을 못 찾음({n}곳): {old[:90]!r}')
    return text.replace(old, new)


# ---------- 머리말, 파일 경로, 글자 ----------
rep('content="An open world driving game: cruise, deliver, race and escape the police through real Midtown Manhattan in live New York time and weather"',
    'content="An open world driving game through real central Paris, from the Arc de Triomphe to Notre-Dame, in live Paris time and weather"')
def rx(pat, new, flags=0):
    """정규식으로 바꾼다(버전 숫자처럼 자주 바뀌는 곳)"""
    global s
    s2, n = re.subn(pat, new, s, count=1, flags=flags)
    if n != 1:
        sys.exit(f'바꿀 곳을 못 찾음(정규식): {pat[:90]!r}')
    s = s2


rx(r'<title>[^<]*</title>', '<title>City Arcade: Paris</title>')
rx(r'<div class="eyebrow">MANHATTAN · PROTOTYPE ([0-9.]+)</div>', r'<div class="eyebrow">PARIS · TEST BUILD 0.2 · BASED ON \1</div>')
rep('Real Midtown streets, live New York time and weather.', 'Real streets of central Paris, from the Arc de Triomphe to Notre-Dame, live Paris time and weather.')
rx(r'Map data: NYC Open Data[^<]*', 'Map data: IGN BD TOPO (roads, buildings, water), Etalab Open Licence 2.0')
rep('<script src="lib/three.min.js"></script>', '<script src="../lib/three.min.js"></script>')
rep('<script src="lib/GLTFLoader.js"></script>', '<script src="../lib/GLTFLoader.js"></script>')
rx(r'<script src="midtown\.js(\?v=[0-9]+)?"></script>', '<script src="paris.js?v=2"></script>')
rep("'solmare-best'", "'paris-best'", 0)
rep("const TRIP_KEY='ca-trip-manhattan';", "const TRIP_KEY='ca-trip-paris';")
rep("'md-resume'", "'pd-resume'", 0)
rep("toast('Welcome to Manhattan',", "toast('Welcome to Paris',")
rep("'Somebody is tearing through Midtown'", "'Somebody is tearing through the city'")
rep("${ap} NYC${", "${ap} Paris${")

# ---------- 파리 시간과 날씨 ----------
rep("timeZone:'America/New_York'", "timeZone:'Europe/Paris'", 0)
rep('latitude=40.7614&longitude=-73.9776', 'latitude=48.8640&longitude=2.3205')
rep('timezone=America%2FNew_York', 'timezone=Europe%2FParis')

# ---------- 도시 규격 ----------
# VIEW 여백: 0.27부터 본판도 -110이라 바꿀 것 없음
# 타임스스퀘어가 없으므로 멀리 치워 둔다(관련 기능이 모두 꺼진다)
rep("return {x:x/n,z:z/n,z0,z1}})();", "return n?{x:x/n,z:z/n,z0,z1}:{x:1e6,z:1e6,z0:1e6,z1:1e6}})();")
# 경위도 -> 게임 좌표(m)
rep("const MT=window.MIDTOWN;",
    "const MT=window.MIDTOWN;\nconst LL=(lon,lat)=>[(lon-MT.origin[0])*111320*Math.cos(MT.origin[1]*Math.PI/180),-(lat-MT.origin[1])*110574];")
# 칸 열쇠
rep("const DEDGES=EDGES.filter(e=>e.drive), DNODES=NODES.filter(n=>n.de.length);",
    "const DEDGES=EDGES.filter(e=>e.drive), DNODES=NODES.filter(n=>n.de.length);\n"
    "const TSZ=MT.tile/10,TKEY=(x,z)=>Math.floor(x/TSZ)+','+Math.floor(z/TSZ);\n"
    "for(const e of EDGES){const m=edgeAt(e,e.len/2);e.mid=m;e.tk=TKEY(m.x,m.z)}for(const n of NODES)n.tk=TKEY(n.x,n.z);")
rep("const PARKP=MT.park.map(r=>({w:r[0]/10,name:NAMES[r[1]],pts:polyOf(r.slice(2))}));",
    "const PARKP=MT.park.map(r=>({w:r[0]/10,name:NAMES[r[1]],pts:polyOf(r.slice(2))}));\n"
    "for(const p of PARKP){const q=p.pts[p.pts.length>>1];p.tk=TKEY(q[0],q[1])}")
# 거리 이름 줄임: Avenue -> Av., Boulevard -> Bd, Place -> Pl.
rep("const ST_NAME=n=>n==='AVE OF THE AMERICAS'?'6 Av':n.split(' ').map(w=>w==='AVE'?'Av':w==='ST'?'St':/^[0-9]/.test(w)||w.length===1?w:w[0]+w.slice(1).toLowerCase()).join(' ');",
    "const ST_NAME=n=>(n||'').replace(/^Avenue /,'Av. ').replace(/^Boulevard /,'Bd ').replace(/^Place /,'Pl. ').replace(/^Quai /,'Q. ');")

# ---------- 건물 찾기: 칸이 들어오고 나갈 때 더하고 빼는 표 ----------
old_bq = s[s.index("const BLD_Q=(()=>{"):s.index("function inPoly(")]
s = s.replace(old_bq,
"""const BLD_H=new Map(),BLD_K=(i,j)=>(i+4000)*8000+(j+4000),BLD_E=[];
function bldCells(b,f){const cell=30;for(let i=Math.floor((b.bb[0]-1)/cell);i<=Math.floor((b.bb[2]+1)/cell);i++)for(let j=Math.floor((b.bb[1]-1)/cell);j<=Math.floor((b.bb[3]+1)/cell);j++)f(BLD_K(i,j))}
function bldAdd(b){let x0=1e9,z0=1e9,x1=-1e9,z1=-1e9;for(const p of b.pts){x0=Math.min(x0,p[0]);x1=Math.max(x1,p[0]);z0=Math.min(z0,p[1]);z1=Math.max(z1,p[1])}b.bb=[x0,z0,x1,z1];
  bldCells(b,k=>{let a=BLD_H.get(k);if(!a)BLD_H.set(k,a=[]);a.push(b)})}
function bldRemove(b){bldCells(b,k=>{const a=BLD_H.get(k);if(!a)return;const i=a.indexOf(b);if(i>=0)a.splice(i,1);if(!a.length)BLD_H.delete(k)})}
for(const b of BLDS)bldAdd(b);
const BLD_Q=(x,z)=>BLD_H.get(BLD_K(Math.floor(x/30),Math.floor(z/30)))||BLD_E;
""")

# 칸에 넣을 물체가 장면 대신 지금 만드는 칸에 붙게
rep("const scene=new THREE.Scene();", "const scene=new THREE.Scene();\nlet CUR=scene,CURK=null;")
rep("function addFar(obj,cx,cz,r,fog){FAR_CULL.push({obj,cx,cz,r,fog});", "function addFar(obj,cx,cz,r,fog){FAR_CULL.push({obj,cx,cz,r,fog,tk:CURK});")
rep("const m=new THREE.Mesh(g,mat);m.renderOrder=ro||0;scene.add(m);const bb=g.boundingBox;", "const m=new THREE.Mesh(g,mat);m.renderOrder=ro||0;CUR.add(m);const bb=g.boundingBox;")
rep("const placeOnFace=(o,mx,mz,nx,nz,out,y)=>{o.position.set(mx+nx*out,y,mz+nz*out);o.rotation.y=Math.atan2(nx,nz);scene.add(o);return o};",
    "const placeOnFace=(o,mx,mz,nx,nz,out,y)=>{o.position.set(mx+nx*out,y,mz+nz*out);o.rotation.y=Math.atan2(nx,nz);CUR.add(o);return o};")

# ---------- 칸으로 옮길 코드 잘라 내기 ----------
ground = cut("{\n  // 보도 (그리는 범위 전체)", "{const m=new THREE.Mesh(new THREE.PlaneGeometry(6000,6000)")
rep("{const m=new THREE.Mesh(new THREE.PlaneGeometry(6000,6000)", "{const m=new THREE.Mesh(new THREE.PlaneGeometry(9000,9000)")
minimap_old = cut("// 미니맵 원본 (1m = MPX 픽셀)", "\n/* ---------- 건물 ---------- */")
building = cut("let neonLeft=70;\n{", "// 주요 건물 간판: 도로를 향한 가장 긴 벽에 붙인다")
rest = cut("/* 나무: 센트럴 파크 숲과 옆길 가로수 */", "/* ---------- 맨해튼 현지 시간과 날씨 ---------- */")
# 센트럴 파크 돌담은 없앤다
rep("  const gates=[];for(const p of PARKP)for(const q of [p.pts[0],p.pts[p.pts.length-1]])gates.push([q[0],q[1],Math.max(3,p.w/2+1.2)]);\n  for(const e of DEDGES)for(let i=1;", "  const gates=[];if(PARKPOLY.length)for(const e of DEDGES)for(let i=1;")
rep("const PARKPOLY=polyOf(MT.parkPoly),WATERS=MT.water.map(polyOf);",
    "const PARKPOLY=[],WATERS=MT.water.map(w=>{const q=polyOf(w[0]);let x0=1e9,z0=1e9,x1=-1e9,z1=-1e9;for(const p of q){x0=Math.min(x0,p[0]);x1=Math.max(x1,p[0]);z0=Math.min(z0,p[1]);z1=Math.max(z1,p[1])}q.bb=[x0,z0,x1,z1];q.holes=w.slice(1).map(polyOf);return q});   // 파리판: 센트럴 파크 없음, 물은 센강")
rep("const inPark=(x,z)=>inPoly(PARKPOLY,x,z),inWater=(x,z)=>WATERS.some(w=>inPoly(w,x,z));",
    "const inPark=(x,z)=>false,inWater=(x,z)=>WATERS.some(w=>x>w.bb[0]&&x<w.bb[2]&&z>w.bb[1]&&z<w.bb[3]&&inPoly(w,x,z)&&!w.holes.some(h=>inPoly(h,x,z)));")

# 바닥: 칸 범위만, 공원 잔디 대신 녹지
ground = sub(ground, "flatQuad(W,[VIEW.x0,VIEW.z0],[VIEW.x1,VIEW.z0],[VIEW.x1,VIEW.z1],[VIEW.x0,VIEW.z1],0,6)",
             "flatQuad(W,[TR.x0,TR.z0],[TR.x1,TR.z0],[TR.x1,TR.z1],[TR.x0,TR.z1],0,6)")
ground = sub(ground, "flatMesh(W,GROUND.walk=new THREE.MeshLambertMaterial({map:walkTex,side:THREE.DoubleSide}),3);",
             "flatMesh(W,GROUND.walk||(GROUND.walk=new THREE.MeshLambertMaterial({map:walkTex,side:THREE.DoubleSide})),3);")
_w = ground.index("  {const Wt=flatBuf();for(const w of WATERS)"); ground = ground[:_w] + ground[ground.index("\n", _w)+1:]   # 연못 대신 센강은 따로
ground = sub(ground, "const G=flatBuf();fillPoly(G,PARKPOLY,.01,10);\n  flatMesh(G,GROUND.grass=groundMat(grassTex,0xffffff,0x061008),2);",
             "const G=flatBuf();for(const f of TV){const P=[];for(let i=0;i<f.length;i+=2)P.push([f[i]/10,f[i+1]/10]);let tri;try{tri=THREE.ShapeUtils.triangulateShape(P.map(q=>new THREE.Vector2(q[0],q[1])),[])}catch(e){continue}for(const t of tri)flatTri(G,P[t[0]],P[t[1]],P[t[2]],.01,10)}\n"
             "  if(G.p.length)flatMesh(G,GROUND.grass||(GROUND.grass=groundMat(grassTex,0xffffff,0x061008)),2);")
ground = sub(ground, "for(const p of PARKP){", "for(const p of TP){")
ground = sub(ground, "flatMesh(PP,groundMat(walkTex,0xb8a8a0,0,true),1);", "if(PP.p.length)flatMesh(PP,MAT_PATH,1);")
ground = sub(ground, "for(const e of EDGES){stripAlong(R,", "for(const e of TE){stripAlong(R,")
ground = sub(ground, "flatMesh(R,GROUND.road=groundMat(asphaltTex,0,0,true),1);", "if(R.p.length)flatMesh(R,GROUND.road||(GROUND.road=groundMat(asphaltTex,0,0,true)),1);")
ground = sub(ground, "flatMesh(PZ,new THREE.MeshLambertMaterial({map:plazaTex,emissive:0x2a1022,side:THREE.DoubleSide,polygonOffset:true,polygonOffsetFactor:-.5,polygonOffsetUnits:-.5,depthFunc:THREE.LessDepth}),2);",
             "if(PZ.p.length)flatMesh(PZ,MAT_PLAZA,2);")
ground = sub(ground, "  for(const e of EDGES){\n    const ia=", "  for(const e of TE){\n    const ia=")
ground = sub(ground, "flatMesh(Y,lm(0xe9c46a),4);flatMesh(Wt,lm(0xd8d2d8),4);flatMesh(C,lm(0x8a8294),4);flatMesh(Z,lm(0xcfc8d4),4);",
             "if(Y.p.length)flatMesh(Y,MAT_LINE.y,4);if(Wt.p.length)flatMesh(Wt,MAT_LINE.w,4);if(C.p.length)flatMesh(C,MAT_LINE.c,4);if(Z.p.length)flatMesh(Z,MAT_LINE.z,4);")

# 건물: 칸의 건물만, 파리 돌 벽과 아연 지붕, 옥상 물탱크 없음, 개선문
building = sub(building, "let neonLeft=70;", "let neonLeft=3;")
building = sub(building, "for(const b of BLDS){", "for(const b of TB){if(++YN%40===0){CUR=window.__scene;yield 'bld';CUR=G;CURK=K}if(b.code===3&&b.h>40){parisArch(b);continue}")
building = sub(building, "const mat=b.lm&&b.lm.cathedral?stoneMat:b.lm&&b.lm.mat==='brick'?brickMats[0]:h<25?pick(brickMats):h>110&&R()<.6?pick(glassMats):pick(cityMats);",
               "const mat=b.code===1||b.code===2?stoneMat:pick(parisMats);")
building = sub(building, "const W=buf(mat),RF=buf(roofMat);", "const W=buf(mat),RF=buf(b.code===1?spireMat:zincMat);")
building = sub(building, "if(h<=45&&h>=10&&R()<.35&&inPoly(P,cx,cz)){", "if(false){")
building = sub(building, "scene.add(new THREE.Mesh(g,m))}", "CUR.add(new THREE.Mesh(g,m))}")

# 가로수·가로등·거리 소품·묶기: 칸 안의 것만
rest = sub(rest, "  for(let k=0;k<4500;k++){const x=rr(PARK.x0,PARK.x1)", "  for(let k=0;k<0;k++){const x=rr(PARK.x0,PARK.x1)")
rest = sub(rest, "for(const p of PARKP)for(let i=1;", "for(const p of TP)for(let i=1;")
rest = sub(rest, "  for(const e of EDGES){if(e.cls!==2)continue;", "  for(const e of TDE){if(e.w<14)continue;")
rest = sub(rest, "  for(const e of EDGES){let sd=R()<.5?1:-1;", "  for(const e of TDE){let sd=R()<.5?1:-1;")
rest = sub(rest, "const SN=[...new Set(DEDGES.map(e=>e.name))]", "const SN=[...new Set(TE.map(e=>e.name).concat(TN.flatMap(n=>n.e.map(e=>e.name))))]")
rest = sub(rest, "for(const N0 of DNODES){", "for(const N0 of TN){")
rest = sub(rest, "const steams=[];", "")
for lab,mark in (("'trees'","/* 가로수·공원 나무 */"),("'lamps'","/* 가로등 인스턴싱"),("'props'","/* 맨해튼 거리 소품"),("'bake'","/* 도시의 움직이지 않는 물체")):
    rest = sub(rest, mark, "CUR=window.__scene;yield "+lab+";CUR=G;CURK=K;\n"+mark)
rest = sub(rest, "(function bakeStatics(){", "{")
rest = sub(rest, "  for(const o of scene.children){\n    if(!o.isMesh", "  for(const o of [...scene.children]){if(++YN%60===0){CUR=window.__scene;yield 'bake';CUR=G;CURK=K}\n    if(!o.isMesh")
rest = sub(rest, "  for(const b of groups.values()){", "  for(const b of groups.values()){if(++YN%12===0){CUR=window.__scene;yield 'bake2';CUR=G;CURK=K}")
_i = rest.rindex("})();"); rest = rest[:_i] + "}" + rest[_i+5:]
rest = sub(rest, "for(const N0 of TN){", "for(const N0 of TN){if(++YN%25===0){CUR=window.__scene;yield 'props';CUR=G;CURK=K}")
rest = sub(rest, "for(let k=0;k<26;k++){   // 맨홀과 증기", "for(let k=0;k<0;k++){   // 맨홀과 증기 (파리판 없음)")
rest = sub(rest, "TILED=new Set([...cityMats,", "TILED=new Set([...parisMats,zincMat,...cityMats,")
# 가로등 재질은 한 번만 만들어 모든 칸이 같이 쓴다(시간대에 따라 밝기가 바뀌는 재질)
rest = sub(rest, "const poleM=new THREE.MeshLambertMaterial({color:0x2c2635}),headM=new THREE.MeshBasicMaterial({color:0xffe2b8}),\n    poolM=new THREE.MeshBasicMaterial({map:texGlow,color:0xff9a5c,transparent:true,opacity:.42,blending:THREE.AdditiveBlending,depthWrite:false});",
  "const poleM=LAMPS.pole||(LAMPS.pole=new THREE.MeshLambertMaterial({color:0x2c2635})),headM=LAMPS.head||new THREE.MeshBasicMaterial({color:0xffe2b8}),\n    poolM=LAMPS.pool||new THREE.MeshBasicMaterial({map:texGlow,color:0xff9a5c,transparent:true,opacity:.42,blending:THREE.AdditiveBlending,depthWrite:false});")
# 녹지 안 나무(숲 'Bois'): 넓이에 따라 몇 그루
rest = sub(rest, "/* 가로수·공원 나무 */", """// 파리판: 녹지 안에 나무
  for(const f of TV){const P=[];let x0=1e9,z0=1e9,x1=-1e9,z1=-1e9;for(let i=0;i<f.length;i+=2){const x=f[i]/10,z=f[i+1]/10;P.push([x,z]);x0=Math.min(x0,x);x1=Math.max(x1,x);z0=Math.min(z0,z);z1=Math.max(z1,z)}
    const n=Math.min(60,Math.floor((x1-x0)*(z1-z0)/260));for(let k=0;k<n;k++){const x=rr(x0,x1),z=rr(z0,z1);if(!inPoly(P,x,z)||inBuilding(x,z,1.5)||roadDepth(ROAD_Q,x,z,_road).d>-1.5)continue;palms.push({x,z,h:rr(3.2,5.5),y:0,big:1})}}
/* 가로수·공원 나무 */""")

tile_fn = """
/* ---------- 파리판: 칸(500m) 단위로 도시를 만들고 지운다 ---------- */
const MAT_PATH=groundMat(walkTex,0xc8b898,0,true),MAT_PLAZA=new THREE.MeshLambertMaterial({map:plazaTex,emissive:0x2a1022,side:THREE.DoubleSide,polygonOffset:true,polygonOffsetFactor:-.5,polygonOffsetUnits:-.5,depthFunc:THREE.LessDepth});
const MAT_LINE=(()=>{const lm=c=>new THREE.MeshBasicMaterial({color:c,side:THREE.DoubleSide,polygonOffset:true,polygonOffsetFactor:-2,polygonOffsetUnits:-2});return {y:lm(0xe9e4d8),w:lm(0xd8d2d8),c:lm(0x8a8294),z:lm(0xcfc8d4)}})();
// 오스만 양식 크림색 돌 벽(창문 줄), 아연 지붕
const parisMats=[windowMat('#b9a58a',WARM,.36,31),windowMat('#c4b294',WARM,.32,32),windowMat('#a8977e',WARM,.4,33),windowMat('#bfae92',MIX,.34,34)];
const zincMat=new THREE.MeshLambertMaterial({color:0x4a5260});
GROUND.walk=new THREE.MeshLambertMaterial({map:walkTex,side:THREE.DoubleSide});GROUND.road=groundMat(asphaltTex,0,0,true);GROUND.grass=groundMat(grassTex,0xffffff,0x061008);
function parisArch(b){   // 개선문: 네 기둥, 위 덩어리, 처마
  let best=0,ang=0;const P=b.pts;for(let i=0;i<P.length;i++){const a=P[i],c=P[(i+1)%P.length],l=Math.hypot(c[0]-a[0],c[1]-a[1]);if(l>best){best=l;ang=Math.atan2(c[1]-a[1],c[0]-a[0])}}
  const ca=Math.cos(-ang),sa=Math.sin(-ang);let u0=1e9,u1=-1e9,v0=1e9,v1=-1e9;for(const p of P){const u=p[0]*ca-p[1]*sa,v=p[0]*sa+p[1]*ca;u0=Math.min(u0,u);u1=Math.max(u1,u);v0=Math.min(v0,v);v1=Math.max(v1,v)}
  const g=new THREE.Group(),w=u1-u0,d=v1-v0,h=b.h,cu=(u0+u1)/2,cv=(v0+v1)/2;
  const bx=(sx,sy,sz,px,py,pz)=>{const m=new THREE.Mesh(new THREE.BoxGeometry(sx,sy,sz),stoneMat);m.position.set(px,py,pz);g.add(m)};
  const pw=w*.3,pd=d*.3,ah=h*.62;for(const a of[-1,1])for(const c of[-1,1])bx(pw,ah,pd,a*(w-pw)/2,ah/2,c*(d-pd)/2);
  bx(w,h-ah,d,0,ah+(h-ah)/2,0);bx(w*1.04,2,d*1.04,0,h-6,0);
  const cc=Math.cos(ang),ss=Math.sin(ang);g.position.set(cu*cc-cv*ss,0,cu*ss+cv*cc);g.rotation.y=-ang;CUR.add(g)}
function* buildCityTile(K,TB,TV){
  const [ti,tj]=K.split(',').map(Number),TR={x0:ti*TSZ,z0:tj*TSZ,x1:(ti+1)*TSZ,z1:(tj+1)*TSZ};
  const G=new THREE.Group(),scene=G;CUR=G;CURK=K;
  const TE=EDGES.filter(e=>e.tk===K),TDE=TE.filter(e=>e.drive),TN=DNODES.filter(n=>n.tk===K),TP=PARKP.filter(p=>p.tk===K),palms=[];
  let YN=0;
  try{
""" + ground + "\n  CUR=window.__scene;yield 'ground';CUR=G;CURK=K;\n" + building + "\n  CUR=window.__scene;yield 'bld';CUR=G;CURK=K;\n" + rest + """
  }finally{CUR=window.__scene;CURK=null}
  return G}
window.__bct=buildCityTile;
window.__scene=scene;
const steams=[];
const CITY={data:new Map(),built:new Map(),pend:new Set(),queue:[],t:0,max:0,last:0,mmDirty:false};
function cityNear(x,z,r){const out=[];const i0=Math.floor((x-r)/TSZ),i1=Math.floor((x+r)/TSZ),j0=Math.floor((z-r)/TSZ),j1=Math.floor((z+r)/TSZ);
  for(let i=i0;i<=i1;i++)for(let j=j0;j<=j1;j++){const k=i+','+j;if(MT.tiles[k]===undefined)continue;
    const mx=clamp(x,i*TSZ,(i+1)*TSZ),mz=clamp(z,j*TSZ,(j+1)*TSZ);if(Math.hypot(mx-x,mz-z)<r)out.push(k)}return out}
function cityDispose(K){const G=CITY.built.get(K);if(!G)return;scene.remove(G);
  G.traverse(o=>{if(o.geometry&&o.geometry.dispose)o.geometry.dispose();if(o.isInstancedMesh&&o.dispose)o.dispose();
    const ms=o.material?Array.isArray(o.material)?o.material:[o.material]:[];for(const m of ms)if(m.userData.tile===K){if(m.map)m.map.dispose();m.dispose()}});
  for(let i=FAR_CULL.length-1;i>=0;i--)if(FAR_CULL[i].tk===K)FAR_CULL.splice(i,1);
  CITY.built.delete(K)}
function streamCity(x,z){
  const want=new Set(cityNear(x,z,1000)),build=new Set(cityNear(x,z,560));
  for(const k of want)if(!CITY.data.has(k)&&!CITY.pend.has(k)){CITY.pend.add(k);
    fetch('tiles/t_'+k.replace(',','_')+'.json').then(r=>r.json()).then(t=>{CITY.pend.delete(k);
      const B=t.b.map(r=>({h:r[0]/10,code:r[1],pts:polyOf(r.slice(2))}));for(const b of B)bldAdd(b);CITY.data.set(k,{B,V:t.v});CITY.mmDirty=true})
      .catch(()=>{CITY.pend.delete(k);setTimeout(()=>{},0)})}
  for(const [k,d] of CITY.data)if(!cityNear(x,z,1300).includes(k)){cityDispose(k);for(const b of d.B)bldRemove(b);CITY.data.delete(k)}
  for(const k of [...CITY.built.keys()])if(!cityNear(x,z,720).includes(k))cityDispose(k);
  CITY.queue=[...build].filter(k=>!CITY.built.has(k)&&CITY.data.has(k)&&!(CITY.job&&CITY.job.k===k)).sort((a,b)=>{const c=k=>{const [i,j]=k.split(',').map(Number);return Math.hypot((i+.5)*TSZ-x,(j+.5)*TSZ-z)};return c(a)-c(b)});
}
function pumpCity(){const t0=performance.now();
  while(performance.now()-t0<7){
    if(!CITY.job){const k=CITY.queue.shift();if(!k)return;if(CITY.built.has(k)||!CITY.data.has(k))continue;const d=CITY.data.get(k);
      CITY.job={k,m0:new THREE.MeshBasicMaterial().id,gen:buildCityTile(k,d.B,d.V),tt:0}}
    const J=CITY.job,s0=performance.now();let r;
    try{r=J.gen.next()}catch(e){console.error(e);CITY.job=null;continue}
    const sl=performance.now()-s0;J.tt+=sl;CITY.slice=Math.max(CITY.slice||0,sl);const lb=J.lab||'start';CITY.sl=CITY.sl||{};CITY.sl[lb]=Math.max(CITY.sl[lb]||0,sl);J.lab=r&&r.value;
    if(r.done){const G=r.value;CITY.job=null;
      G.traverse(o=>{const ms=o.material?Array.isArray(o.material)?o.material:[o.material]:[];for(const m of ms)if(m.id>J.m0&&!m.userData.src)m.userData.tile=J.k});
      if(!CITY.data.has(J.k)){CURK=null;CITY.built.set(J.k,G);cityDispose(J.k);continue}
      scene.add(G);CITY.built.set(J.k,G);CITY.last=J.tt;CITY.max=Math.max(CITY.max,J.tt)}}}
window.__city=CITY;
// 센강과 연못 (지도 전체, 몇 개 안 됨)
{const wm=new THREE.MeshLambertMaterial({color:0x2c4a63,emissive:0x0a1420,side:THREE.DoubleSide,polygonOffset:true,polygonOffsetFactor:-.8,polygonOffsetUnits:-.8,depthFunc:THREE.LessDepth});
  const open=r=>{const q=polyOf(r);if(q.length>1&&q[0][0]===q[q.length-1][0]&&q[0][1]===q[q.length-1][1])q.pop();return q};
  const pos=[];for(const poly of MT.water){const ring=open(poly[0]),holes=poly.slice(1).map(open);let tri;
    try{tri=THREE.ShapeUtils.triangulateShape(ring.map(q=>new THREE.Vector2(q[0],q[1])),holes.map(h=>h.map(q=>new THREE.Vector2(q[0],q[1]))))}catch(e){continue}
    const all=ring.concat(...holes);for(const t of tri)for(const k of t)pos.push(all[k][0],.012,all[k][1])}
  const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(pos,3));g.computeVertexNormals();const m=new THREE.Mesh(g,wm);m.renderOrder=2;scene.add(m)}
// 에펠탑: 네 다리, 아치, 전망대 두 층, 첨탑 (격자 무늬)
{const [ex,ez]=[MT.eiffel[0]/10,MT.eiffel[1]/10],grp=new THREE.Group();
  const [c,x]=cnv(64,64);x.clearRect(0,0,64,64);x.strokeStyle='#fff';x.lineWidth=5;x.strokeRect(0,0,64,64);x.lineWidth=3;x.beginPath();x.moveTo(0,0);x.lineTo(64,64);x.moveTo(64,0);x.lineTo(0,64);x.stroke();
  const lt=new THREE.CanvasTexture(c);lt.wrapS=lt.wrapT=THREE.RepeatWrapping;
  const m=new THREE.MeshLambertMaterial({map:lt,transparent:true,alphaTest:.4,side:THREE.DoubleSide,color:0x8a6248,emissive:0x5a3010,emissiveIntensity:.5}),sol=new THREE.MeshLambertMaterial({color:0x6e4e3a,emissive:0x3a1e0a,emissiveIntensity:.5});
  const uvr=(g,a,b)=>{const uv=g.attributes.uv;for(let i=0;i<uv.count;i++)uv.setXY(i,uv.getX(i)*a,uv.getY(i)*b);return g};
  const frust=(r0,r1,y0,y1,rep)=>{const g=uvr(new THREE.CylinderGeometry(r1,r0,y1-y0,4,1,true).rotateY(Math.PI/4),4,rep),me=new THREE.Mesh(g,m);me.position.y=(y0+y1)/2;grp.add(me)};
  for(const a of[-1,1])for(const b of[-1,1]){const leg=new THREE.Group(),me=new THREE.Mesh(uvr(new THREE.CylinderGeometry(6,9,62,4,1,true).rotateY(Math.PI/4),2,5),m);me.position.y=31;leg.add(me);leg.position.set(a*48,0,b*48);leg.rotation.set(-b*.5,0,a*.5);grp.add(leg)}
  const deck=(sz,y)=>{const d=new THREE.Mesh(new THREE.BoxGeometry(sz,4,sz),sol);d.position.y=y;grp.add(d)};
  deck(70,58);frust(30,20,58,116,6);deck(42,116);frust(17,5,116,250,14);frust(5,3,250,276,3);deck(12,276);
  const sp=new THREE.Mesh(new THREE.CylinderGeometry(.5,1.2,24,6),sol);sp.position.y=288;grp.add(sp);
  for(let r=0;r<4;r++){const t=new THREE.Mesh(new THREE.TorusGeometry(38,2,6,20,Math.PI),sol);t.position.set([0,41,0,-41][r],18,[41,0,-41,0][r]);t.rotation.y=r*Math.PI/2;grp.add(t)}
  const bc=new THREE.Mesh(new THREE.SphereGeometry(1.6,10,8),new THREE.MeshBasicMaterial({color:0xfff2c0}));bc.position.y=300;grp.add(bc);
  grp.position.set(ex,0,ez);grp.rotation.y=-.73;scene.add(grp);
  window.__eiffel=grp}
"""
anchor = "/* ---------- 맨해튼 현지 시간과 날씨 ---------- */"
rep(anchor, tile_fn + "\n/* ---------- 파리 현지 시간과 날씨 ---------- */")

rep("for(const m of [...cityMats,...brickMats,...glassMats])m.emissiveIntensity", "for(const m of [...parisMats,...cityMats,...brickMats,...glassMats])m.emissiveIntensity")

# ---------- 미니맵: 차 주변 1.4km ----------
rep("\n/* ---------- 건물 ---------- */", """
// 미니맵 원본: 차 주변 1.4km만 (1m = MPX 픽셀). 300m 넘게 움직이거나 새 칸이 들어오면 다시 그린다
let MPX=.8,MX0=0,MZ0=0;const MW=1400,MH=1400,MMC={x:1e9,z:1e9,t:0};
const [mcan,mg]=cnv(Math.ceil(MW*MPX),Math.ceil(MH*MPX));
function mmRedraw(cx,cz){MX0=cx-MW/2;MZ0=cz-MH/2;MMC.x=cx;MMC.z=cz;
  const P=(x,z)=>[(x-MX0)*MPX,(z-MZ0)*MPX],inW=(x,z,m)=>x>MX0-m&&x<MX0+MW+m&&z>MZ0-m&&z<MZ0+MH+m;
  mg.fillStyle='#16111f';mg.fillRect(0,0,mcan.width,mcan.height);
  mg.fillStyle='#2a2238';mg.fillRect(...P(VIEW.x0,VIEW.z0),(VIEW.x1-VIEW.x0)*MPX,(VIEW.z1-VIEW.z0)*MPX);
  const poly=(pts,col)=>{mg.fillStyle=col;mg.beginPath();pts.forEach((q,i)=>{const [x,y]=P(q[0],q[1]);i?mg.lineTo(x,y):mg.moveTo(x,y)});mg.closePath();mg.fill()};
  for(const w of MT.water){mg.fillStyle='#22405a';mg.beginPath();for(const r of w){const pts=polyOf(r);pts.forEach((q,i)=>{const [x,y]=P(q[0],q[1]);i?mg.lineTo(x,y):mg.moveTo(x,y)});mg.closePath()}mg.fill('evenodd')}
  for(const [k,d] of CITY.data)for(const f of d.V){const pts=[];for(let i=0;i<f.length;i+=2)pts.push([f[i]/10,f[i+1]/10]);if(inW(pts[0][0],pts[0][1],300))poly(pts,'#244a3a')}
  const line=(pts,w,col)=>{mg.strokeStyle=col;mg.lineWidth=w*MPX;mg.lineCap='round';mg.lineJoin='round';mg.beginPath();pts.forEach((q,i)=>{const [x,y]=P(q[0],q[1]);i?mg.lineTo(x,y):mg.moveTo(x,y)});mg.stroke()};
  for(const p of PARKP)if(inW(p.pts[0][0],p.pts[0][1],200))line(p.pts,p.w,'#35604c');
  for(const e of EDGES)if(inW(e.mid.x,e.mid.z,e.len))line(e.pts,e.w,e.drive?'#5a5270':'#3c3550');
  for(const [k,d] of CITY.data)for(const b of d.B)if(inW(b.bb[0],b.bb[1],50))poly(b.pts,'#1d1729');
}

/* ---------- 건물 ---------- */""")
rep("  mini.drawImage(mcan,MX0-act.x,MZ0-act.z,MW,MH);",
    "  if(Math.hypot(act.x-MMC.x,act.z-MMC.z)>300||(CITY.mmDirty&&performance.now()-MMC.t>1500)){CITY.mmDirty=false;MMC.t=performance.now();mmRedraw(act.x,act.z)}\n"
    "  mini.drawImage(mcan,MX0-act.x,MZ0-act.z,MW,MH);")
rep("for(const [d,e,p] of cand){if(seen.has(e.name)||n>=5)continue;", "for(const [d,e,p] of cand){if(!e.name||seen.has(e.name)||n>=5)continue;")
rep("for(const e of DEDGES){const s0=projS(e,act.x,act.z)", "for(const e of DEDGES){if(Math.abs(e.mid.x-act.x)>e.len/2+140||Math.abs(e.mid.z-act.z)>e.len/2+140)continue;const s0=projS(e,act.x,act.z)")

# ---------- 명소 ----------
lm_old = s[s.index("const LANDMARKS=["):s.index("for(const lm of LANDMARKS){if(lm.big&&!lm.ball)continue;")]
s = s.replace(lm_old, """const LANDMARKS=[
  ['ARC DE TRIOMPHE',2.29502,48.87378,{big:1}],['EIFFEL TOWER',2.29452,48.85826,{big:1}],['LOUVRE',2.3376,48.8606,{big:1}],['NOTRE-DAME',2.3499,48.8530,{big:1}],
  ['PLACE DE LA CONCORDE',2.3212,48.8656,{mm:'CONCORDE'}],['GRAND PALAIS',2.3125,48.8661,{}],['LES INVALIDES',2.3125,48.8556,{mm:'INVALIDES'}],['MADELEINE',2.3245,48.8700,{}],
  ["OPÉRA GARNIER",2.3317,48.8720,{mm:'OPÉRA'}],['TUILERIES',2.3270,48.8635,{park:1,big:1}],['CHAMPS-ÉLYSÉES',2.3070,48.8698,{}],["MUSÉE D'ORSAY",2.3266,48.8600,{mm:'ORSAY'}],
  ['TROCADÉRO',2.2890,48.8620,{}],['PONT NEUF',2.3413,48.8571,{}],['PALAIS ROYAL',2.3372,48.8637,{}]].map(([n,lo,la,o])=>{const [x,z]=LL(lo,la);return Object.assign({n,x,z},o)});
""")
rep("$('#loc').innerHTML=(t||'Midtown')+(ln?'<small>near '+(ln.n==='MoMA'?'MoMA':ln.n.replace(/\\b([A-Z])([A-Z\\.']+)/g,(m,a,b)=>a+b.toLowerCase()))+'</small>':'')",
    "$('#loc').innerHTML=(t||'Paris')+(ln?'<small>near '+ln.n.toLowerCase().replace(/(^|[\\s\\-'])(\\S)/g,(m,a,b)=>a+b.toUpperCase())+'</small>':'')")

# ---------- 차·행인·미션: 차 주변 도로에서 고른다 ----------
rep("function randEdge(){let r=Math.random()*WSUM;for(const e of DEDGES){r-=e.wt;if(r<=0)return e}return DEDGES[0]}",
    "let NEAR_E=null,NEAR_T=-1e9,NEAR_S=0;\n"
    "function randEdge(){const now=performance.now();if(!NEAR_E||now-NEAR_T>1500){NEAR_T=now;const c=(typeof act!=='undefined'&&act)||player,cx=c.x,cz=c.z;\n"
    "  NEAR_E=DEDGES.filter(e=>Math.abs(e.mid.x-cx)<450&&Math.abs(e.mid.z-cz)<450);if(NEAR_E.length<5)NEAR_E=DEDGES;NEAR_S=NEAR_E.reduce((a,e)=>a+e.wt,0)}\n"
    "  let r=Math.random()*NEAR_S;for(const e of NEAR_E){r-=e.wt;if(r<=0)return e}return NEAR_E[0]}")
rep("const e=Math.random()<.35?pick(TS_EDGES,Math.random):randEdge(),", "const e=randEdge(),")
rep("function nearestDNode(x,z){let b=DNODES[0],bd=1e18;for(const n of DNODES){", "function nearestDNode(x,z){let b=DNODES[0],bd=1e18;for(const n of DNODES){if(Math.abs(n.x-x)>400||Math.abs(n.z-z)>400)continue;")


# ---------- 길 찾기: 교차로가 많아(약 3천) 우선순위 큐로 ----------
rep("function nearestDNode(x,z){", "class MinHeap{constructor(){this.i=[];this.v=[];this.n=0}push(id,val){const I=this.i,V=this.v;let k=this.n++;I[k]=id;V[k]=val;while(k>0){const p=(k-1)>>1;if(V[p]<=V[k])break;[I[p],I[k]]=[I[k],I[p]];[V[p],V[k]]=[V[k],V[p]];k=p}}\n"
    "  pop(){const I=this.i,V=this.v,r=[I[0],V[0]];this.n--;if(this.n>0){I[0]=I[this.n];V[0]=V[this.n];let k=0;for(;;){const l=2*k+1,q=l+1;let m=k;if(l<this.n&&V[l]<V[m])m=l;if(q<this.n&&V[q]<V[m])m=q;if(m===k)break;[I[m],I[k]]=[I[k],I[m]];[V[m],V[k]]=[V[k],V[m]];k=m}}return r}}\n"
    "function nearestDNode(x,z){")
rep("for(;;){let u=-1,ud=1e9;for(const n of DNODES)if(!done[n.id]&&D[n.id]<ud){ud=D[n.id];u=n.id}if(u<0)break;done[u]=1;",
    "const H=new MinHeap();for(let i=0;i<D.length;i++)if(D[i]<1e8)H.push(i,D[i]);for(;;){let u=-1,ud=1e9;while(H.n){const [id,dv]=H.pop();if(!done[id]&&dv<=D[id]+1e-3){u=id;ud=dv;break}}if(u<0)break;done[u]=1;", 2)
rep("if(nd<D[v])D[v]=nd}}", "if(nd<D[v]){D[v]=nd;H.push(v,nd)}}}", 2)
rep("for(;;){let u=-1,ud=1e18;for(const n of DNODES)if(!done[n.id]&&D[n.id]<ud){ud=D[n.id];u=n.id}if(u<0)break;done[u]=1;",
    "const H=new MinHeap();for(let i=0;i<N;i++)if(D[i]<1e17)H.push(i,D[i]);for(;;){let u=-1,ud=1e18;while(H.n){const [id,dv]=H.pop();if(!done[id]&&dv<=D[id]){u=id;ud=dv;break}}if(u<0)break;done[u]=1;")
rep("if(nd<D[v]){D[v]=nd;prev[v]=u;pe[v]=e}}}", "if(nd<D[v]){D[v]=nd;prev[v]=u;pe[v]=e;H.push(v,nd)}}}")
# 같은 길 위에 목적지가 있을 때 네비가 오류를 내던 것 (맨해튼판에도 있는 문제)
rep("if(e0===e1)return [[act.x,act.z],[tx,tz]];", "if(e0===e1)return {pts:[[act.x,act.z],[tx,tz]],chain:[]};")

# ---------- 시작 자리: 샹젤리제, 개선문 쪽 ----------
e7 = s[s.index("{const e7=DEDGES.filter(e=>e.name==='7 AVE')"):]
e7 = e7[:e7.index("\n")]
s = s.replace(e7, "{const AT=(new URLSearchParams(location.search).get('at')||'').split(',').map(Number),[sx,sz]=AT.length===2&&AT.every(isFinite)?LL(AT[0],AT[1]):LL(2.2990,48.8724),e7=DEDGES.filter(e=>(AT.length===2||e.name==='Avenue des Champs Élysées')&&e.len>30).sort((a,b)=>Math.hypot(a.mid.x-sx,a.mid.z-sz)-Math.hypot(b.mid.x-sx,b.mid.z-sz))[0]||DEDGES[0];")
rep("camera.position.set(TSQ.x+Math.sin(a)*150,70,TSQ.z+Math.cos(a)*150);camera.lookAt(TSQ.x,10,TSQ.z);",
    "const [ox,oz]=LL(2.29502,48.87378);camera.position.set(ox+Math.sin(a)*150,70,oz+Math.cos(a)*150);camera.lookAt(ox,10,oz);")

# 미션 손님 자리 이름: 파리 동네로
rx(r"const PLACES=\[[^\]]*\];", "const PLACES=['the Marais','a Saint-Germain café','the Left Bank','Rue de Rivoli','Les Halles','a Montmartre studio','the Latin Quarter','Place Vendôme'];")

# ---------- 매 장면: 주변 칸 불러오기 ----------
rep("  camera.updateMatrixWorld();cullFar(camera);",
    "  CITY.t-=dt;if(CITY.t<=0){CITY.t=.25;const c=running?act:camera.position;streamCity(c.x,c.z)}pumpCity();\n"
    "  camera.updateMatrixWorld();cullFar(camera);")

os.makedirs('paris', exist_ok=True)
open(OUT, 'w', encoding='utf-8').write(s)
print('만듦:', OUT, len(s)//1024, 'KB')
