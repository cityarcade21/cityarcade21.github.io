// 차가 갈 수 있는 곳 지도: node tools/tests/drive_map.js <저장.png> <쿼리> <반경m> <가운데x> <가운데z> <칸m>. 회색=차 가운데가 갈 수 있음(d>=1.35), 주황=차도지만 차 반지름 때문에 못 감, 검정=길 밖. 서버 8765
const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
const p=await b.newPage({viewport:{width:600,height:400}});
await p.route(/fonts\.|open-meteo|script\.google|googleusercontent/,r=>r.abort());await p.route(/\/(index\.html)?(\?.*)?$/,async r=>{const f=await r.fetch();let t=await f.text();t=t.replace('const DRIVE_Q=capHash(DRIVE_S.concat(ISL_S,ISL_S.deep),20,4);',m=>m+'window.__RD=(x,z,o)=>roadDepth(DRIVE_Q,x,z,o);window.__DE=DEDGES;');r.fulfill({response:f,body:t})});await p.addInitScript(()=>{try{localStorage.setItem('ca-player',JSON.stringify({char:'kay',pid:'qa0',name:'qa',sent:1}))}catch(e){}});
await p.goto('http://127.0.0.1:8765/'+(process.argv[3]||'?city=seoul'));await p.waitForTimeout(9000);
const R=+process.argv[4]||90,CX0=+process.argv[5]||0,CZ0=+process.argv[6]||0,ST=+process.argv[7]||.5;
const r=await p.evaluate(([R,CX0,CZ0,ST])=>{const q={d:0,nx:0,nz:0,e:null};const N=Math.round(2*R/ST),PX=Math.max(1,Math.round(720/N));
 const c=document.createElement('canvas');c.width=c.height=N*PX;const g=c.getContext('2d');
 for(let j=0;j<N;j++)for(let i=0;i<N;i++){const x=CX0-R+i*ST,z=CZ0-R+j*ST;__RD(x,z,q);const d=q.d;
  g.fillStyle=d>=1.35?'#888':d>=0?'#c84':'#222';g.fillRect(i*PX,j*PX,PX,PX)}
 // street names
 g.fillStyle='#0f0';g.font='12px sans-serif';const seen=new Set();for(const e of __DE){const m=e.pts[Math.floor(e.pts.length/2)];if(Math.abs(m[0]-CX0)<R&&Math.abs(m[1]-CZ0)<R){g.fillText((e.name||'?').slice(0,18)+(e.ow?'>':''),(m[0]-CX0+R)/ST*PX,(m[1]-CZ0+R)/ST*PX)}}
 g.strokeStyle='#f00';g.beginPath();g.stroke();
 return {img:c.toDataURL(),jisl:window.__jisl}},[R,CX0,CZ0,ST]);
require('fs').writeFileSync(process.argv[2],Buffer.from(r.img.split(',')[1],'base64'));console.log(JSON.stringify(r.jisl));await b.close()})();
