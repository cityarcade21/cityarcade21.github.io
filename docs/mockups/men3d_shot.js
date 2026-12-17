// 남자 후보 3D 시안 찍기: 저장소 뿌리에서 서버 8802 → node docs/mockups/men3d_shot.js [배율=2] [이름...]  → docs/mockups/men3d_<이름>.jpg
const {chromium}=require('playwright');const sc=+process.argv[2]||2,L=process.argv.slice(3).length?process.argv.slice(3):['golem','grim','zorp','ugg'];
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 for(const w of L){const p=await b.newPage({viewport:{width:390,height:844},deviceScaleFactor:sc});p.on('pageerror',e=>console.log(w,'ERR',e.message));
  await p.goto('http://127.0.0.1:8802/docs/mockups/men3d.html?who='+w);await p.waitForFunction(()=>window.__done||window.__err,null,{timeout:25000}).catch(()=>console.log(w,'시간 초과'));await p.waitForTimeout(1200);
  await p.screenshot({path:(process.env.OUT||__dirname)+'/men3d_'+w+'.jpg',quality:86});await p.close()}
 await b.close()})();
