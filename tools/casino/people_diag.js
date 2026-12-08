const {chromium}=require('playwright');const fs=require('fs');
const P=[['vance','Business_Male_01_vip','m'],['roux','vip_roux','f'],['lou','vip_lou','m'],['aldridge','vip_aldridge','m'],['vivian','vip_vivian','f'],['count','vip_count','m'],['hale','vip_hale','f'],['lin','vip_lin','f'],['brandt','vip_brandt','m'],['rosa','vip_rosa','f'],['tex','vip_tex','m'],['pemberton','vip_pemberton','f'],
['dealer_holdem','Female_Adult_07_dealer','f'],['dealer2','Female_Adult_13_dealer2','f'],['bartender','Female_Adult_01_bartender','f'],
['g_f01','Female_Adult_01','f'],['g_f03','Female_Adult_03','f'],['g_f08','Female_Adult_08','f'],['g_fp1','Female_Party_01','f'],['g_fp2','Female_Party_02','f'],['g_m06','Male_Adult_06','m'],['g_m09','Male_Adult_09','m'],['g_m12','Male_Adult_12','m'],['g_m13','Male_Adult_13','m'],['g_police','Police_Male_06','m']];
(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage({viewport:{width:390,height:844},deviceScaleFactor:2});
p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto('http://127.0.0.1:8811/casino/');await p.waitForTimeout(3000);await p.click('#ttlGo');await p.waitForTimeout(8000);
await p.evaluate(()=>{FIGS.forEach(g=>g.visible=false);if(typeof kay!=='undefined')kay.visible=false;window.DF=figure('Female_Adult_03','f');DF.position.set(0,0,-3);DF.rotation.y=0;
 window.DSHOT=(mode)=>{const v=new THREE.Vector3();let h=null;DF.model.traverse(n=>{if(n.isBone&&/Head$/.test(n.name)&&!h)h=n});DF.updateMatrixWorld(true);h.getWorldPosition(v);
  if(mode==='f'){cam.position.set(v.x+.12,v.y+.06,v.z+.95);cam.lookAt(v.x,v.y+.03,v.z)}else{cam.position.set(.3,1.25,-.75);cam.lookAt(0,.95,-3)}
  cam.updateMatrixWorld();R.render(scene,cam);return R.domElement.toDataURL('image/jpeg',.92)}});
for(const [id,file,sex] of P){await p.evaluate(([f,s])=>DF.load(f,s),[file,sex]);await p.waitForTimeout(900);
 for(const m of 'fb'){const d=await p.evaluate(m=>DSHOT(m),m);fs.writeFileSync(`diag/${id}_${m}.jpg`,Buffer.from(d.split(',')[1],'base64'))}}
await b.close()})();
