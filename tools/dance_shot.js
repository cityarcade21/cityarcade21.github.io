// node shot.js <쿼리> <출력 폴더> <프레임 수|"t1,t2,..">  : cand.html을 정해진 시각마다 찍음(25fps)
const {chromium}=require('playwright'),path=require('path');
(async()=>{const [q,out,fr]=process.argv.slice(2);const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader']});
const p=await b.newPage({viewport:{width:1560,height:844},deviceScaleFactor:+(process.env.DPR||1)});p.on('console',m=>{if(m.type()==='error')console.log('ERR',m.text())});p.on('pageerror',e=>console.log('PERR',e.message));
await p.goto('http://127.0.0.1:8813/'+(process.env.PAGE||'dance/cand.html')+'?'+q);await p.waitForFunction(()=>window.__ok,null,{timeout:60000});
const ts=fr.includes(',')?fr.split(',').map(Number):[...Array(+fr).keys()].map(i=>i/25);
// 용수철이 이어지게 앞 시간부터 차례로 밟음
let last=0,k=0;for(const t of ts){for(let u=last+0.04;u<t-1e-6;u+=0.04)await p.evaluate(u=>__step(u),u);await p.evaluate(t=>__step(t),t);last=t;
 await p.screenshot({path:path.join(out,String(k++).padStart(5,'0')+'.png')})}
await b.close()})();
