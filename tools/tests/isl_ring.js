// 사거리 섬 지운 자리 둘레 "못 가는 고리" 전체 조사: node tools/tests/isl_ring.js <도시들,> [저장앞글자]  (서버 8765)
// 섬 캡슐을 3.4m로 넓혔을 때 갈 수 있게 되는 칸(지금은 차 가운데가 못 들어감)을 고리로 센다. 섬마다 위치·고리 넓이, 저장앞글자를 주면 섬마다 그림
const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
for(const city of process.argv[2].split(',')){const p=await b.newPage({viewport:{width:400,height:300}});
await p.route(/fonts\.|open-meteo|script\.google|googleusercontent/,r=>r.abort());
await p.route(/\/(index\.html)?(\?.*)?$/,async r=>{const f=await r.fetch();let t=await f.text();t=t.replace('const DRIVE_Q=capHash(DRIVE_S.concat(ISL_S,ISL_S.deep),20,4);',m=>m+`window.__RING=()=>{const Q2=capHash(DRIVE_S.concat(ISL_S.map(s=>Object.assign({},s,{hw:3.4}))),20,4),a={},c={};const cl=[];
for(const s of ISL_S){let k=cl.find(o=>Math.min(s.ax,s.bx)<o.x1+2&&Math.max(s.ax,s.bx)>o.x0-2&&s.az<o.z1+2&&s.az>o.z0-2);if(!k)cl.push(k={x0:1e9,x1:-1e9,z0:1e9,z1:-1e9,segs:[]});k.segs.push(s);k.x0=Math.min(k.x0,s.ax,s.bx);k.x1=Math.max(k.x1,s.ax,s.bx);k.z0=Math.min(k.z0,s.az);k.z1=Math.max(k.z1,s.az)}
const ST=.2,out=[];for(const k of cl){let n=0,m=0;for(let x=k.x0-4;x<=k.x1+4;x+=ST)for(let z=k.z0-4;z<=k.z1+4;z+=ST){roadDepth(DRIVE_Q,x,z,a);roadDepth(Q2,x,z,c);if(a.d<1.35&&c.d>=1.35)n++;if(a.d<0&&c.d>=0)m++}
out.push({x:+((k.x0+k.x1)/2).toFixed(1),z:+((k.z0+k.z1)/2).toFixed(1),len:+Math.hypot(k.x1-k.x0,k.z1-k.z0).toFixed(1),ring:+(n*ST*ST).toFixed(1),grow:+(m*ST*ST).toFixed(1),name:(k.segs[0].e&&k.segs[0].e.name)||'?'})}return out};`);r.fulfill({response:f,body:t})});
await p.goto('http://127.0.0.1:8765/?city='+city);await p.waitForTimeout(9000);
const r=await p.evaluate(()=>window.__RING?window.__RING():null).catch(e=>'ERR '+e.message);
console.log(city, r===null?'(섬 없음/로드 안 됨)':JSON.stringify(r));await p.close()}
await b.close()})();
