// node vshot.js <out prefix> <outfit> <tex> <dirs,comma> <cams,comma> [extra query]
const {chromium}=require('playwright');const [,,OUT,OF,TEX,DIRS,CAMS,EX='']=process.argv;
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 for(const d of DIRS.split(','))for(const c of CAMS.split(',')){const p=await b.newPage({viewport:{width:390,height:744},deviceScaleFactor:+(process.env.DSF||1)});p.on('pageerror',e=>console.log('E',d,c,e.message));
  await p.goto(`http://127.0.0.1:8813/view.html?base=${d}/base.json&outfit=${d}/${OF}.json&tex=${TEX}&cam=${c}${EX}`);await p.waitForTimeout(+(process.env.WAIT||3500));await p.screenshot({path:`${OUT}_${d}_${c}.png`});await p.close()}
 await b.close()})();
