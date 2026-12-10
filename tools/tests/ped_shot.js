// node pedshot.js <쿼리> <저장앞글자> : 행인 14명을 한 줄로 세워 앞·뒤·옆에서 찍는다
const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
const p=await b.newPage({viewport:{width:900,height:600}});const e=[];p.on('pageerror',x=>e.push(x.message));p.on('console',m=>{if(m.type()==='error'||/WebGL|shader/i.test(m.text()))e.push(m.text().slice(0,600))});
await p.route(/fonts\.|open-meteo|script\.google|googleusercontent/,r=>r.abort());await p.addInitScript(()=>{try{localStorage.setItem('ca-player',JSON.stringify({char:'kay',pid:'qa0',name:'qa',sent:1}))}catch(e){}});
await p.goto('http://127.0.0.1:8765/'+process.argv[2]);await p.waitForTimeout(5000);
await p.click('#tapStart').catch(()=>{});await p.waitForTimeout(800);await p.evaluate(()=>document.getElementById('start')&&document.getElementById('start').click());await p.waitForTimeout(6000);
const info=await p.evaluate((process_all)=>{const {peds,PED,PB,upd:updatePeds,act}=__ped;const T=THREE,r=__R,out={rev:T.REVISION,n:peds.length,tris:Object.fromEntries(Object.entries(PED).map(([k,m])=>[k,m.geometry.index.count/3+"+"+__ped.PEDX[k].geometry.index.count/3]))};
 const N=14,fx=Math.sin(act.h),fz=Math.cos(act.h),cx=act.x+fx*12,cz=act.z+fz*12;
 for(let i=0;i<N;i++){const q=peds[i],o=(i-(N-1)/2)*.8;q.x=cx-fz*o;q.z=cz+fx*o;q.h=act.h+Math.PI;q.state='watch';q.foe=null;q.t=0;q.dur=1e9;q.ph=i*.9}
 peds[13].state='flee';peds[13].up=true;peds[13].fx=0;peds[13].fz=0;peds[13].t=0;
 // 앞 14명은 뽑힌 그대로 둔다. 인자 4번째가 all이면 조각을 종류별로 억지로 켠다
 if(process_all){const {pbM,PED_A}=__ped,P=PB,S=[[P.HS,P.SL,P.SR,P.PRINT],[P.HS,P.HL,P.STRAP,P.BAG,P.SL,P.SR,P.LSLV,P.SHIRTV,P.COLLAR,P.GSQ],[P.HS,P.CAP,P.PACK,P.SL,P.SR,P.HOOD,P.LSLV,P.BEARD],[P.HS,P.BOB,P.COAT,P.BELT,P.COLLAR,P.SHIRTV,P.LSLV,P.SL,P.PHONE],[P.AFRO,P.STRAP,P.CROSS,P.CUP,P.SR,P.SKIRT,P.GAV],[P.BUZZ,P.FEDORA,P.SL,P.BRIEF,P.SR,P.SHIRTV,P.TIE,P.COLLAR,P.LSLV,P.MUST],[P.HS,P.BUN,P.SL,P.TOTE,P.SR,P.SKIRT,P.LSLV],[P.HS,P.BEANIE,P.PUFF,P.LSLV,P.SL,P.SR],[P.HS,P.HPH,P.STRIPE,P.LSLV,P.SL,P.SR],[P.HS,P.SHORTS,P.SL,P.SHOP,P.SR],[P.HS,P.HL,P.COAT,P.SCARF,P.LSLV,P.SL,P.SR,P.CARRY],[P.HEM,P.LSLV,P.SL,P.SR,P.CATBOX,P.BEARD]];
  S.forEach((a,i)=>{const q=peds[i];q.mk=q.mk0=pbM(...a,...(a.includes(P.CAP)||a.includes(P.BEANIE)?[P.DOME]:[]));q.lh=a.includes(P.CUP)?1:a.includes(P.TOTE)||a.includes(P.SHOP)?2:0;q.rh=a.includes(P.PHONE)?1:a.includes(P.BRIEF)||a.includes(P.CATBOX)?2:a.includes(P.CARRY)?3:0})}
 if(__ped.PET)__ped.PET.list.forEach((p,i)=>{p.q=peds[i%5*2+1];p.br=i%5;p.far=true});
 const save=updatePeds;const hold=peds.slice(0,N).map(q=>[q,q.x,q.z,q.h,q.state]);
 window.__shot=(c,l)=>{for(const [q,x,z,h,s] of hold){q.x=x;q.z=z;q.h=h;if(s!=='flee')q.state=s}updatePeds(0);for(const [q,x,z,h] of hold){q.x=x;q.z=z}updatePeds(0);__scene.traverse(o=>{if(o.isMesh)o.visible=true});const cam=new T.PerspectiveCamera(32,1.5,.1,1500);cam.position.set(...c);cam.lookAt(...l);r.render(__scene,cam);return r.domElement.toDataURL()};
 out.cols=Array.from(__ped.PED_COLS.array.slice(0,24)).map(v=>v.toString(16));out.c=[cx,cz,fx,fz];out.pets=__ped.PET?__ped.PET.list.length:0;return out},process.argv[4]==='all');
const [cx,cz,fx,fz]=info.c;
for(const [tag,d,side,h] of [['front',-9,0,1.5],['back',9,0,1.6],['side',-6,6,1.6],['close',-2.2,-1.2,1.62],['near',-1.5,1.0,1.7]]){const d64=await p.evaluate(([c,l])=>__shot(c,l),[[cx+fx*d-fz*side,h,cz+fz*d+fx*side],[cx-(tag==='close'?fz*-1.2:tag==='near'?fz*.4:0),tag==='close'||tag==='near'?1.55:1.0,cz+(tag==='close'?fx*-1.2:tag==='near'?fx*.4:0)]]);
 require('fs').writeFileSync(process.argv[3]+tag+'.png',Buffer.from(d64.split(',')[1],'base64'))}
delete info.c;console.log(JSON.stringify(info),e.slice(0,5));await b.close()})();
