// node vshot.js out.png outfit.json texmap [cam]
const {chromium}=require('playwright');
(async()=>{const [out,outfit,tm,cam]=process.argv.slice(2);const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage({viewport:{width:390,height:744},deviceScaleFactor:+(process.env.DPR||1)});
p.on('pageerror',e=>console.log('ERR',e.message));p.on('console',m=>console.log('C',m.text().slice(0,200)));p.on('requestfailed',r=>console.log('RF',r.url()));p.on('response',r=>{if(r.status()>=400)console.log('404',r.url())});
await p.goto('http://localhost:8811/tools/characters/makehuman/outfits/view.html?base='+(process.env.BASE||'/chars/mayparker/maybare_game.json')+'&outfit='+outfit+'&texmap='+tm+'&cam='+(cam||'full')+(process.env.QX||''));await p.waitForTimeout(6000);await p.screenshot({path:out});await b.close()})();
