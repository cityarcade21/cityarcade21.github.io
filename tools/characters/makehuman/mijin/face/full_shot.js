// 게임 모델 얼굴 정면 사진 여러 장(2026-12-19, 스킬 face-new). 서버 8811(저장소 맨 위에서 python3 -m http.server 8811)
// node tools/characters/makehuman/face_shot_game.js <저장폴더> <모델.json>...   → <저장폴더>/<모델 파일 이름>.png (300×360)
// env: ID(인물 폴더, 기본 midori) FILE(바꿔 끼울 모델 파일, 기본 turtleneck_game.json) HAIR·BROWS(바꿔 끼울 머리·눈썹 그림 png) YAW(카메라를 옆으로 돌린 각도, 90=옆모습) EYESDIR(<폴더>/<모델 파일 이름>.png 이 있으면 그 눈 그림) Z(거리, 5) CY(높이, 0)
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const [,,OUT,...MODELS]=process.argv;const ID=process.env.ID||'midori',FILE=process.env.FILE||'turtleneck_game.json';
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 for(const M of MODELS){const p=await b.newPage({viewport:{width:390,height:780},deviceScaleFactor:2});p.on('console',m=>console.log(m.text()));p.on('pageerror',e=>console.log('ERR',e.message));
  await p.route('**/chars/'+ID+'/'+FILE,r=>r.fulfill({body:fs.readFileSync(M),contentType:'application/json'}));
  for(const [k,f] of [['HAIR','hair.png'],['BROWS','brows.png']])if(process.env[k])await p.route('**/chars/'+ID+'/'+f,r=>r.fulfill({body:fs.readFileSync(process.env[k]),contentType:'image/png'}));
  if(process.env.TEXDIR){const td=path.join(process.env.TEXDIR,path.basename(M,'.json'));for(const f of ['body.jpg','eyes.png','brows.png','lashes.png','hair.png'])if(fs.existsSync(path.join(td,f)))await p.route('**/chars/'+ID+'/'+f,r=>r.fulfill({body:fs.readFileSync(path.join(td,f)),contentType:f.endsWith('jpg')?'image/jpeg':'image/png'}))}   // TEXDIR=<폴더>: <폴더>/<모델 이름>/body.jpg·eyes.png·brows.png·lashes.png (face18_tex.py)
  const ey=process.env.EYESDIR&&path.join(process.env.EYESDIR,path.basename(M,'.json')+'.png');if(ey&&fs.existsSync(ey))await p.route('**/chars/'+ID+'/eyes.png',r=>r.fulfill({body:fs.readFileSync(ey),contentType:'image/png'}));
  await p.addInitScript(s=>{window.__scene=s},{title:'',nofloor:true,props:[],cam:{x:0,y:9,z:45,lx:0,ly:8,lz:0,fov:30},people:[{id:ID,x:0,z:0,yaw:0}]});
  await p.goto('http://127.0.0.1:8811/tools/characters/group_photo.html');await p.waitForFunction(()=>document.title!=='',null,{timeout:240000});
  await p.evaluate(([Z,CY,YAW])=>{const {T,P,cam,r,sc}=window.__GP,K=P[0].K;K.root.updateMatrixWorld(true);const h=K.B.head.getWorldPosition(new T.Vector3()),s=K.B.head.getWorldScale(new T.Vector3()).x;
    const bb=new T.Box3();const R=K.root;bb.setFromObject(R);const H=+'0';window.__h=[bb.min.y,bb.max.y,s];const cy=bb.min.y+8.3*s,ya=YAW*Math.PI/180;cam.fov=12;cam.aspect=390/780;cam.near=.05;cam.updateProjectionMatrix();const D=85*s;cam.position.set(Math.sin(ya)*D,cy,Math.cos(ya)*D);cam.lookAt(0,cy,0);r.render(sc,cam);console.log(window.__h)},[+(process.env.Z||5),+(process.env.CY||0),+(process.env.YAW||0)]);
  await p.screenshot({path:path.join(OUT,path.basename(M,'.json')+'.png')});await p.close();console.log(path.basename(M))}
 await b.close()})();
