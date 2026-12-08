// node exp.js out.jpg  file:sex:code  file:sex:code ...   (code runs with DF loaded; o=DF.model)
const {chromium}=require('playwright');const fs=require('fs');const {execSync}=require('child_process');
const out=process.argv[2],jobs=process.argv.slice(3).map(s=>{const i=s.indexOf(':'),j=s.indexOf(':',i+1);return [s.slice(0,i),s.slice(i+1,j),s.slice(j+1)]});
(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage({viewport:{width:390,height:844},deviceScaleFactor:2});
p.on('pageerror',e=>console.log('ERR',e.message));p.on('console',m=>{if(m.type()==='log')console.log('LOG',m.text().slice(0,600))});
if(process.env.LID)await p.addInitScript('window.__LID='+process.env.LID);await p.goto('http://127.0.0.1:8811/casino/');await p.waitForTimeout(3000);await p.click('#ttlGo');await p.waitForTimeout(7000);
await p.evaluate(()=>{FIGS.forEach(g=>g.visible=false);if(typeof kay!=='undefined')kay.visible=false;window.DF=figure('Female_Adult_03','f');DF.position.set(0,0,-3);DF.rotation.y=0;
 window.DSHOT=(dist,yaw)=>{const v=new THREE.Vector3();let h=null;DF.model.traverse(n=>{if(n.isBone&&/Head$/.test(n.name)&&!h)h=n});DF.updateMatrixWorld(true);h.getWorldPosition(v);dist=dist||.95;yaw=yaw||.12;
  cam.position.set(v.x+Math.sin(yaw)*dist,v.y+.06,v.z+Math.cos(yaw)*dist);cam.lookAt(v.x,v.y+.03,v.z);cam.updateMatrixWorld();R.render(scene,cam);return R.domElement.toDataURL('image/jpeg',.92)}});
let i=0;for(const [file,sex,code] of jobs){await p.evaluate(([f,s])=>DF.load(f,s),[file,sex]);await p.waitForTimeout(700);
 const d=await p.evaluate(async(code)=>{const o=DF.model;const r=eval(code);if(r&&r.then)await r;DF.mixer.update(0);return DSHOT(window.DIST,window.YAW)},code);fs.writeFileSync(`e${i++}.jpg`,Buffer.from(d.split(',')[1],'base64'))}
await b.close();
execSync(`python3 -c "
from PIL import Image
n=${jobs.length};s=Image.new('RGB',(n*400,400))
for i in range(n):
  f=Image.open('e%d.jpg'%i);W,H=f.size;s.paste(f.crop((90,H//2-330,690,H//2+270)).resize((400,400)),(i*400,0))
s.save('${out}',quality=88)"`)})();
