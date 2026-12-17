// 달리기 한 주기 동안 골반 높이·두 발 높이(m)를 잰다
const {chromium}=require('playwright');const C=JSON.parse(process.argv[2]||'[{}]'),SP=+(process.env.SP||7);
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 const p=await (await b.newContext({viewport:{width:390,height:844},hasTouch:true,isMobile:true})).newPage();
 await p.route(/fonts\.|open-meteo|script\.google|googleusercontent/,r=>r.abort());
 await p.addInitScript(()=>{try{localStorage.setItem('ca-player',JSON.stringify({char:'kay',pid:'qa0',name:'ClaudeTest',sent:1}))}catch(e){}});
 await p.goto(`http://127.0.0.1:8802/?city=manhattan&hour=14&wx=clear&kay=1`);
 await p.waitForSelector('#tapStart',{state:'visible',timeout:60000}).catch(()=>{});await p.click('#tapStart').catch(()=>{});await p.waitForTimeout(800);await p.click('#start').catch(()=>{});
 await p.waitForFunction(()=>{const L=document.querySelector('#loading');return !L||L.hidden},null,{timeout:90000,polling:100}).catch(()=>{});await p.waitForTimeout(3000);
 await p.keyboard.press('KeyF');await p.waitForFunction(()=>window.__walker&&__walker.P&&__walker.P.K,null,{timeout:30000});await p.waitForTimeout(800);
 for(const c of C){const sp=c.sp||SP;await p.evaluate(([kr,sp])=>{window.__kf={ph:0,sp};Object.assign(window.__KR,window.__KR0||(window.__KR0=Object.assign({},window.__KR)),kr)},[c,sp]);
  const rows=[];for(let i=0;i<24;i++){await p.evaluate(ph=>{window.__kf.ph=ph},i/24*2*Math.PI);await p.waitForTimeout(90);
   rows.push(await p.evaluate(()=>{const K=__walker.P.K,B=K.B,v=new THREE.Vector3(),y=n=>{B[n].updateWorldMatrix(true,false);return B[n].getWorldPosition(v).y-K.root.getWorldPosition(new THREE.Vector3()).y};
    return [y('pelvis'),y('foot_l'),y('foot_r'),K.Lt,K.Lc]}))}
  const pel=rows.map(r=>r[0]),fmin=rows.map(r=>Math.min(r[1],r[2]));
  console.log(JSON.stringify(c),'Lt,Lc',rows[0][3].toFixed(2),rows[0][4].toFixed(2));
  console.log(' pelvis cm:',pel.map(v=>(v*100).toFixed(0)).join(' '),' range',((Math.max(...pel)-Math.min(...pel))*100).toFixed(1));
  console.log(' lowfoot cm:',fmin.map(v=>(v*100).toFixed(0)).join(' '))}
 await b.close()})();
