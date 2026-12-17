// node shot5.js <out prefix> <model.json> <texdir> <drop,mesh,names> [scale] [box]
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
(async()=>{const [out,model,texdir,drop,dsf,box]=process.argv.slice(2);
 const cands=[{name:'A',i:0},{name:'C',i:1}];
 const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage({viewport:{width:390,height:560},deviceScaleFactor:+(dsf||1)});
 p.on('pageerror',e=>console.log('ERR',e.message));
 const D=(drop||'').split(',');
 await p.route('**/chars/kay/hero_game.json*',r=>{const M=JSON.parse(fs.readFileSync(model));M.meshes=M.meshes.filter(m=>!D.includes(m.name));r.fulfill({json:M})});
 await p.route(/chars\/kay\/[^\/]+\.(jpg|png)/,r=>{const f=path.join(texdir,r.request().url().split('/').pop().split('?')[0]);fs.existsSync(f)?r.fulfill({path:f}):r.continue()});
 await p.goto('http://localhost:8815/casino/?fit=tee');await p.waitForTimeout(2500);
 await p.evaluate(async(box)=>{await kay.ready;await vipF.ready;document.querySelectorAll('#ttl').forEach(e=>e.style.display='none');vipSit();
  const T=THREE,S=window.__S2=new T.Scene();S.background=new T.Color(0x8d9299);S.add(new T.HemisphereLight(0xffffff,0x777777,1.0));const d=new T.DirectionalLight(0xffffff,.7);S.add(d);window.__DL=d;
  const bx=new T.Mesh(new T.BoxGeometry(.9,.43,.62),new T.MeshLambertMaterial({color:0x5b6068}));window.__BX=bx;if(box)S.add(bx);paused=true},!!box);
 await p.waitForTimeout(800);
 for(const c of cands){
  for(const [vn,dx,dy,dz] of [['front',0,.74,2.62],['side',2.62,.68,.33]]){
   const url=await p.evaluate(([s,dx,dy,dz])=>{kay.cross=__KCROSS[s];
    const S=__S2;S.add(kay);kay.mixer.update(0);kay.updateMatrixWorld(true);const V=(x,y,z)=>kay.localToWorld(new THREE.Vector3(x,y-kay.position.y,z));
    __BX.position.copy(V(0,.215,-.13));__BX.quaternion.copy(kay.quaternion);__DL.position.copy(V(1,3,3));
    cam.fov=38;cam.updateProjectionMatrix();cam.position.copy(V(dx,dy,dz));cam.lookAt(V(0,.6,.33));R.render(S,cam);return R.domElement.toDataURL('image/jpeg',.92)},[c.i,dx,dy,dz]);
   fs.writeFileSync(out+'_'+c.name+'_'+vn+'.jpg',Buffer.from(url.split(',')[1],'base64'))}}
 await b.close()})();
