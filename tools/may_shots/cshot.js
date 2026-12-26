const {chromium}=require('playwright');
(async()=>{const [out,q]=process.argv.slice(2);const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage({viewport:{width:390,height:844}});
p.on('pageerror',e=>console.log('ERR',e.message));p.on('response',r=>{if(r.status()>=400)console.log('404',r.url())});
await p.goto('http://127.0.0.1:8811/casino/?'+(q||''));await p.waitForTimeout(3000);await p.click('#ttlGo');await p.waitForTimeout(8000);
const r=await p.evaluate(()=>{FIGS.forEach(g=>g.visible=false);if(typeof kay!=='undefined')kay.visible=false;const C=typeof camera!=='undefined'?camera:cam;const v=new THREE.Vector3();C.getWorldDirection(v);v.y=0;v.normalize();
 window.MF=makeKay(scene,{ch:'mayparker'});MF.position.copy(C.position).addScaledVector(v,3.2);MF.position.y=0;MF.lookAt(C.position.x,0,C.position.z);MF.play&&MF.play('idle',1);return [C.position.toArray(),typeof camera]});
console.log(JSON.stringify(r));await p.waitForTimeout(9000);await p.screenshot({path:out});await b.close()})();
