// 행인 동작 확인: 걷기·무단횡단·도망·치임·싸움 상태가 여전히 돌아가는지, 행렬에 NaN이 없는지
const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
const p=await b.newPage({viewport:{width:390,height:844}});const e=[];p.on('pageerror',x=>e.push(x.message));
await p.route(/fonts\.|open-meteo|script\.google|googleusercontent/,r=>r.abort());await p.addInitScript(()=>{try{localStorage.setItem('ca-player',JSON.stringify({char:'kay',pid:'qa0',name:'qa',sent:1}))}catch(e){}});
await p.goto('http://127.0.0.1:8765/?city=manhattan&hour=14');await p.waitForTimeout(5000);
await p.click('#tapStart').catch(()=>{});await p.waitForTimeout(800);await p.evaluate(()=>document.getElementById('start')&&document.getElementById('start').click());await p.waitForTimeout(5000);
const snap=()=>p.evaluate(()=>{const {peds,PED}=__ped,c={};for(const q of peds)c[q.state]=(c[q.state]||0)+1;let nan=0;for(const m of Object.values(PED))for(const v of m.instanceMatrix.array)if(!isFinite(v))nan++;return {c,nan,p:peds.slice(0,40).map(q=>[q.x,q.z])}});
const a=await snap();
// 강제로: 한 명은 무단횡단, 가까운 한 명 앞에 차를 세게 몰아 도망·치임을 확인한다
await p.evaluate(()=>{const {peds}=__ped;const w=peds.filter(q=>q.state==='walk'&&q.e.drive&&q.e.len>30);if(w[0]){w[0].state='cross';w[0].toff=-w[0].off;w[0].csp=2}window.__cr=w[0]});
await p.keyboard.down('ArrowUp');const seen={};
for(let i=0;i<40;i++){await p.waitForTimeout(500);const s=await p.evaluate(()=>{const {peds,act}=__ped;
  // 내 차 바로 앞 6m에 걷는 사람 하나를 옮겨 놓는다(치임 확인)
  if(Math.hypot(act.vx||0,act.vz||0)>6){const q=peds.find(q=>q.state==='walk'&&q!==window.__cr);if(q&&!window.__hitq){q.x=act.x+Math.sin(act.h)*5;q.z=act.z+Math.cos(act.h)*5;window.__hitq=q}}
  const c={};for(const q of peds)c[q.state]=1;return {c,hit:window.__hitq&&window.__hitq.state,cr:window.__cr&&[window.__cr.state,Math.sign(window.__cr.off)===Math.sign(window.__cr.toff)]}});
  Object.assign(seen,s.c);seen._hit=s.hit||seen._hit;seen._cr=s.cr;if(s.hit==='dead')seen._dead=1}
await p.keyboard.up('ArrowUp');const z=await snap();let moved=0;for(let i=0;i<40;i++)if(Math.hypot(a.p[i][0]-z.p[i][0],a.p[i][1]-z.p[i][1])>1)moved++;
await p.screenshot({path:''+(process.argv[2]||'/tmp/ped_game.png')+''});
console.log(JSON.stringify({before:a.c,after:z.c,nan:a.nan+z.nan,moved,seen}),e.slice(0,3));await b.close()})();
