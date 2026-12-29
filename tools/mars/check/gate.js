// Red Sand 감압 터널 시험: 문이 닫혀 있으면 막히고, 열면 기지 → 터널 → 바깥으로 나가고 다시 들어온다. 옆에서는 터널에 못 들어간다
// 쓰는 법: node tools/mars/check/gate.js  (U=실제 주소를 주면 그 주소로, 사진은 OUT 폴더에 gate_*.png)
const {chromium}=require('playwright'),http=require('http'),fs=require('fs'),path=require('path');const root=path.join(__dirname,'../../..'),O=(process.env.OUT||require('os').tmpdir())+'/';
let bad=0;const ok=(n,v,x)=>{if(!v)bad++;console.log(v?'ok  ':'FAIL',n,x===undefined?'':x)};
(async()=>{let s;const U=process.env.U||'http://localhost:8149/mars/';if(!process.env.U)s=http.createServer((q,r)=>{let p=q.url.split('?')[0];if(p.endsWith('/'))p+='index.html';try{const b=fs.readFileSync(root+p);r.writeHead(200,{'content-type':p.endsWith('js')?'text/javascript':p.endsWith('html')?'text/html':'image/webp'});r.end(b)}catch(e){r.writeHead(404);r.end()}}).listen(8149);
const b=await chromium.launch(),c=await b.newContext({locale:'ko-KR',viewport:{width:390,height:844},hasTouch:true,isMobile:true}),p=await c.newPage(),err=[];p.on('pageerror',e=>err.push(e.message.slice(0,160)));await c.route('**/gsi/**',r=>r.abort());
await p.goto(U+'?q=fix&t='+Date.now(),{waitUntil:'domcontentloaded'});await p.waitForTimeout(1500);await p.tap('#bNew');await p.waitForTimeout(900);
const at=(x,z,yaw,inn)=>p.evaluate(([x,z,y,i])=>{G.P.x=x;G.P.z=z;G.P.yaw=y;G.P.pitch=0;G.P.in=!!i},[x,z,yaw,inn]),pos=()=>p.evaluate(()=>[+G.P.x.toFixed(2),+G.P.z.toFixed(2),G.P.in]),walk=async(ms,stop)=>{await p.keyboard.down('KeyW');let l=null,t=0;while(t<ms){await p.waitForTimeout(200);t+=200;const q=await p.evaluate(()=>[G.P.x,G.P.z]);if(stop?stop(q):l&&Math.hypot(q[0]-l[0],q[1]-l[1])<.01)break;l=q}await p.keyboard.up('KeyW');await p.waitForTimeout(150)};
await at(0,6,Math.PI,1);await p.waitForTimeout(400);ok('기지 문 안내',(await p.textContent('#tip'))==='기지 문'&&(await p.innerText('#act')).includes('열기'));await p.screenshot({path:O+'gate_1in.png',timeout:40000});
await walk(6000);let q=await pos();ok('닫힌 기지 문에 막힘',q[1]<=7.36&&q[2],q);
await p.tap('#act');await p.waitForTimeout(700);await walk(6000,q=>q[1]>9.5);q=await pos();ok('기지 문 열고 터널로',q[1]>8.2&&q[1]<12.3&&q[2],q);await p.screenshot({path:O+'gate_2tube.png',timeout:40000});
await walk(6000);q=await pos();ok('닫힌 터널 문에 막힘(터널은 실내)',q[1]<=12.21&&q[2],q);ok('터널 문 안내',(await p.textContent('#tip'))==='터널 문');
await p.tap('#act');await p.waitForTimeout(200);ok('한쪽이 열리면 다른 쪽은 닫힘',await p.evaluate(()=>G.GATE[1].o>0&&G.GATE[0].o<=0));await p.waitForTimeout(500);await walk(6000,q=>q[1]>14);q=await pos();ok('터널 문 열고 바깥으로',q[1]>13&&!q[2],q);
ok('문이 저절로 닫힘',await p.waitForFunction(()=>G.GATE.every(g=>g.s<.1),null,{timeout:40000}).then(()=>true,()=>false));
await at(0,15,0);await p.waitForTimeout(400);await p.screenshot({path:O+'gate_3out.png',timeout:40000});ok('밖에서 터널 문 안내',(await p.textContent('#tip'))==='터널 문');await walk(6000);q=await pos();ok('밖에서 닫힌 문에 막힘',q[1]>=12.99&&q[1]<13.05&&!q[2],q);
await p.tap('#act');await p.waitForTimeout(700);await walk(8000);q=await pos();ok('터널 안 기지 문 앞에서 멈춤',q[1]>8.1&&q[1]<8.2&&q[2],q);await p.tap('#act');await p.waitForTimeout(700);await walk(6000,q=>q[1]<6);q=await pos();ok('밖에서 두 문을 열고 기지 안으로',q[1]<7.3&&q[2],q);
await at(1.3,6.6,Math.PI,1);await p.waitForTimeout(300);await p.tap('#act');await p.waitForTimeout(500);await walk(6000,q=>q[1]>9.5);q=await pos();ok('문 옆으로 비껴 걸어도 열린 문을 지남',q[1]>9.4&&q[2],q);
await at(6,10,Math.PI/2);await p.waitForTimeout(300);await walk(6000);q=await pos();ok('옆에서는 터널 벽에 막힘',q[0]>=2.29&&!q[2],q);
await at(8,13,.9);await p.evaluate(()=>{G.P.pitch=-.05});await p.waitForTimeout(500);await p.screenshot({path:O+'gate_4side.png',timeout:40000});
ok('오류 없음',err.length===0,err);await b.close();s&&s.close();console.log(bad?'FAIL '+bad+'개':'모두 통과');process.exit(bad?1:0)})().catch(e=>{console.log('FAIL',e.message.slice(0,300));process.exit(1)});
