// 배경 없이·옷 없이 Kay만: node shot2.js <out prefix> <cands json file> [scale]
const {chromium}=require('playwright'),fs=require('fs');
(async()=>{const out=process.argv[2],cands=JSON.parse(fs.readFileSync(process.argv[3])),dsf=+(process.argv[4]||1);
 const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage({viewport:{width:390,height:560},deviceScaleFactor:dsf});
 p.on('pageerror',e=>console.log('ERR',e.message));
 const RT='/home/user/cityarcade21.github.io/room1009/outfits/';
 await p.route('**/chars/kay/hero_game.json*',r=>{const M=JSON.parse(fs.readFileSync(RT+'base.json'));M.meshes=M.meshes.filter(m=>!['slippers','teeth','tongue'].includes(m.name));r.fulfill({json:M})});
 await p.route(/chars\/kay\/(body|eyes|brows|lashes|hair|hoop)\.(jpg|png)/,r=>{const f=RT+r.request().url().split('/').pop().split('?')[0];fs.existsSync(f)?r.fulfill({path:f}):r.continue()});
 await p.goto('http://localhost:8815/casino/?fit=tee');await p.waitForTimeout(2500);
 await p.evaluate(async()=>{await kay.ready;await vipF.ready;document.querySelectorAll('#ttl').forEach(e=>e.style.display='none');vipSit();
  const T=THREE,S=window.__S2=new T.Scene();S.background=new T.Color(0x8d9299);S.add(new T.HemisphereLight(0xffffff,0x777777,1.0));const d=new T.DirectionalLight(0xffffff,.7);S.add(d);window.__DL=d;
  const bx=new T.Mesh(new T.BoxGeometry(.9,.43,.62),new T.MeshLambertMaterial({color:0x5b6068}));window.__BX=bx;S.add(bx);paused=true});
 await p.waitForTimeout(800);
 for(const c of cands){
  for(const [vn,dx,dy,dz] of [['front',0,.85,2.3],['q1',1.6,.95,1.7],['side',2.4,.7,.3],['q2',-1.6,.95,1.7]]){
   const url=await p.evaluate(([s,dx,dy,dz])=>{const base={lean:-4,back:6,head:-4};for(const k in __KSOFA)delete __KSOFA[k];Object.assign(__KSOFA,base,s);
    const S=__S2;S.add(kay);kay.mixer.update(0);kay.updateMatrixWorld(true);const V=(x,y,z)=>kay.localToWorld(new THREE.Vector3(x,y-kay.position.y,z));
    __BX.position.copy(V(0,.215,-.13));__BX.quaternion.copy(kay.quaternion);__DL.position.copy(V(1,3,3));
    cam.fov=38;cam.updateProjectionMatrix();cam.position.copy(V(dx,dy,dz));cam.lookAt(V(0,.72,.2));R.render(S,cam);return R.domElement.toDataURL('image/jpeg',.92)},[c.sofa,dx,dy,dz]);
   fs.writeFileSync(out+'_'+c.name+'_'+vn+'.jpg',Buffer.from(url.split(',')[1],'base64'))}}
 await b.close()})();
