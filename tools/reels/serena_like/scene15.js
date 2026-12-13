// 15초 릴스용 세리나 전신 장면. node scene15.js <shots.json> <outdir>  (서버 8811, 저장소 뿌리)
// shots: [{name, cam:'front'|'side'|'back'|'pov'|'palm'|{x,y,z,lx,ly,lz}, fov, likes, liked, pop, head:[..]}]
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const [,,SPEC,OUTD]=process.argv,shots=JSON.parse(fs.readFileSync(SPEC,'utf8'));fs.mkdirSync(OUTD,{recursive:true});
const src=fs.readFileSync(path.join(__dirname,'../../home/user/cityarcade21.github.io/tools/characters/scene_photo.js').replace(/.*home\/user/,'/home/user'),'utf8');
const BUILD=src.slice(src.indexOf('const BUILD=')+'const BUILD='.length,src.indexOf('(async()=>{const b=await chromium')).trim().replace(/;$/,'');
const W=+(process.env.W||540),H=+(process.env.H||960);
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 const p=await b.newPage({viewport:{width:W,height:H},deviceScaleFactor:+(process.env.DSF||1)});p.on('pageerror',e=>console.log('ERR',e.message));p.on('console',m=>{if(m.type()==='log')console.log('LOG',m.text())});
 const sc={title:'',nofloor:true,stage:'rooftop',props:[],cam:{x:0,y:9,z:45,lx:0,ly:8,lz:0,fov:30},people:[{id:'ember',x:0,z:0,yaw:0,w:{fin:7,fins:null},ik:{r:{n:'hold',d:[.2,3.2,-.3]}},head:[34,0,0],spine:[6,0,0],hand:{r:'relax'},...JSON.parse(process.env.PERSON||'{}')}]};
 await p.addInitScript(s=>{window.__scene=s},sc);await p.addInitScript(h=>{window.__HOLD=h},process.env.HOLD||'{}');await p.addInitScript(h=>{window.__PSTYLE=h},process.env.PSTYLE||'{}');await p.goto('http://127.0.0.1:8811/tools/characters/group_photo.html');
 await p.waitForFunction(()=>document.title!=='',null,{timeout:240000});console.log('title',await p.title(),JSON.stringify(await p.evaluate(()=>window.__info)));
 await p.evaluate(`(${BUILD})({sc:window.__scene,T:THREE,G:window.__GP})`);
 for(const f of ['grasp.js','hand_smooth.js','tap.js'])await p.evaluate(fs.readFileSync(path.join(__dirname,f),'utf8'));
 const kimg='data:image/png;base64,'+fs.readFileSync(process.env.KIMG).toString('base64');
 await p.evaluate(async(kimg)=>{const {T,sc,P}=window.__GP,K=P[0].K;const im=new Image();im.src=kimg;await im.decode();
  const cv=document.createElement('canvas');cv.width=620;cv.height=1300;const tex=new T.CanvasTexture(cv);tex.encoding=T.sRGBEncoding;
  // 화면 그리기: 게시물 UI
  const heart=(g,cx,cy,s,fill)=>{g.beginPath();for(let i=0;i<=60;i++){const t=i/60*Math.PI*2,x=cx+s*16*Math.sin(t)**3/17,y=cy-s*(13*Math.cos(t)-5*Math.cos(2*t)-2*Math.cos(3*t)-Math.cos(4*t))/17;i?g.lineTo(x,y):g.moveTo(x,y)}g.closePath();if(fill){g.fillStyle=fill;g.fill()}else{g.lineWidth=7;g.strokeStyle='#1e1e28';g.stroke()}};
  window.__draw=(likes,liked,pop)=>{const g=cv.getContext('2d');g.fillStyle='#fafafa';g.fillRect(0,0,620,1300);
   g.fillStyle='#ff96be';g.beginPath();g.arc(52,150,30,0,7);g.fill();g.fillStyle='#fff';g.font='bold 30px Arial';g.textAlign='center';g.textBaseline='middle';g.fillText('K',52,151);
   g.textAlign='left';g.fillStyle='#1e1e28';g.font='bold 28px Arial';g.fillText('kay.dumbo',96,150);
   // 사진 4:5 (방 기둥을 가운데로 자르고 양옆은 가장자리 색으로)
   const pw=620,ph=775,py=195,iw=im.width,ih=im.height,rx0=Math.round(iw*.24),rx1=Math.round(iw*.77),ch=ih*.74,cw=ch*.8,cy0=ih*.07,cx=(rx0+rx1)/2;
   g.drawImage(im,rx0+2,cy0,3,ch,0,py,pw/2,ph);g.drawImage(im,rx1-5,cy0,3,ch,pw/2,py,pw/2,ph);g.drawImage(im,cx-Math.min(cw,rx1-rx0)/2,cy0,Math.min(cw,rx1-rx0),ch,(pw-pw*Math.min(cw,rx1-rx0)/cw)/2,py,pw*Math.min(cw,rx1-rx0)/cw,ph);
   const hy=py+ph+60;heart(g,50,hy,44*(pop||1),liked?'#ed2846':null);g.lineWidth=7;g.strokeStyle='#1e1e28';g.beginPath();g.arc(130,hy,22,0,7);g.stroke();g.beginPath();g.moveTo(185,hy-20);g.lineTo(235,hy);g.lineTo(185,hy+20);g.lineTo(195,hy);g.closePath();g.stroke();
   g.fillStyle='#1e1e28';g.font='bold 32px Arial';g.fillText(likes.toLocaleString('en-US')+' likes',22,hy+70);g.font='bold 26px Arial';g.fillText('kay.dumbo',22,hy+120);g.font='26px Arial';g.fillStyle='#444';g.fillText('brooklyn night walk',170,hy+120);tex.needsUpdate=true};
  window.__draw(9812,false,1);
  const ST=JSON.parse(window.__PSTYLE||'{}'),ph=new T.Group(),PW=.78,PH=1.6,PD=.075,RR=.13;
  const rr=(w,h,r)=>{const s=new T.Shape(),x=-w/2,y=-h/2;s.moveTo(x+r,y);s.lineTo(x+w-r,y);s.quadraticCurveTo(x+w,y,x+w,y+r);s.lineTo(x+w,y+h-r);s.quadraticCurveTo(x+w,y+h,x+w-r,y+h);s.lineTo(x+r,y+h);s.quadraticCurveTo(x,y+h,x,y+h-r);s.lineTo(x,y+r);s.quadraticCurveTo(x,y,x+r,y);return s};
  const bodyG=new T.ExtrudeGeometry(rr(PW-.04,PH-.04,RR),{depth:PD-.03,bevelEnabled:true,bevelThickness:.015,bevelSize:.02,bevelSegments:4,curveSegments:10});bodyG.translate(0,0,-(PD-.03)/2);
  const frameM=new T.MeshPhongMaterial({color:ST.frame||0x2a2a30,specular:0x999999,shininess:90});ph.add(new T.Mesh(bodyG,frameM));
  const back=new T.Mesh(new T.ShapeGeometry(rr(PW-.06,PH-.06,RR-.01),10),new T.MeshPhongMaterial({color:ST.back||0x18181c,specular:0x666666,shininess:60}));back.position.z=-PD/2-.008;back.rotation.y=Math.PI;ph.add(back);
  const bump=new T.Mesh(new T.ExtrudeGeometry(rr(.3,.3,.07),{depth:.02,bevelEnabled:true,bevelThickness:.006,bevelSize:.006,bevelSegments:2}),new T.MeshPhongMaterial({color:ST.bump||ST.back||0x18181c,specular:0x888888,shininess:80}));bump.position.set(-.18,.55,-PD/2-.03);ph.add(bump);
  for(const [lx,ly] of [[-.25,.62],[-.11,.62],[-.18,.48]]){const l=new T.Mesh(new T.CylinderGeometry(.045,.045,.02,20),new T.MeshPhongMaterial({color:0x0a0a10,specular:0xffffff,shininess:120}));l.rotation.x=Math.PI/2;l.position.set(lx+.0,ly,-PD/2-.045);ph.add(l)}
  const glass=new T.Mesh(new T.ShapeGeometry(rr(PW-.05,PH-.05,RR-.01),10),new T.MeshPhongMaterial({color:0x050507,specular:0x444444,shininess:100}));glass.position.z=PD/2+.006;ph.add(glass);
  const sw=PW-.11,sh=PH-.11,sg=new T.ShapeGeometry(rr(sw,sh,RR-.04),10),uv=sg.attributes.uv,pp=sg.attributes.position;for(let i=0;i<uv.count;i++)uv.setXY(i,pp.getX(i)/sw+.5,pp.getY(i)/sh+.5);
  const scr=new T.Mesh(sg,new T.MeshBasicMaterial({map:tex}));scr.position.z=PD/2+.008;ph.add(scr);
  const isl=new T.Mesh(new T.ShapeGeometry(rr(.2,.055,.027),8),new T.MeshBasicMaterial({color:0x000000}));isl.position.set(0,sh/2-.06,PD/2+.01);ph.add(isl);
  if(ST.case){const cg=new T.ExtrudeGeometry(rr(PW+.02,PH+.02,RR+.02),{depth:PD-.01,bevelEnabled:true,bevelThickness:.02,bevelSize:.02,bevelSegments:3,curveSegments:10});cg.translate(0,0,-(PD-.01)/2-.012);const cm=new T.Mesh(cg,new T.MeshPhongMaterial({color:ST.case,shininess:20}));cm.scale.set(1,1,1);ph.add(cm);ph.children.unshift(ph.children.pop());glass.position.z+=.012;scr.position.z+=.012;isl.position.z+=.012;back.position.z-=.012;bump.position.z-=.012;ph.children.filter(c=>c.geometry&&c.geometry.type==='CylinderGeometry').forEach(c=>c.position.z-=.012)}
  ph.traverse(o=>o.frustumCulled=false);sc.add(ph);window.__ph=ph;
  window.__place=(o)=>{K.root.updateMatrixWorld(true);const B=K.B,g=n=>B[n].getWorldPosition(new T.Vector3()),hp=g('hand_r'),mp=g('middle_01_r'),head=g('head');
   const eye=head.clone().add(new T.Vector3(0,1.05,1.25));let c,m;const mode=o.mode||'face';
   if(mode==='palm'){const f=mp.clone().sub(hp).normalize(),a=g('index_01_r').sub(g('pinky_01_r')).normalize();let n=new T.Vector3().crossVectors(a,f).normalize();if(o.flip)n.negate();
    c=hp.clone().lerp(mp,o.along||.75).addScaledVector(n,o.lift||.14);const y=f.clone().applyAxisAngle(n,(o.spin||0)*Math.PI/180),x=new T.Vector3().crossVectors(y,n);m=new T.Matrix4().makeBasis(x,y,n);c.addScaledVector(y,o.up||.2)}
   else if(mode==='two'){const lp=g('hand_l'),lm=g('middle_01_l');c=hp.clone().lerp(mp,.6).lerp(lp.clone().lerp(lm,.6),.5);const n0=eye.clone().sub(c).normalize();c.addScaledVector(n0,o.f||.12).add(new T.Vector3(0,o.up||.4,0));m=new T.Matrix4().lookAt(eye,c,new T.Vector3(0,1,0))}
   else{const h0=hp.clone().lerp(mp,.7),n0=eye.clone().sub(h0).normalize();c=h0.clone().addScaledVector(n0,o.f||.24).add(new T.Vector3(o.sx||0,o.up||.5,o.sz||0));m=new T.Matrix4().lookAt(eye,c,new T.Vector3(0,1,0))}
   ph.position.copy(c);ph.quaternion.setFromRotationMatrix(m);window.__eye=eye;window.__pc=c;window.__n=new T.Vector3(0,0,1).applyQuaternion(ph.quaternion)};
  window.__place(Object.assign(JSON.parse(window.__HOLD||'{}'),{mode:'face'}));
  if((JSON.parse(window.__HOLD||'{}')).mode==='back'){const o=JSON.parse(window.__HOLD),PPp=P[0],Wp=PPp.W,c=ph.position.clone(),q=ph.quaternion.clone(),X=new T.Vector3(1,0,0).applyQuaternion(q),Y=new T.Vector3(0,1,0).applyQuaternion(q),Z=new T.Vector3(0,0,1).applyQuaternion(q);
   const toM=v=>v.toArray(),pt=(a,b,d)=>c.clone().addScaledVector(X,a).addScaledVector(Y,b).addScaledVector(Z,d);
   const wv=o.w||[.3,-.85,-.3],pv=o.p||[.05,-.25,-.14];const er=__GP.solveArm(K,Wp,'r',{w:toM(pt(...wv)),p:toM(pt(...pv))},PPp.o.t||0,null,0);console.log('arm err',er);
   ph.position.copy(c);ph.quaternion.copy(q);window.__pc=c}
  if((JSON.parse(window.__HOLD||'{}')).mode==='grasp'){window.__GRASP(JSON.parse(window.__HOLD));window.__n=new T.Vector3(0,0,1).applyQuaternion(ph.quaternion);window.__real=1}   // 실제 쥐기(grasp.js): 손가락이 휴대폰을 감싸므로 가까운 장면도 depthTest 켬
},kimg);
 await p.evaluate(()=>{const o=JSON.parse(window.__HOLD||'{}');if(o.mode==='grasp'&&o.smooth!==0)for(const side of ['r','l'])window.__HANDSMOOTH({side,it:o.smooth??2})});   // 손 메시 둥글게(hand_smooth.js, HOLD smooth:0이면 끔)
 if(process.env.INJ)for(const f of process.env.INJ.split(','))await p.evaluate(fs.readFileSync(f,'utf8'));   // INJ: 찍기 전에 페이지에 넣을 파일들(쉼표)
 const HP={};for(const s of shots){const pth=path.join(OUTD,s.name+'.png');
  await p.evaluate(s=>{const {T,cam,r,sc}=window.__GP;if(window.__real)window.__TAP(s.tap||null);window.__draw(s.likes||9812,!!s.liked,s.pop||1);
   const pc=window.__pc,eye=window.__eye,n=window.__n,V=(a,k)=>pc.clone().addScaledVector(n,k).add(new T.Vector3(...a));let C=s.cam;
   const pres={front:{x:0,y:9,z:46,lx:0,ly:8.2,lz:0,fov:30},side:{x:44,y:9,z:6,lx:0,ly:8.2,lz:0,fov:30},back:{x:-14,y:11,z:-40,lx:0,ly:8.5,lz:0,fov:30},upper:{x:2.5,y:14.2,z:20,lx:0,ly:12.3,lz:0,fov:30},upperb:{x:-3,y:13.6,z:-17,lx:0,ly:11.8,lz:0,fov:30},
    ots:(q=>({x:q.x,y:q.y,z:q.z,lx:pc.x,ly:pc.y,lz:pc.z,fov:34}))(eye.clone().add(new T.Vector3(-2.2,2.4,-5.0))),pov:(q=>({x:q.x,y:q.y,z:q.z,lx:pc.x,ly:pc.y,lz:pc.z,fov:46}))(V([0,.2,0],2.5)),rear:(q=>({x:q.x,y:q.y,z:q.z,lx:pc.x,ly:pc.y,lz:pc.z,fov:34}))(V([-.8,-.6,0],-4.2)),edge:(q=>({x:q.x,y:q.y,z:q.z,lx:pc.x,ly:pc.y,lz:pc.z,fov:34}))(V([-3.6,.3,1.2],1.2)),palm:(q=>({x:q.x,y:q.y,z:q.z,lx:pc.x,ly:pc.y-.3,lz:pc.z,fov:30}))(V([1.6,.4,0],4.2))};
   const near=!window.__real&&['pov','palm','ots'].includes(s.cam);if(s.hide){window.__GP.P[0].K.root.visible=false;window.__ph.visible=false}{let k=0;window.__ph.traverse(o=>{if(o.material){o.material.depthTest=!near;o.renderOrder=near?10+(k++):0}})}if(typeof C==='string')C={...pres[C]};if(window.__PS&&window.__PS!=1&&['pov','palm','rear','edge'].includes(s.cam))s.zoom=(s.zoom||1)/window.__PS;if(s.zoom){const k=s.zoom;C.x=C.lx+(C.x-C.lx)/k;C.y=C.ly+(C.y-C.ly)/k;C.z=C.lz+(C.z-C.lz)/k}if(s.orbit){const a=s.orbit*Math.PI/180,dx=C.x-C.lx,dz=C.z-C.lz;C.x=C.lx+dx*Math.cos(a)+dz*Math.sin(a);C.z=C.lz-dx*Math.sin(a)+dz*Math.cos(a)}if(s.dy)C.y+=s.dy;cam.fov=s.fov||C.fov;cam.aspect=innerWidth/innerHeight;cam.near=.05;cam.updateProjectionMatrix();cam.position.set(C.x,C.y,C.z);cam.lookAt(C.lx,C.ly,C.lz);sc.updateMatrixWorld(true);r.render(sc,cam);const hp=new T.Vector3((50/620-.5)*(.78-.11),(.5-1030/1300)*(1.6-.11),.05);window.__ph.localToWorld(hp);hp.project(cam);return [(hp.x+1)/2,(1-hp.y)/2]},s).then(v=>{HP[s.name]=v});
  await p.screenshot({path:pth});console.log('shot',s.name)}
 fs.writeFileSync(path.join(OUTD,'heart.json'),JSON.stringify(HP));await b.close()})();
