// 한 페이지에서 K.wear로 차례로 갈아입혀 찍기(빠름). node gshot2.js <사진폴더> <번호목록파일> [face]
const {chromium}=require('playwright');const fs=require('fs');const [,,out,lf,mode]=process.argv;const ids=fs.readFileSync(lf,'utf8').split(/\s+/).filter(Boolean);
(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader']});
const p=await b.newPage({viewport:{width:390,height:844}});p.on('pageerror',e=>console.log('ERR',e.message));
// 한 페이지를 오래 쓰면 몸 모양이 조금씩 달라져서(가슴이 옆으로 넓어짐) 15개마다 새로 연다
const open=async id=>{await p.goto('http://127.0.0.1:8809/room1009/?dbg&outfit=mh'+id);await p.waitForFunction(()=>window.K&&K.ok,null,{timeout:120000});
await p.evaluate(()=>{document.getElementById('title').style.display='none';document.getElementById('kcv').style.opacity=1;
 for(const i of ['corr','doorL','door','btn','hint','msg']){const e=document.getElementById(i);if(e)e.style.visibility='hidden'}K.start()});await p.waitForTimeout(2500)};
let k=0;for(const id of ids){if(k++%15==0)await open(id);try{await p.evaluate(async id=>{await K.wear('mh'+id)},id);await p.waitForTimeout(700);
 for(const y of [0,Math.PI]){await p.evaluate(y=>{K.cam={d:4.7,y:1.0,ly:0.86};K.g.rotation.y=y},y);await p.waitForTimeout(350);await p.screenshot({path:`${out}/g_${id}_${y?180:0}.png`})}}catch(e){console.log('ERR',id,e.message)}}
await b.close()})();
