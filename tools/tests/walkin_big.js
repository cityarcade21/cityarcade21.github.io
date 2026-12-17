// 큰 걸어 들어가는 곳 시험(엔진 X.walkIn의 방 여러 칸·큰 홀): node tools/tests/walkin_big.js <저장앞글자> [쿼리] [x,z 건물 안 점] (서버 8765)
// 그 점이 든 건물의 가장 긴 벽에 "문만 뚫은 현관 → 큰 홀(+옆방)"과 "통유리 로비 → 식사 공간"을 임시로 붙여 밖·안 사진과 막힘 값을 낸다. 게임 파일은 안 바꿈
const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
const p=await b.newPage({viewport:{width:900,height:600}});const er=[];p.on('pageerror',x=>er.push(x.message));
await p.route(/fonts\.|open-meteo|script\.google|googleusercontent/,r=>r.abort());await p.addInitScript(()=>{try{localStorage.setItem('ca-player',JSON.stringify({char:'kay',pid:'qa0',name:'qa',sent:1}))}catch(e){}});
const pt=(process.argv[4]||'739,614').split(',').map(Number);
await p.goto('http://127.0.0.1:8765/'+(process.argv[3]||'?city=manhattan&hour=14'));await p.waitForTimeout(5000);
await p.click('#tapStart').catch(()=>{});await p.waitForTimeout(800);await p.evaluate(()=>document.getElementById('start')&&document.getElementById('start').click());await p.waitForTimeout(9000);
const r=await p.evaluate(([px,pz])=>{const T=window.__wiT,B=T.inBuilding(px,pz,0);if(!B)return {err:'no building'};const P=B.pts;let cx=0,cz=0;for(const q of P){cx+=q[0]/P.length;cz+=q[1]/P.length}
  const edges=P.map((a,i)=>{const c=P[(i+1)%P.length],dx=c[0]-a[0],dz=c[1]-a[1],L=Math.hypot(dx,dz);let nx=dz/L,nz=-dx/L;const mx=(a[0]+c[0])/2,mz=(a[1]+c[1])/2;if((mx-cx)*nx+(mz-cz)*nz<0){nx=-nx;nz=-nz}return {L,mx,mz,nx,nz}}).sort((a,b)=>b.L-a.L);
  const out={h:B.h,bb:B.bb.map(v=>+v.toFixed(0)),edges:edges.slice(0,4).map(e=>+e.L.toFixed(1)),shots:{}},K={wall:0x8a7a60,floor:0x5a4a3a,counter:0x5a4030,table:0x8a6a48,chair:0x2a4a6a,ceil:0x3a6a6a,ceilE:0};
  const mk=(e,name,o)=>{T.walkIn(Object.assign({name,x:e.mx+e.nx*.12,z:e.mz+e.nz*.12,nx:e.nx,nz:e.nz,k:K},o));return window.__wi.find(q=>q.name===name)};
  const E0=edges[0],E1=edges[1];
  // ① 문만 뚫은 현관(12×5, 문 3개) → 큰 홀(안쪽) + 옆방
  const big=mk(E0,'bigHall',{w:12,d:5,gh:3.6,h:6,front:'doors',doors:[-4,0,4],dh:1,bare:true,rooms:[{u:0,s:5,w:Math.min(60,E0.L-6),d:30,h:Math.min(30,B.h-2),door:[{at:-4,hw:1.5,h:4},{at:4,hw:1.5,h:4}],bare:true,k:{wall:0x6a7a5a,floor:0x504838}},{u:Math.min(60,E0.L-6)/2+5,s:15,w:10,d:10,h:4,from:1,door:{hw:1.2},tables:true,k:{wall:0x7a5a6a}}]});
  // ② 통유리 로비 → 뒤 식사 공간(탁자) → 옆 프런트(계산대)
  const lob=mk(E1,'lobby',{w:Math.min(14,E1.L-2),d:7,gh:3.6,h:4.5,k:Object.assign({empty:1},K),rooms:[{u:3,s:7,w:12,d:8,door:{at:0,hw:1.4},tables:true,k:{empty:0,wall:0x5a6a8a}},{u:-6,s:7,w:6,d:6,from:0,door:{at:-5,hw:1},counter:true,k:{wall:0x8a5a4a}}]});
  window.__scene.traverse(o=>{if(o.isMesh||o.isGroup)o.visible=true});
  const W=(e,u,s,y)=>[e.x+u*e.nz-s*e.nx,y,e.z-u*e.nx-s*e.nz],blk=(e,u,s)=>{const q=W(e,u,s,0);return u+','+s+':'+window.__wiBlock(q[0],q[2])},ib=(e,u,s,w)=>{const q=W(e,u,s,0);return !!T.inBuilding(q[0],q[2],.36,w)};
  out.big=[[0,-2],[0,.5],[2,.5],[0,2.5],[0,4.9],[-4,5],[-4,6],[0,20],[25,20],[Math.min(60,E0.L-6)/2,20],[Math.min(60,E0.L-6)/2+5,20],[0,34.9]].map(q=>blk(big,...q)).join(' ');
  out.lob=[[0,.5],[5,.2],[0,3],[0,7],[0,8],[3,12],[-5,7],[-5,9],[-2.9,10],[8.5,3]].map(q=>blk(lob,...q)).join(' ');
  out.open=['walk '+ib(big,0,20,1),'car '+ib(big,0,20,0),'bound '+big.bound+'/'+lob.bound].join(' ');
  const R=window.__R,shot=(k,c,l)=>{const cam=new window.THREE.PerspectiveCamera(65,1.5,.1,1500);cam.position.set(...c);cam.lookAt(...l);R.render(window.__scene,cam);out.shots[k]=R.domElement.toDataURL('image/jpeg',.8)};
  shot('big_o',W(big,6,-14,1.7),W(big,0,2,2));shot('big_v',W(big,-4,2.5,1.6),W(big,2,20,3));shot('big_h',W(big,-22,8,1.6),W(big,20,34,8));shot('big_back',W(big,10,28,1.6),W(big,-2,5,2));shot('big_b2',W(big,0,30,1.6),W(big,0,0,2));shot('big_top',W(big,0,-40,70),W(big,0,15,0));
  shot('lob_o',W(lob,4,-10,1.7),W(lob,0,3,1.6));shot('lob_i',W(lob,-5,1,1.6),W(lob,4,12,1.2));shot('lob_r',W(lob,7,14,1.6),W(lob,-4,2,1.2));
  out.calls=R.info.render.calls;return out},pt);
if(r.shots)for(const k in r.shots)require('fs').writeFileSync(process.argv[2]+k+'.jpg',Buffer.from(r.shots[k].split(',')[1],'base64'));delete r.shots;console.log(JSON.stringify(r),er.slice(0,3));await b.close()})();
