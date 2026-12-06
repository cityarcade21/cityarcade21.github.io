const {chromium}=require('playwright');
(async()=>{
 const [,,dir,out,spec]=process.argv;
 const b=await chromium.launch({args:['--allow-file-access-from-files','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 const shots=JSON.parse(spec);
 const p=await b.newPage({viewport:{width:600,height:900}});
 p.on('console',m=>console.log('C',m.text()));p.on('pageerror',e=>console.log('E',e.message));
 await p.goto('file://'+dir+'/view.html?w=600&h=900&m='+(process.argv[5]||'model.json'));
 await p.waitForFunction('window.ready===true',{timeout:120000});
 console.log('box',JSON.stringify(await p.evaluate('window.box')));
 let i=0;for(const s of shots){await p.evaluate(s.js);await p.screenshot({path:out+'_'+(i++)+'.png'});}
 await b.close();})();
