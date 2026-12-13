// 케이잭2 손 흔들기 점검: node wave_shots.js <폴더> [스타일 A] — K·잭이 흔들기(올림→흔듦→내림)를 30장으로. 서버 8802
const {chromium}=require('playwright'),path=require('path'),fs=require('fs');const [,,DIR,ST='A']=process.argv;fs.mkdirSync(DIR,{recursive:true});
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
const p=await b.newPage({viewport:{width:540,height:960}});p.on('pageerror',x=>console.log('ERR',x.message));p.on('console',m=>{if(m.text().startsWith('A '))console.log(m.text())});
await require('./hook.js')(p);await p.goto('http://127.0.0.1:8802/?city=manhattan&hour=17.6&wx=clear');await p.waitForTimeout(4000);
await p.click('#tapStart').catch(()=>{});await p.waitForTimeout(800);await p.click('#start').catch(()=>{});await p.waitForTimeout(8000);
await require('./lib.js').setup(p,{DPR:1});await p.addScriptTag({path:path.join(__dirname,'ik_page.js')});
await p.evaluate(async()=>{const G=__G;const e=G.DEDGES.filter(e=>e.name==='W 44 ST').sort((a,b)=>Math.hypot(a.mid.x-G.TSQ.x-120,a.mid.z-G.TSQ.z)-Math.hypot(b.mid.x-G.TSQ.x-120,b.mid.z-G.TSQ.z))[0],pt=G.edgeAt(e,e.len*.62),o=G.pedOffset(e,1);
 window.__S={x:pt.x-pt.dz*o,z:pt.z+pt.dx*o,dx:pt.dx,dz:pt.dz,n:[-pt.dz,pt.dx]};window.__k=await __load('kay','offknit_04');window.__j=await __load('jack','suit_02')});
const N=30,A0=0,B0=1.8;
for(let i=0;i<N;i++){const t=-0.4+i*(B0+0.9)/(N-1),side=i<15?0:1;   // 앞 15장 정면, 뒤 15장 비스듬히(같은 시각을 다시)
 const tt=-0.4+(i%15)*(B0+0.9)/14;
 await p.evaluate(([t,side,ST,A0,B0])=>{const S=__S,yaw=Math.atan2(S.dx,S.dz)+Math.PI,W=(f,s)=>[S.x+S.dx*f+S.n[0]*s,0,S.z+S.dz*f+S.n[1]*s],sm=x=>x<=0?0:x>=1?1:x*x*(3-2*x);
  const k=Math.min(sm((t-A0+.4)/.4),1-sm((t-B0)/.5));
  [[__k,.6],[__j,-.6]].forEach(([I,s])=>{I.root.position.set(...W(0,s));I.root.rotation.y=yaw;__G.kayModel.ch=I.ch;__G.kayWalk(I.K,1/30,0);I.root.updateMatrixWorld(true);if(k>0)__wave(I,ST,t-A0,k,'r');I.root.updateMatrixWorld(true)});
  const c=__cam;c.fov=38;c.updateProjectionMatrix();const cp=side?W(-6.0,-3.4):W(-7.0,0);c.position.set(cp[0],1.35,cp[2]);const l=W(0,0);c.lookAt(l[0],1.1,l[2]);__render()},[tt,side,ST,A0,B0]);
 await p.screenshot({path:path.join(DIR,'p_'+String(i).padStart(2,'0')+'.jpg'),quality:75})}
await b.close()})();
