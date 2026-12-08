const {chromium}=require('playwright');const fs=require('fs');const P=require('./fpv_patch.js');
const src=fs.readFileSync(require('path').join(__dirname,'../../index.html'),'utf8');
const C=[['3a',P(src,1.62,.12,false)],['3b',P(src,1.62,.12,true)]];
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
for(const [n,body] of C){const p=await b.newPage({viewport:{width:390,height:844},hasTouch:true,isMobile:true});const e=[];p.on('pageerror',x=>e.push(x.message));
await p.route(/127\.0\.0\.1:8802\/(\?.*)?$/,r=>r.fulfill({contentType:'text/html',body}));
await p.addInitScript(()=>{localStorage.setItem('cx-fpv','1')});
await p.goto('http://127.0.0.1:8802/?city=paris');await p.waitForTimeout(4000);await p.click('#tapStart');await p.waitForTimeout(800);await p.click('#chGo');await p.waitForTimeout(300);await p.fill('#idName','ClaudeTest');await p.click('#idGo');await p.waitForTimeout(1200);
await p.click('#start');await p.waitForTimeout(12000);await p.screenshot({path:`fp5_${n}.png`});console.log(n,e);await p.close()}
await b.close()})();
