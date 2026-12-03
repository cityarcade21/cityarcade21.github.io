"""맨해튼 게임(index.html)을 읽어 파리판(paris/index.html)을 만든다.
사용: python3 tools/paris/make_paris_game.py   (저장소 맨 위에서)

맨해튼 쪽에서 차 조작·버튼·인물 등을 고친 뒤 이 스크립트를 다시 돌리면 파리판에도 반영된다.
바꿀 곳을 못 찾으면 멈추고 어느 부분인지 알려 준다(맨해튼 코드가 바뀌어 맞춰야 할 때).

파리판에서 달라지는 것
- 지도: cities/paris/map.js(도로 그래프 전체) + cities/paris/tiles/(500m 칸마다 건물·녹지), 도시 설정 cities/paris/city.js
- 도로 바닥, 건물, 가로수, 가로등, 거리 소품을 칸 단위로 만들고, 멀어지면 지운다
- 미니맵: 차 주변 1.4km만 그림 한 장에 그리고, 300m 넘게 움직이면 다시 그린다
- 다른 차·행인·미션 자리는 차 주변 450m 안의 도로에서 고른다
- 파리 시간과 날씨, 파리 명소, 에펠탑·개선문 모양
"""
import re, sys, os

SRC = 'index.html'
OUT = os.environ.get('OUT','paris/index.html')
s = open(SRC, encoding='utf-8').read()


# 엔진(맨해튼)이 2026-12-03 서울 작업에서 바뀐 두 곳을 예전 모양으로 되돌린 뒤 아래 바꾸기를 한다
# (파리판은 칸마다 표지판을 만들어서 이름표 그림을 처음에 한 번에 그리는 예전 방식이 맞다. ST_NAME은 아래에서 파리 것으로 바뀜)
ENGINE_BACK = [
    ("const ST_NAME=n=>!n?'':n==='AVE OF THE AMERICAS'?", "const ST_NAME=n=>n==='AVE OF THE AMERICAS'?"),
    ("  // 표지판에 실제로 쓰인 이름만 담는다(길 이름이 많은 도시에서 그림이 휴대폰 한도 4096px을 넘지 않게). 그림과 uv는 표지판을 다 세운 뒤 채운다\n  const SN=[],SNI=new Map(),SGS=[],cols=4;\n  const signAtlas=new THREE.MeshBasicMaterial({side:THREE.DoubleSide});\n  const signG=name=>{let i=SNI.get(name);if(i===undefined){i=SN.length;SN.push(name);SNI.set(name,i)}const g=new THREE.PlaneGeometry(2.3,.58);SGS.push([g,i]);return g};\n  const signDraw=()=>{const rows=Math.max(1,Math.ceil(SN.length/cols)),AH=Math.pow(2,Math.ceil(Math.log2(rows*64)));\n    const [ac,ax]=cnv(1024,AH);SN.forEach((name,i)=>{const ox=(i%cols)*256,oy=Math.floor(i/cols)*64;\n      ax.fillStyle=STY.street==='blue'?'#1b4f9c':'#0b6b3a';ax.fillRect(ox,oy,256,64);ax.strokeStyle='#fff';ax.lineWidth=STY.street==='blue'?2.5:4;ax.strokeRect(ox+4,oy+4,248,56);\n      ax.fillStyle='#fff';ax.font='bold 34px Arial,sans-serif';ax.textAlign='center';ax.textBaseline='middle';ax.fillText(ST_NAME(name),ox+128,oy+34,232)});\n    signAtlas.map=new THREE.CanvasTexture(ac);signAtlas.needsUpdate=true;\n    for(const [g,i] of SGS){const uv=g.attributes.uv,u0=(i%cols)/cols,v1=1-Math.floor(i/cols)*64/AH,v0=v1-64/AH;\n      for(let k=0;k<uv.count;k++)uv.setXY(k,u0+uv.getX(k)/cols,v0+uv.getY(k)*(v1-v0));uv.needsUpdate=true}};\n", "  const SN=[...new Set(DEDGES.map(e=>e.name))],cols=4,rows=Math.ceil(SN.length/cols),AH=Math.pow(2,Math.ceil(Math.log2(rows*64)));\n  const [ac,ax]=cnv(1024,AH);SN.forEach((name,i)=>{const ox=(i%cols)*256,oy=Math.floor(i/cols)*64;\n    ax.fillStyle='#0b6b3a';ax.fillRect(ox,oy,256,64);ax.strokeStyle='#fff';ax.lineWidth=4;ax.strokeRect(ox+4,oy+4,248,56);\n    ax.fillStyle='#fff';ax.font='bold 34px Arial,sans-serif';ax.textAlign='center';ax.textBaseline='middle';ax.fillText(ST_NAME(name),ox+128,oy+34,232)});\n  const signAtlas=new THREE.MeshBasicMaterial({map:new THREE.CanvasTexture(ac),side:THREE.DoubleSide});\n  const signG=name=>{const i=Math.max(0,SN.indexOf(name)),g=new THREE.PlaneGeometry(2.3,.58),uv=g.attributes.uv,u0=(i%cols)/cols,v1=1-Math.floor(i/cols)*64/AH,v0=v1-64/AH;\n    for(let k=0;k<uv.count;k++)uv.setXY(k,u0+uv.getX(k)/cols,v0+uv.getY(k)*(v1-v0));return g};\n"),
    ("  signDraw();\n", ""),
    ("for(const [d,e,p] of cand){if(!e.name||seen.has(e.name)", "for(const [d,e,p] of cand){if(seen.has(e.name)"),   # 아래 rx가 다시 같은 모양으로 고친다
]
for _o, _n in ENGINE_BACK:
    if s.count(_o) != 1: sys.exit(f'되돌릴 곳을 못 찾음: {_o[:90]!r}')
    s = s.replace(_o, _n)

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


def rx(pat, new, flags=0):
    """정규식으로 바꾼다(버전 숫자처럼 자주 바뀌는 곳)"""
    global s
    s2, n = re.subn(pat, new, s, count=1, flags=flags)
    if n != 1:
        sys.exit(f'바꿀 곳을 못 찾음(정규식): {pat[:90]!r}')
    s = s2


# ---------- 머리말, 파일 경로, 글자 ----------
# 도시마다 다른 글자·시간대·날씨 좌표·저장 키는 cities/paris/city.js(window.CITY)에 있다. 여기서는 경로만 바꾼다
rx(r'content="An open world driving game[^"]*"', 'content="An open world driving game through real central Paris, from the Arc de Triomphe to Notre-Dame, in live Paris time and weather"')
rx(r'<title>[^<]*</title>', '<title>City Arcade: Paris</title>')
# 버전 번호는 배포 세션만 붙인다: 번호는 건드리지 않고 '시험판'이라고만 표시
rep("CITY.label+' · PROTOTYPE '+VERSION", "CITY.label+' · TEST BUILD · BASED ON '+VERSION")
rep('<script src="lib/three.min.js"></script>', '<script src="../lib/three.min.js"></script>')
rep('<script src="lib/GLTFLoader.js"></script>', '<script src="../lib/GLTFLoader.js"></script>')
if '<!--CITY-LOAD-->' in s:   # 본판이 ?city= 로 도시를 고르게 바뀐 뒤(Dev 세션): 고르는 부분을 통째로 파리 파일로
    rx(r'<!--CITY-LOAD-->.*?<!--/CITY-LOAD-->', '<script src="../cities/paris/city.js?v=1"></script>\n<script src="../cities/paris/map.js?v=1"></script>', re.S)
else:
    rx(r'<script src="cities/manhattan/city\.js(\?v=[0-9]+)?"></script>', '<script src="../cities/paris/city.js?v=1"></script>')
    rx(r'<script src="cities/manhattan/map\.js(\?v=[0-9]+)?"></script>', '<script src="../cities/paris/map.js?v=1"></script>')
rep("'sfx/", "'../sfx/", 0)
rep("'solmare-best'", "'paris-best'", 0)
rep("'md-resume'", "'pd-resume'", 0)

# ---------- 도시 규격 ----------
# VIEW 여백: 0.27부터 본판도 -110이라 바꿀 것 없음
# 타임스스퀘어가 없으므로 멀리 치워 둔다(관련 기능이 모두 꺼진다)
rep("return {x:x/n,z:z/n,z0,z1}})();", "return n?{x:x/n,z:z/n,z0,z1}:{x:1e6,z:1e6,z0:1e6,z1:1e6}})();")
# 경위도 -> 게임 좌표(m): 엔진의 LL을 그대로 쓴다(ENGINE_PLAN 4단계, 파리는 map.js origin·rot 0이라 city.js에 geo가 없어도 됨)
if "const LL=(()=>" not in s: sys.exit("엔진에 LL 함수가 없습니다(index.html). 엔진 4단계가 들어간 index.html로 돌리세요")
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
building = sub(building, "const mat=b.lm&&b.lm.dakota?dakotaMat:b.lm&&b.lm.cathedral?stoneMat:b.lm&&b.lm.mat==='brick'?brickMats[0]:h<25?pick(brickMats):h>110&&R()<.6?pick(glassMats):pick(cityMats);",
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
# 상점 불빛 번짐: 칸마다 그 칸 상점만, 재질은 모든 칸이 같이 쓴다(시간대에 따라 밝기가 바뀜)
rest = sub(rest, "  const mat=new THREE.MeshBasicMaterial({map:new THREE.CanvasTexture(c),transparent:true,opacity:.6,blending:THREE.AdditiveBlending,depthWrite:false,polygonOffset:true,polygonOffsetFactor:-3,polygonOffsetUnits:-3});LAMPS.spill=mat;",
               "  const mat=LAMPS.spill||(LAMPS.spill=new THREE.MeshBasicMaterial({map:new THREE.CanvasTexture(c),transparent:true,opacity:.6,blending:THREE.AdditiveBlending,depthWrite:false,polygonOffset:true,polygonOffsetFactor:-3,polygonOffsetUnits:-3}));")
rest = sub(rest, "TILED=new Set([...cityMats,", "TILED=new Set([...parisMats,zincMat,...cityMats,")
# 가로등 재질은 한 번만 만들어 모든 칸이 같이 쓴다(시간대에 따라 밝기가 바뀌는 재질)
rest = sub(rest, "const poleM=new THREE.MeshLambertMaterial({color:0x2c2635}),headM=new THREE.MeshBasicMaterial({color:0xffe2b8}),\n    poolM=new THREE.MeshBasicMaterial({map:texGlow,color:0xff9a5c,transparent:true,opacity:.42,blending:THREE.AdditiveBlending,depthWrite:false});",
  "const poleM=LAMPS.pole||(LAMPS.pole=new THREE.MeshLambertMaterial({color:0x2c2635})),headM=LAMPS.head||new THREE.MeshBasicMaterial({color:0xffe2b8}),\n    poolM=LAMPS.pool||new THREE.MeshBasicMaterial({map:texGlow,color:0xff9a5c,transparent:true,opacity:.42,blending:THREE.AdditiveBlending,depthWrite:false});")
# 녹지 안 나무(숲 'Bois'): 넓이에 따라 몇 그루
rest = sub(rest, "/* 가로수·공원 나무 */", """// 파리판: 녹지 안에 나무
  for(const f of TV){const P=[];let x0=1e9,z0=1e9,x1=-1e9,z1=-1e9;for(let i=0;i<f.length;i+=2){const x=f[i]/10,z=f[i+1]/10;P.push([x,z]);x0=Math.min(x0,x);x1=Math.max(x1,x);z0=Math.min(z0,z);z1=Math.max(z1,z)}
    const n=Math.min(60,Math.floor((x1-x0)*(z1-z0)/260));for(let k=0;k<n;k++){const x=rr(x0,x1),z=rr(z0,z1);if(!inPoly(P,x,z)||inBuilding(x,z,1.5)||roadDepth(ROAD_Q,x,z,_road).d>-1.5)continue;palms.push({x,z,h:rr(3.2,5.5),y:0,big:1})}}
/* 가로수·공원 나무 */""")

# 파리 소품(2026-12-03 승인): 기본으로 넣는다. PARIS_PROPS=0 이면 뺀다
PROPS = os.environ.get('PARIS_PROPS','1')=='1'
if PROPS:
    # ---------- 파리 거리 소품: 파란 법랑 거리 이름판(건물 벽), 짙은 초록 신호등, 갈색 말뚝, 기마르 메트로 입구, 모리스 기둥, 프랑스어 상점 간판 ----------
    rep("const names=['DELI & GROCERY','PIZZA','COFFEE','BAGELS','BOOKS','FLOWERS','JAZZ BAR','LAUNDROMAT','PHARMACY','NAIL SALON','RAMEN','THAI KITCHEN','DINER','BARBER','HARDWARE','WINE & LIQUOR',\n    'SUSHI','TACOS','BAKERY','DRY CLEANING','SHOES','ELECTRONICS','HALAL GRILL','JEWELRY','FITNESS','SAVINGS BANK','HOTEL','THEATER TICKETS','SOUVENIRS','DONUTS','STEAKHOUSE','OPTICAL'];",
        "const names=['BOULANGERIE','CAFÉ','BRASSERIE','PHARMACIE','LIBRAIRIE','FLEURISTE','BISTROT','TABAC','FROMAGERIE','PÂTISSERIE','CRÊPERIE','BOUCHERIE','CAVE À VINS','CHOCOLATIER','PARFUMERIE','BIJOUTERIE',\n    'HÔTEL','RESTAURANT','COIFFEUR','OPTICIEN','PRESSING','ÉPICERIE','BOUTIQUE','GALERIE','CAFÉ-BAR','TRAITEUR','CHAUSSURES','PAPETERIE','MAROQUINERIE','BANQUE','SALON DE THÉ','CINÉMA'];")
    rep("x.fillText('OPEN',56,bh+22)", "x.fillText('OUVERT',56,bh+22)")
    rep("const bands=['#7a1f2b','#1f4d3a','#22366b','#6b4a1f','#3d2a66','#7a3a1f','#1f5560','#4a4a52','#b8202e','#0f7a4a','#d8a21c','#e8e2d0','#101014','#c2185b','#2a6fb0','#5d2a12'];",
        "const bands=['#6b1a24','#1d3d2c','#1c2a4f','#2a2a2e','#4a1d2e','#123a30','#5a1a1a','#0f1a33','#7a5a1f','#1a3a2a','#3a2016','#e8e0c8','#101014','#4b0f1f','#203a5a','#2f2418'];")
    rep("const fonts=['900 19px \"Arial Black\",Impact,sans-serif','bold 21px Georgia,serif','bold 20px \"Courier New\",monospace','22px Impact,\"Arial Black\",sans-serif','italic bold 21px Georgia,serif','bold 19px Arial,sans-serif'];",
        "const fonts=['bold 21px Georgia,\"Times New Roman\",serif','italic bold 22px Georgia,serif','600 19px \"Didot\",Georgia,serif','bold 18px \"Gill Sans\",\"Trebuchet MS\",sans-serif','italic 22px Georgia,serif','bold 20px \"Times New Roman\",serif'];")
    # 거리 이름판: 짙은 초록 테두리 + 흰 선 + 파란 바탕, 위에 작은 글씨(AVENUE DES), 아래 큰 글씨(CHAMPS ÉLYSÉES)
    rest = sub(rest, "    ax.fillStyle='#0b6b3a';ax.fillRect(ox,oy,256,64);ax.strokeStyle='#fff';ax.lineWidth=4;ax.strokeRect(ox+4,oy+4,248,56);\n    ax.fillStyle='#fff';ax.font='bold 34px Arial,sans-serif';ax.textAlign='center';ax.textBaseline='middle';ax.fillText(ST_NAME(name),ox+128,oy+34,232)});",
      "    ax.fillStyle='#2b4a38';ax.fillRect(ox,oy,256,64);ax.fillStyle='#f2f2ec';ax.fillRect(ox+4,oy+4,248,56);ax.fillStyle='#1f3a7a';ax.fillRect(ox+7,oy+7,242,50);\n"
      "    const [pre,main]=PL_SPLIT(name);ax.fillStyle='#fff';ax.textAlign='center';ax.textBaseline='middle';ax.font='bold 12px Arial,sans-serif';ax.fillText(pre,ox+128,oy+17,226);ax.font='bold 27px \"Arial Narrow\",Arial,sans-serif';ax.fillText(main,ox+128,oy+40,230)});")
    _a = rest.index("  const B=c=>new THREE.MeshBasicMaterial({color:c}),L=(c,e)=>")
    _b = rest.index("  for(let k=0;k<0;k++){   // 맨홀과 증기")
    rest = rest[:_a] + r"""  const add=(g,m,x,y,z,ry)=>{const o=new THREE.Mesh(g,m);o.position.set(x,y,z);if(ry)o.rotation.y=ry;scene.add(o);return o};
      const PM=PARIS_PROPS(),plaqueG=name=>{const i=Math.max(0,SN.indexOf(name)),g=new THREE.PlaneGeometry(1.7,.425),uv=g.attributes.uv,u0=(i%cols)/cols,v1=1-Math.floor(i/cols)*64/AH,v0=v1-64/AH;
        for(let k=0;k<uv.count;k++)uv.setXY(k,u0+uv.getX(k)/cols,v0+uv.getY(k)*(v1-v0));return g};
      const walk=(x,z)=>roadDepth(ROAD_Q,x,z,_road).d<-.2&&!inBuilding(x,z,.3);
      let q=0;
      for(const N0 of TN){if(++YN%25===0){CUR=window.__scene;yield 'props';CUR=G;CURK=K}if(N0.e.length<3)continue;q++;
        // 거리 이름판: 길마다 모퉁이 건물 벽에 (길 쪽을 보게)
        for(const e of N0.e.slice().sort((a,b)=>b.hw-a.hw).slice(0,2)){if(!e.name||e.len<12)continue;
          const s=Math.min(7,e.len/2),p=edgeAt(e,e.a===N0.id?s:e.len-s),nx=-p.dz,nz=p.dx;
          for(const sd of (R()<.5?[1,-1]:[-1,1])){let hit=-1;for(let t=e.hw+.5;t<e.hw+12;t+=.6)if(inBuilding(p.x+nx*sd*t,p.z+nz*sd*t,0)){hit=t;break}
            if(hit<0)continue;const t=hit-.12;add(plaqueG(e.name),signAtlas,p.x+nx*sd*t,4.5,p.z+nz*sd*t,Math.atan2(-nx*sd,-nz*sd));PROPS_AT.push(['plaque',p.x+nx*sd*t,p.z+nz*sd*t,-nx*sd,-nz*sd]);break}}
        let ev=null,eh=null;for(const e of N0.e){const p=edgeAt(e,e.a===N0.id?1:e.len-1);if(Math.abs(p.dz)>Math.abs(p.dx)){if(!ev||e.hw>ev.hw)ev=e}else if(!eh||e.hw>eh.hw)eh=e}
        if(!ev||!eh)continue;
        let sx=R()<.5?1:-1,sz=R()<.5?1:-1,px,pz,ok=false;
        for(let t=0;t<4&&!ok;t++){if(t)[sx,sz]=t===1?[-sx,sz]:t===2?[-sx,-sz]:[sx,-sz];px=N0.x+sx*(ev.hw+.9);pz=N0.z+sz*(eh.hw+.9);ok=walk(px,pz)}
        if(!ok)continue;
        // 신호등: 짙은 초록 낮은 기둥, 검은 신호 상자, 아래에 작은 보조등
        if(ev.hw+eh.hw>9){const go=q%2===0;add(PM.poleG,PM.green,px,1.6,pz);add(PM.headG,PM.black,px,2.85,pz-sz*.16);add(PM.repG,PM.black,px,1.55,pz-sz*.12);
          for(const [y,c] of [[3.13,go?PM.dim.r:PM.lit.r],[2.85,PM.dim.a],[2.57,go?PM.lit.g:PM.dim.g]])add(PM.bulb,c,px,y,pz-sz*.3);
          for(const [y,c] of [[1.68,go?PM.dim.r:PM.lit.r],[1.42,go?PM.lit.g:PM.dim.g]])add(PM.bulbS,c,px,y,pz-sz*.2)}
        // 갈색 말뚝: 모퉁이 보도 가장자리를 따라
        for(let k=1;k<=4;k++){const bx=px-sx*k*1.4,bz=pz;if(!walk(bx,bz))break;add(PM.bolG,PM.brown,bx,.45,bz);add(PM.bolT,PM.brown,bx,.92,bz)}
        // 모리스 기둥(광고 기둥)
        if(q%9===4){const mx=N0.x+sx*(ev.hw+2.2),mz=N0.z+sz*(eh.hw+6);if(walk(mx,mz)&&!inBuilding(mx,mz,1.2)){add(PM.colG,PM.green,mx,1.4,mz);add(PM.posterG,PM.poster,mx,1.55,mz,R()*6);add(PM.domeG,PM.green,mx,2.85,mz);add(PM.finG,PM.green,mx,3.55,mz);PROPS_AT.push(['morris',mx,mz])}}
        // 기마르 메트로 입구
        if(q%5===0){const ux=N0.x+sx*(ev.hw+2.6),uz=N0.z+sz*(eh.hw+9);
          if(!inBuilding(ux,uz,2)&&roadDepth(ROAD_Q,ux,uz,_road).d<-1.2){
            for(const e of [-.9,.9])add(PM.railL,PM.iron,ux+e,.5,uz);add(PM.railB,PM.iron,ux,.5,uz+sz*1.7);add(PM.holeG,PM.hole,ux,.03,uz);
            for(const e of [-.9,.9]){const po=add(PM.postG,PM.iron,ux+e,1.5,uz-sz*1.7);po.rotation.z=-e*.12;add(PM.lampG,PM.lamp,ux+e*.72,3.05,uz-sz*1.7)}
            add(PM.metroG,PM.metro,ux,2.55,uz-sz*1.72,sz>0?Math.PI:0);PROPS_AT.push(['metro',ux,uz,0,-sz])}}
      }
    """ + rest[_b:]
    rest = sub(rest, "const steams=[];", "", 0) if "const steams=[];" in rest else rest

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
// 거리 이름판 글자 나누기: 'Avenue des Champs Élysées' -> ['AVENUE DES','CHAMPS ÉLYSÉES']
const PL_SPLIT=n=>{const w=(n||'').split(' ');let i=1;while(i<w.length-1&&/^(de|des|du|la|le|les|d'|l'|aux|à|au)$/i.test(w[i]))i++;
  if(i<w.length&&/^(d'|l')/i.test(w[i])&&i<w.length-1){}return [w.slice(0,i).join(' ').toUpperCase(),w.slice(i).join(' ').toUpperCase()||w[0].toUpperCase()]};
const PROPS_AT=window.__props=[];   // 시험용: 소품 자리
let _PP=null;function PARIS_PROPS(){if(_PP)return _PP;
  const B=c=>new THREE.MeshBasicMaterial({color:c}),L=(c,e)=>new THREE.MeshLambertMaterial({color:c,emissive:e||0});
  const [pc,px]=cnv(256,128);const cols=['#c8102e','#f2c230','#1f4fa0','#e8e2d0','#2b8a4a','#d8541c','#7a2a8a','#111'];
  for(let i=0;i<8;i++){px.fillStyle=cols[i];px.fillRect(i*32,0,32,128);px.fillStyle='rgba(255,255,255,.75)';px.font='bold 11px Georgia,serif';px.save();px.translate(i*32+20,120);px.rotate(-Math.PI/2);px.fillText(['THÉÂTRE','OPÉRA','CONCERT','EXPO','CINÉMA','BALLET','JAZZ','CIRQUE'][i],0,0);px.restore()}
  const [mc,mx]=cnv(256,48);mx.fillStyle='#24503a';mx.fillRect(0,0,256,48);mx.strokeStyle='#d9c27a';mx.lineWidth=3;mx.strokeRect(3,3,250,42);mx.fillStyle='#f0d98a';mx.font='italic bold 24px Georgia,serif';mx.textAlign='center';mx.textBaseline='middle';mx.fillText('MÉTROPOLITAIN',128,26,236);
  return _PP={green:L(0x23382c,0x070d0a),black:L(0x101012),brown:L(0x3e2c20,0x0c0806),iron:L(0x2f5a3a,0x081a10),hole:L(0x0c0a10),
    lit:{r:B(0xff3b30),g:B(0x38e07b),a:B(0xffb020)},dim:{r:B(0x3a1512),g:B(0x123a22),a:B(0x3a2a10)},lamp:B(0xff8a3a),
    poster:new THREE.MeshLambertMaterial({map:new THREE.CanvasTexture(pc),emissive:0x221a10}),metro:new THREE.MeshBasicMaterial({map:new THREE.CanvasTexture(mc),side:THREE.DoubleSide}),
    poleG:new THREE.CylinderGeometry(.07,.08,3.2,8),headG:new THREE.BoxGeometry(.28,.9,.26),repG:new THREE.BoxGeometry(.18,.48,.18),bulb:new THREE.SphereGeometry(.09,8,6),bulbS:new THREE.SphereGeometry(.06,6,5),
    bolG:new THREE.CylinderGeometry(.06,.07,.9,8),bolT:new THREE.SphereGeometry(.075,8,6),
    colG:new THREE.CylinderGeometry(.62,.66,2.8,16),posterG:new THREE.CylinderGeometry(.64,.64,1.9,16,1,true),domeG:new THREE.SphereGeometry(.72,16,8,0,Math.PI*2,0,Math.PI/2),finG:new THREE.ConeGeometry(.12,.5,8),
    railL:new THREE.BoxGeometry(.08,1,3.4),railB:new THREE.BoxGeometry(1.88,1,.08),holeG:new THREE.BoxGeometry(1.7,.02,3.2),postG:new THREE.CylinderGeometry(.06,.09,3,8),lampG:new THREE.SphereGeometry(.17,10,8),metroG:new THREE.PlaneGeometry(1.75,.33)}}
function* buildCityTile(K,TB,TV){
  const [ti,tj]=K.split(',').map(Number),TR={x0:ti*TSZ,z0:tj*TSZ,x1:(ti+1)*TSZ,z1:(tj+1)*TSZ};
  const G=new THREE.Group(),scene=G;CUR=G;CURK=K;
  const TE=EDGES.filter(e=>e.tk===K),TDE=TE.filter(e=>e.drive),TN=DNODES.filter(n=>n.tk===K),TP=PARKP.filter(p=>p.tk===K),palms=[];
  let YN=0;SPILL.length=0;
  try{
""" + ground + "\n  CUR=window.__scene;yield 'ground';CUR=G;CURK=K;\n" + building + "\n  CUR=window.__scene;yield 'bld';CUR=G;CURK=K;\n" + rest + """
  }finally{CUR=window.__scene;CURK=null}
  return G}
window.__bct=buildCityTile;
window.__scene=scene;
const steams=[];
const TILES={data:new Map(),built:new Map(),pend:new Set(),queue:[],t:0,max:0,last:0,mmDirty:false};
function cityNear(x,z,r){const out=[];const i0=Math.floor((x-r)/TSZ),i1=Math.floor((x+r)/TSZ),j0=Math.floor((z-r)/TSZ),j1=Math.floor((z+r)/TSZ);
  for(let i=i0;i<=i1;i++)for(let j=j0;j<=j1;j++){const k=i+','+j;if(MT.tiles[k]===undefined)continue;
    const mx=clamp(x,i*TSZ,(i+1)*TSZ),mz=clamp(z,j*TSZ,(j+1)*TSZ);if(Math.hypot(mx-x,mz-z)<r)out.push(k)}return out}
function cityDispose(K){const G=TILES.built.get(K);if(!G)return;scene.remove(G);
  G.traverse(o=>{if(o.geometry&&o.geometry.dispose)o.geometry.dispose();if(o.isInstancedMesh&&o.dispose)o.dispose();
    const ms=o.material?Array.isArray(o.material)?o.material:[o.material]:[];for(const m of ms)if(m.userData.tile===K){if(m.map)m.map.dispose();m.dispose()}});
  for(let i=FAR_CULL.length-1;i>=0;i--)if(FAR_CULL[i].tk===K)FAR_CULL.splice(i,1);
  TILES.built.delete(K)}
function streamCity(x,z){
  const want=new Set(cityNear(x,z,1000)),build=new Set(cityNear(x,z,560));
  for(const k of want)if(!TILES.data.has(k)&&!TILES.pend.has(k)){TILES.pend.add(k);
    fetch('../cities/paris/tiles/t_'+k.replace(',','_')+'.json').then(r=>r.json()).then(t=>{TILES.pend.delete(k);
      const B=t.b.map(r=>({h:r[0]/10,code:r[1],pts:polyOf(r.slice(2))}));for(const b of B)bldAdd(b);TILES.data.set(k,{B,V:t.v});TILES.mmDirty=true})
      .catch(()=>{TILES.pend.delete(k);setTimeout(()=>{},0)})}
  for(const [k,d] of TILES.data)if(!cityNear(x,z,1300).includes(k)){cityDispose(k);for(const b of d.B)bldRemove(b);TILES.data.delete(k)}
  for(const k of [...TILES.built.keys()])if(!cityNear(x,z,720).includes(k))cityDispose(k);
  TILES.queue=[...build].filter(k=>!TILES.built.has(k)&&TILES.data.has(k)&&!(TILES.job&&TILES.job.k===k)).sort((a,b)=>{const c=k=>{const [i,j]=k.split(',').map(Number);return Math.hypot((i+.5)*TSZ-x,(j+.5)*TSZ-z)};return c(a)-c(b)});
}
function pumpCity(){const t0=performance.now();
  while(performance.now()-t0<7){
    if(!TILES.job){const k=TILES.queue.shift();if(!k)return;if(TILES.built.has(k)||!TILES.data.has(k))continue;const d=TILES.data.get(k);
      TILES.job={k,m0:new THREE.MeshBasicMaterial().id,gen:buildCityTile(k,d.B,d.V),tt:0}}
    const J=TILES.job,s0=performance.now();let r;
    try{r=J.gen.next()}catch(e){console.error(e);TILES.job=null;continue}
    const sl=performance.now()-s0;J.tt+=sl;TILES.slice=Math.max(TILES.slice||0,sl);const lb=J.lab||'start';TILES.sl=TILES.sl||{};TILES.sl[lb]=Math.max(TILES.sl[lb]||0,sl);J.lab=r&&r.value;
    if(r.done){const G=r.value;TILES.job=null;
      G.traverse(o=>{const ms=o.material?Array.isArray(o.material)?o.material:[o.material]:[];for(const m of ms)if(m.id>J.m0&&!m.userData.src&&m!==LAMPS.spill)m.userData.tile=J.k});
      if(!TILES.data.has(J.k)){CURK=null;TILES.built.set(J.k,G);cityDispose(J.k);continue}
      scene.add(G);TILES.built.set(J.k,G);TILES.last=J.tt;TILES.max=Math.max(TILES.max,J.tt)}}}
window.__city=TILES;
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
  for(const [k,d] of TILES.data)for(const f of d.V){const pts=[];for(let i=0;i<f.length;i+=2)pts.push([f[i]/10,f[i+1]/10]);if(inW(pts[0][0],pts[0][1],300))poly(pts,'#244a3a')}
  const line=(pts,w,col)=>{mg.strokeStyle=col;mg.lineWidth=w*MPX;mg.lineCap='round';mg.lineJoin='round';mg.beginPath();pts.forEach((q,i)=>{const [x,y]=P(q[0],q[1]);i?mg.lineTo(x,y):mg.moveTo(x,y)});mg.stroke()};
  for(const p of PARKP)if(inW(p.pts[0][0],p.pts[0][1],200))line(p.pts,p.w,'#35604c');
  for(const e of EDGES)if(inW(e.mid.x,e.mid.z,e.len))line(e.pts,e.w,e.drive?'#5a5270':'#3c3550');
  for(const [k,d] of TILES.data)for(const b of d.B)if(inW(b.bb[0],b.bb[1],50))poly(b.pts,'#1d1729');
}

/* ---------- 건물 ---------- */""")
rep("  mini.drawImage(mcan,MX0-act.x,MZ0-act.z,MW,MH);",
    "  if(Math.hypot(act.x-MMC.x,act.z-MMC.z)>300||(TILES.mmDirty&&performance.now()-MMC.t>1500)){TILES.mmDirty=false;MMC.t=performance.now();mmRedraw(act.x,act.z)}\n"
    "  mini.drawImage(mcan,MX0-act.x,MZ0-act.z,MW,MH);")
rx(r"for\(const \[d,e,p\] of cand\)\{if\(seen\.has\(e\.name\)", "for(const [d,e,p] of cand){if(!e.name||seen.has(e.name)")
rx(r"'Get out with the button at the top right and walk into Central Park'", "'Get out with the button at the top right and walk along the Seine'")
rep("for(const e of DEDGES){const s0=projS(e,act.x,act.z)", "for(const e of DEDGES){if(Math.abs(e.mid.x-act.x)>e.len/2+140||Math.abs(e.mid.z-act.z)>e.len/2+140)continue;const s0=projS(e,act.x,act.z)")

# ---------- 명소 ----------
# 명소 목록은 엔진이 cities/paris/city.js의 landmarks를 읽는다(ENGINE_PLAN 6단계 일부)
rep("$('#loc').innerHTML=(t||CITY.area)+(ln?'<small>near '+(ln.n==='MoMA'?'MoMA':ln.n.replace(/\\b([A-Z])([A-Z\\.']+)/g,(m,a,b)=>a+b.toLowerCase()))+'</small>':'')",
    "$('#loc').innerHTML=(t||CITY.area)+(ln?'<small>near '+ln.n.toLowerCase().replace(/(^|[\\s\\-'])(\\S)/g,(m,a,b)=>a+b.toUpperCase())+'</small>':'')")

# ---------- 차·행인·미션: 차 주변 도로에서 고른다 ----------
rep("function randEdge(){let r=Math.random()*WSUM;for(const e of DEDGES){r-=e.wt;if(r<=0)return e}return DEDGES[0]}",
    "let NEAR_E=null,NEAR_T=-1e9,NEAR_S=0;\n"
    "function randEdge(){const now=performance.now();if(!NEAR_E||now-NEAR_T>1500){NEAR_T=now;const c=(typeof act!=='undefined'&&act)||player,cx=c.x,cz=c.z;\n"
    "  NEAR_E=DEDGES.filter(e=>Math.abs(e.mid.x-cx)<450&&Math.abs(e.mid.z-cz)<450);if(NEAR_E.length<5)NEAR_E=DEDGES;NEAR_S=NEAR_E.reduce((a,e)=>a+e.wt,0)}\n"
    "  let r=Math.random()*NEAR_S;for(const e of NEAR_E){r-=e.wt;if(r<=0)return e}return NEAR_E[0]}")
if "const e=TS_EDGES.length&&Math.random()" in s:   # 본판이 광장 없는 도시를 견디게 바뀐 뒤(Dev 세션, features)
    rep("const e=TS_EDGES.length&&Math.random()<.35?pick(TS_EDGES,Math.random):randEdge(),", "const e=randEdge(),")
else:
    rep("const e=Math.random()<.35?pick(TS_EDGES,Math.random):randEdge(),", "const e=randEdge(),")
rep("function nearestDNode(x,z){let b=DNODES[0],bd=1e18;for(const n of DNODES){", "function nearestDNode(x,z){let b=DNODES[0],bd=1e18;for(const n of DNODES){if(Math.abs(n.x-x)>400||Math.abs(n.z-z)>400)continue;")


# ---------- 길 찾기: 교차로가 많아(약 3천) 우선순위 큐로 ----------
if "class MinHeap" not in s:   # 본판(맨해튼 index.html)에 우선순위 큐가 들어가면(Dev 세션) 건너뛴다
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
if "if(e0===e1)return [[act.x,act.z],[tx,tz]];" in s:   # 맨해튼판에서 고쳐지면(Dev 세션 5c3c309) 건너뛴다
    rep("if(e0===e1)return [[act.x,act.z],[tx,tz]];", "if(e0===e1)return {pts:[[act.x,act.z],[tx,tz]],chain:[]};")

# ---------- 시작 자리와 시작 화면 카메라: 엔진이 cities/paris/city.js의 start, titleCam을 읽는다(ENGINE_PLAN 7단계 일부). ?at=경도,위도도 엔진에 있음 ----------

# 미니맵 거리 이름: 이미 쓴 이름과 가까우면 건너뛴다(개선문처럼 길이 한 점에 모이는 곳에서 겹치지 않게)
if 'MM_PL' not in s:   # 2026-12-03부터 엔진(맨해튼)에 같은 겹침 방지가 들어 있다
  rep("(isTouch&&!major(e)))continue;seen.add(e.name);n++;", "(isTouch&&!major(e)))continue;")
  rep("if(Math.hypot(x-C,y-C)>C-24)continue;mini.save();mini.translate(x,y);mini.rotate(ang);",
      "const tw=mini.measureText(ST_NAME(e.name)).width;if(Math.hypot(x-C,y-C)>C-24||MM_PL.some(q=>Math.hypot(q[0]-x,q[1]-y)<(q[2]+tw)*.5+14))continue;MM_PL.push([x,y,tw]);seen.add(e.name);n++;mini.save();mini.translate(x,y);mini.rotate(ang);")
  rep("{const seen=new Set(),cand=[];for(const e of DEDGES){", "{const seen=new Set(),cand=[];MM_PL.length=0;for(const e of DEDGES){")
  rep("function navRoute(tx,tz){", "const MM_PL=[];\nfunction navRoute(tx,tz){")

# 미션 빛기둥: 파리 건물은 낮아서(약 20m) 맨해튼 기둥(높이 60m, 지름 5.6m)이 너무 크게 보인다
rep("const beam=new THREE.Mesh(new THREE.CylinderGeometry(2.8,2.8,60,24,1,true),col);beam.position.y=30;",
    "const beam=new THREE.Mesh(new THREE.CylinderGeometry(1.6,1.6,34,24,1,true),col);beam.position.y=17;")

# 시험용: 경위도로 길 찾기 (자동 테스트가 쓴다)
rep("function navRoute(tx,tz){", "window.__nav=(lo,la)=>{const [x,z]=LL(lo,la);return navRoute(x,z)};\nfunction navRoute(tx,tz){")

# ---------- 매 장면: 주변 칸 불러오기 ----------
rep("  camera.updateMatrixWorld();cullFar(camera);",
    "  TILES.t-=dt;if(TILES.t<=0){TILES.t=.25;const c=running?act:camera.position;streamCity(c.x,c.z)}pumpCity();\n"
    "  camera.updateMatrixWorld();cullFar(camera);")

os.makedirs('paris', exist_ok=True)
open(OUT, 'w', encoding='utf-8').write(s)
print('만듦:', OUT, len(s)//1024, 'KB')
