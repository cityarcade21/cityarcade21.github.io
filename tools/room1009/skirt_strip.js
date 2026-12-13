// 치마 점검 사진(2026-12-12 룸1009호8, 스킬 skirt-fix): 몸짓을 실행하며 다리 쪽을 여러 장 찍어 몸짓마다 한 줄로 붙임
// 사용: 저장소 맨 위에서 python3 -m http.server 8811 --bind 127.0.0.1 켜고
//   node tools/room1009/skirt_strip.js <저장.png> <옷 id> <몸짓,몸짓,...>   예) ... out.png slip_01 m044,m069,kick
//   환경: N=칸 수(7), IV=찍는 간격 ms(250, 100 권장), TMP=조각 그림 폴더(/tmp). 끝나면 서버 끄기
// 카메라는 다리가 보이게 고정(d 3.2). 여러 옷을 동시에 돌려도 조각 이름이 옷 id로 나뉨
const {chromium}=require('playwright');const fs=require('fs');
const [,,out,outfit,gl]=process.argv;const gs=gl.split(',');const N=+process.env.N||7,IV=+process.env.IV||0,TMP=process.env.TMP||'/tmp';
(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader']});
const p=await b.newPage({viewport:{width:390,height:844},deviceScaleFactor:1});
p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto('http://127.0.0.1:8811/room1009/?dbg&outfit='+outfit);
await p.waitForFunction(()=>window.K&&K.ok,null,{timeout:90000});
await p.evaluate(()=>{document.getElementById('title').style.display='none';document.getElementById('kcv').style.opacity=1;
 for(const id of ['corr','doorL','door','btn','hint','msg'])try{const e=document.getElementById(id);if(e)e.style.visibility='hidden'}catch(e){}K.start()});
await p.evaluate(()=>setInterval(()=>{K.cam=Object.assign(K.cam||{},{d:3.2,y:.75,ly:.7})},5));
await p.waitForTimeout(1500);
const rows=[];
for(const g of gs){const shots=[];
 const dur=await p.evaluate(g=>{window.__done=0;const t0=performance.now();Promise.resolve(R9.GEST[g](0)).then(()=>{window.__done=performance.now()-t0});return 1},g);
 // 길이 모르니 먼저 0.3초 간격으로 찍고 끝나면 고르게 N장 고름
 const all=[];for(let i=0;i<80;i++){await p.waitForTimeout(IV||250);all.push(await p.screenshot({clip:{x:70,y:300,width:250,height:420}}));if(await p.evaluate(()=>window.__done))break}
 for(let i=0;i<N;i++)shots.push(all[Math.min(all.length-1,Math.round((i+.5)*all.length/N))]);
 shots.forEach((s,i)=>fs.writeFileSync(`${TMP}/f_${outfit}_${g}_${i}.png`,s));rows.push(g);await p.waitForTimeout(600)}
await b.close();
require('child_process').execSync(`python3 ${__dirname}/skirt_join.py ${out} ${N} ${outfit} ${rows.join(',')} ${TMP}`)})();
