const {chromium}=require('playwright');
(async()=>{const L=process.argv[2].split(',');const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader']});
const p=await b.newPage({viewport:{width:390,height:844},deviceScaleFactor:1});p.on('pageerror',e=>console.log('PERR',e.message));
for(const cf of L){const [c,f]=cf.split(':');for(const t of [2.0,4.8]){await p.goto(`http://127.0.0.1:8813/dance/?t=${t}&c=${c}&fit=${f}&s=1.6&b=.8`);await p.waitForFunction(()=>window.__ready,null,{timeout:120000});
 await p.addStyleTag({content:'body>*:not(canvas){display:none!important}'});
 for(const a of [180,0,90]){await p.evaluate(a=>{cur.K.root.rotation.y=a*Math.PI/180;cur.K.root.updateMatrixWorld(true);const v=new THREE.Vector3();cur.K.B.spine_01.getWorldPosition(v);cam.position.set(v.x,v.y+.5,v.z+19);cam.lookAt(v.x,v.y+.5,v.z);R.render(S,cam)},a);await p.screenshot({path:`sv/${c}_${f}_${t}_${a}.png`})}}}
await b.close()})();
