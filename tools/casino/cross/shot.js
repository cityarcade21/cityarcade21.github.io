// usage: node shot.js <out prefix> <json: list of {name, sofa:{...}}> [fit]
const {chromium}=require('playwright');
(async()=>{const out=process.argv[2],cands=JSON.parse(process.argv[3]||'[{"name":"cur","sofa":{}}]'),fit=process.argv[4]||'cocktail';
 const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage({viewport:{width:390,height:844},deviceScaleFactor:2});
 p.on('pageerror',e=>console.log('ERR',e.message));
 await p.goto('http://localhost:8815/casino/?fit='+fit);await p.waitForTimeout(2500);
 await p.evaluate(async()=>{await kay.ready;await vipF.ready;document.querySelectorAll('#ttl').forEach(e=>e.style.display='none');vipSit()});
 await p.waitForTimeout(1200);
 for(const c of cands){
  await p.evaluate(s=>{const base={lean:-4,back:6,head:-4};for(const k in __KSOFA)delete __KSOFA[k];Object.assign(__KSOFA,base,s)},c.sofa);
  await p.waitForTimeout(500);
  await p.screenshot({path:out+'_'+c.name+'_game.png'});
  for(const [vn,dx,dy,dz] of [['front',0,1.15,1.9],['side',2.0,.6,.3],['q',1.2,1.0,1.6]]){
   const url=await p.evaluate(([dx,dy,dz])=>{const kx=SL.x-.75+VGAP.sofa,kz=SL.z+.33;const u=[];for(const i of vipUI.concat(['vip','vipBox','vipMood']))u.push(i);
    cam.position.set(...vc(kx+dx,dy,kz+dz));cam.lookAt(...vc(kx,.45,kz+.3));const r=R;kay.mixer.update(0);r.render(scene,cam);return r.domElement.toDataURL('image/jpeg',.9)},[dx,dy,dz]);
   require('fs').writeFileSync(out+'_'+c.name+'_'+vn+'.jpg',Buffer.from(url.split(',')[1],'base64'))}}
 await b.close()})();
