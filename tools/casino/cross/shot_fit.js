// 옷 입은 Kay만 크게(배경 없음): node shot4.js <out> <fit> [idx]
const {chromium}=require('playwright'),fs=require('fs');
(async()=>{const out=process.argv[2],fit=process.argv[3],idx=+(process.argv[4]||0);const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage({viewport:{width:420,height:520},deviceScaleFactor:1});
 p.on('pageerror',e=>console.log('ERR',e.message));await p.goto('http://localhost:8815/casino/?fit='+fit);await p.waitForTimeout(2500);
 await p.evaluate(async(i)=>{await kay.ready;await vipF.ready;document.querySelectorAll('#ttl').forEach(e=>e.style.display='none');vipSit();kay.cross=__KCROSS[i];
  const T=THREE,S=window.__S2=new T.Scene();S.background=new T.Color(0x8d9299);S.add(new T.HemisphereLight(0xffffff,0x777777,1.0));const d=new T.DirectionalLight(0xffffff,.7);S.add(d);window.__DL=d;paused=true},idx);
 await p.waitForTimeout(500);
 for(const [vn,dx,dy,dz] of [['front',0,.7,2.0],['q1',1.4,.8,1.5],['side',2.0,.6,.3],['q2',-1.4,.8,1.5]]){
  const url=await p.evaluate(([dx,dy,dz])=>{const S=__S2;S.add(kay);kay.mixer.update(0);kay.updateMatrixWorld(true);const V=(x,y,z)=>kay.localToWorld(new THREE.Vector3(x,y-kay.position.y,z));__DL.position.copy(V(1,3,3));
   cam.fov=34;cam.updateProjectionMatrix();cam.position.copy(V(dx,dy,dz));cam.lookAt(V(0.05,.45,.3));R.render(S,cam);return R.domElement.toDataURL('image/jpeg',.92)},[dx,dy,dz]);
  fs.writeFileSync(out+'_'+vn+'.jpg',Buffer.from(url.split(',')[1],'base64'))}
 await b.close()})();
