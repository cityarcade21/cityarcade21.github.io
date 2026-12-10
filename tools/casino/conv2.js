const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage();
p.on('console',m=>{if(m.type()==='error'||m.type()==='warning')console.log(m.text().slice(0,200))});
await p.goto('http://127.0.0.1:8803/conv2.html');
for(const id of process.argv.slice(2)){const s=await p.evaluate(id=>conv(id),id);fs.writeFileSync('raw_'+id+'.glb',Buffer.from(s,'base64'));console.log(id,fs.statSync('raw_'+id+'.glb').size)}
await b.close()})();
