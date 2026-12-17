// 걸어 들어가는 가게 찍기: node tools/tests/walkin_shot.js <저장앞글자> '<쿼리>' (서버 8765). window.__wi 가게마다 밖(_o)·안(_i) 사진, 문·안·유리·벽 막힘 확인 출력
const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
const p=await b.newPage({viewport:{width:900,height:600}});const er=[];p.on('pageerror',x=>er.push(x.message));
await p.route(/fonts\.|open-meteo|script\.google|googleusercontent/,r=>r.abort());await p.addInitScript(()=>{try{localStorage.setItem('ca-player',JSON.stringify({char:'kay',pid:'qa0',name:'qa',sent:1}))}catch(e){}});
await p.goto('http://127.0.0.1:8765/'+process.argv[3]);await p.waitForTimeout(5000);
await p.click('#tapStart').catch(()=>{});await p.waitForTimeout(800);await p.evaluate(()=>document.getElementById('start')&&document.getElementById('start').click());await p.waitForTimeout(7000);
const names=await p.evaluate(()=>(window.__wi||[]).map(e=>e.name));console.log('shops',names.join(','));
for(const nm of names){const r=await p.evaluate(nm=>{const e=window.__wi.find(q=>q.name===nm),T=window.THREE,R=window.__R;window.__scene.traverse(o=>{if(o.isMesh||o.isGroup)o.visible=true});
  const W=(u,s,y)=>[e.x+u*e.nz-s*e.nx,y,e.z-u*e.nx-s*e.nz];const out={};
  const chk=[];for(const [u,s] of [[0,-2],[0,.3],[0,2],[e.w/2-.5,1.5],[e.w/2-.5,.15],[0,e.d-.2]])chk.push(s+':'+(([x,,z])=>{const a=window.__wiBlock?window.__wiBlock(x,z):undefined;return a===undefined&&window.__cuWalk?window.__cuWalk(x,z).wb:a})(W(u,s,0)));out.chk=chk.join(' ');out.b=!!e.b;
  for(const [k,c,l] of [['o',W(0,-8,1.7),W(0,2,1.6)],['i',W(-e.w/2+.6,1,1.6),W(e.w/4,e.d,1.2)]]){const cam=new T.PerspectiveCamera(60,1.5,.1,1500);cam.position.set(...c);cam.lookAt(...l);R.render(window.__scene,cam);out[k]=R.domElement.toDataURL('image/jpeg',.8)}return out},nm);
  for(const k of ['o','i'])require('fs').writeFileSync(process.argv[2]+nm+'_'+k+'.jpg',Buffer.from(r[k].split(',')[1],'base64'));console.log(nm,r.chk,'b',r.b)}
console.log(er.slice(0,3));await b.close()})();
