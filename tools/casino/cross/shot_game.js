// 게임 화면 그대로: node shot3.js <out> <fit,fit,...>  → 옷마다 A·C
const {chromium}=require('playwright');
(async()=>{const out=process.argv[2],fits=process.argv[3].split(',');const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader']});
 for(const fit of fits){const p=await b.newPage({viewport:{width:390,height:844},deviceScaleFactor:1});p.on('pageerror',e=>console.log('ERR',e.message));
  await p.goto('http://localhost:8815/casino/?fit='+fit);await p.waitForTimeout(2500);
  await p.evaluate(async()=>{await kay.ready;await vipF.ready;document.querySelectorAll('#ttl').forEach(e=>e.style.display='none');vipSit()});await p.waitForTimeout(800);
  for(const i of [0,1]){await p.evaluate(i=>{kay.cross=__KCROSS[i]},i);await p.waitForTimeout(400);await p.screenshot({path:`${out}_${fit}_${i}.png`});
   const url=await p.evaluate(()=>{const kx=SL.x-.75+VGAP.sofa,kz=SL.z+.33;cam.position.set(...vc(kx+1.3,1.0,kz+1.7));cam.lookAt(...vc(kx,.5,kz+.3));kay.mixer.update(0);R.render(scene,cam);return R.domElement.toDataURL('image/jpeg',.9)});
   require('fs').writeFileSync(`${out}_${fit}_${i}q.jpg`,Buffer.from(url.split(',')[1],'base64'))}
  await p.close()}
 await b.close()})();
