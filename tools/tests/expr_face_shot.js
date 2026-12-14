// 게임 모델 표정 확인(어려운 일 23, 2026-12-14): 인물마다 보통·말할 때(kayFace 값 B)·눈 감음·말하며 눈 감음·옆에서 눈 감음 5장을 한 줄로 찍는다. 서버 8811(저장소 뿌리)
// node tools/tests/expr_face_shot.js <저장 폴더> <인물,인물...>   (EYE=1이면 눈만 가까이)   결과 <폴더>/<인물>.png (5칸 × 300)
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');const [,,OUT,IDS='bess']=process.argv;fs.mkdirSync(OUT,{recursive:true});
const TK={'eyebrows-left-up':.45,'eyebrows-right-up':.45,'eye-left-slit':.5,'eye-right-slit':.5,'mouth-corner-puller':.6},BL={'eye-left-closure':1,'eye-right-closure':1,'eye-left-slit':.3,'eye-right-slit':.3};
const ST=[['보통',{}],['말할 때',TK],['눈 감음',BL],['말+감음',{...TK,'eye-left-closure':1,'eye-right-closure':1,'eye-left-slit':.8,'eye-right-slit':.8}],['옆 감음',BL,1]];
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 for(const id of IDS.split(',')){const p=await b.newPage({viewport:{width:300,height:300},deviceScaleFactor:1});p.on('pageerror',e=>console.log('ERR',id,e.message));
  await p.addInitScript(s=>{window.__scene=s},{title:'',nofloor:true,props:[],cam:{x:0,y:9,z:45,lx:0,ly:8,lz:0,fov:30},people:[{id,x:0,z:0,yaw:0}]});
  await p.addInitScript(e=>{window.__EYE=e},+(process.env.EYE||0));await p.goto('http://127.0.0.1:8811/tools/characters/group_photo.html');await p.waitForFunction(()=>document.title!=='',null,{timeout:240000});
  const n=await p.evaluate(()=>{const {P}=window.__GP,K=P[0].K,L=[];K.root.traverse(m=>{if(m.isSkinnedMesh)L.push(m)});const E=[];
   for(const m of K.M.meshes){if(!m.morph)continue;const me=L.find(x=>x.geometry.attributes.position.count===m.pos.length&&!x.__u);if(!me)continue;me.__u=1;E.push({mo:m.morph,a:me.geometry.attributes.position,b:Float32Array.from(me.geometry.attributes.position.array)})}
   window.__set=W=>{for(const e of E){const a=e.a.array;a.set(e.b);for(const k in W){const D=e.mo[k],v=W[k];if(!D||!v)continue;for(let q=0;q<D.i.length;q++){const j=3*D.i[q];a[j]+=D.d[3*q]*v;a[j+1]+=D.d[3*q+1]*v;a[j+2]+=D.d[3*q+2]*v}}e.a.needsUpdate=true}};return E.length});
  const shots=[];for(const [nm,W,side] of ST){await p.evaluate(([W,side])=>{const {T,P,cam,r,sc}=window.__GP,K=P[0].K;window.__set(W);K.root.updateMatrixWorld(true);const h=K.B.head.getWorldPosition(new T.Vector3()),s=K.root.getWorldScale(new T.Vector3()).x*(K.B.head.getWorldScale(new T.Vector3()).x/K.root.getWorldScale(new T.Vector3()).x);
    const hd=K.BD.head,L=Math.hypot(hd.tail[0]-hd.head[0],hd.tail[1]-hd.head[1],hd.tail[2]-hd.head[2])*s,c=h.clone().add(new T.Vector3(0,L*.5,L*.5));
    cam.fov=20;cam.aspect=1;cam.near=.05;cam.updateProjectionMatrix();const EY=window.__EYE,d=L*(EY>1?.85:EY?1.25:side?2.6:3.0);if(EY)c.y-=L*.33;if(EY>1)c.x+=L*.2;if(side)cam.position.set(c.x+d*.9,c.y,c.z+d*.45);else cam.position.set(c.x,c.y,c.z+d);cam.lookAt(c);r.render(sc,cam)},[W,side||0]);
   shots.push(await p.screenshot())}
  await p.setViewportSize({width:1500,height:300});await p.setContent('<body style="margin:0;display:flex">'+shots.map(s=>'<img width=300 height=300 src="data:image/png;base64,'+s.toString('base64')+'">').join('')+'</body>');await p.screenshot({path:path.join(OUT,id+'.png')});console.log(id,'표정 메시',n);await p.close()}
 await b.close()})();
