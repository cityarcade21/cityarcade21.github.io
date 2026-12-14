// 잭 쉐도우 복싱 릴스(2026-12-14 잭복싱2): node tools/tests/jack_shadow_reel.js <저장 폴더>  (서버 8802, 1080×1920 30fps 프레임 PNG + times.json)
// 동작은 moves100.json의 값을 이어 붙임. 동작마다 u .02→.78(가드 유지 구간)로 움직여 동작 사이에 팔이 내려가지 않게 함(st.a .01).
// FRAMES=시작,끝 프레임만 다시 찍기(나머지는 폴더에 있는 것 그대로). PREVIEW=1이면 동작마다 한 장만 찍음(구도 확인용). 브라우저 시계를 멈춰 1/30초씩 넘기며 찍음(행인·차가 순간이동하지 않게). 소리는 jack_shadow_reel_mix.py가 times.json으로 합성. FIT 옷(기본 suit_01), CAMB 카메라
const {chromium}=require('playwright');const fs=require('fs');
const [,,OUT]=process.argv;const BASE='http://127.0.0.1:8802/',FPS=30;
const MJ=JSON.parse(fs.readFileSync(__dirname+'/jack_shadow/moves100.json','utf8')),BY=Object.fromEntries(MJ.moves.map(m=>[m.n,m]));
const ST0={fs:1,ff:[.05,.17],fr:[-.12,-.2],bl:25,sq:.05,hl:25,fy:[-10,-50],piv:35,nk:.5,wr:1,fc:88,th:[[.57,.8,-.26],[.75,.42,.5],[.46,0,.89]],a:.01};
// [moves100 이름, 길이 초]
const SEQ=[['guard_0',.4],['jab_hit',.5],['guard_0',.25],['jab_hit',.5],['straight_hit',.6],['hook_hit',.7],['weave_0',.8],['guard_0',.45],['uppercut_hit',.65],['lhook_hit',.7],['guard_0',.4],['bjab_hit',.5],['rbhook_hit',.7],['duck_low',.75],['guard_0',.4],['overhand_hit',.75],['slipR',.6],['slipL',.6],['guard_0',.3],['jabstep_hit',.55],['onetwo_A',.6],['lupper_hit',.7],['hook_hit',.65],['pull',.65],['guard_0',.4],['straight_hit',.6],['guard_0',.3]];
// 발놀림(2026-12-15 사용자 '가만히 서서 하지 말고 복싱 액션처럼 돌면서'): 앞 1.25m에 가상의 상대 O를 두고 그 둘레를 돈다. [초, 각도(도, +는 잭의 왼쪽으로 돎), 거리 m]. 콤보 때 들어가고(0.95~1.05) 피할 때 빠진다(1.4)
const PATH=[[0,0,1.25],[1.3,-40,1.25],[2.3,-48,1.0],[3.6,-48,1.02],[4.6,-32,1.45],[6.2,25,1.3],[7.4,45,1.05],[8.8,45,1.05],[10.0,15,1.35],[11.2,-12,1.3],[12.0,-12,0.95],[13.0,-6,1.0],[13.8,8,1.42],[15.5,25,1.35]];
// 컷(2026-12-15 사용자 '다양한 샷으로 15초 릴스'): [시작 초, 끝 초, 각도 a(도, 0=잭 앞, -=잭 오른쪽, +=왼쪽, 180=뒤) 시작→끝, 거리 m 시작→끝, 카메라 높이 m 시작→끝, 볼 높이 m, 볼 자리 앞쪽 m]. NOSHOTS=1이면 예전 따라가는 카메라
const SHOTS=[[0,1.15,[-40,-35],[2.8,2.3],[.45,.55],1.2,0],[1.15,2.25,[-30,-25],[1.75,1.65],[1.5,1.5],1.35,0],[2.25,2.95,[150,158],[1.7,1.65],[1.6,1.6],1.3,.25],[2.95,4.2,[-90,-85],[2.8,2.8],[1.1,1.1],1.0,0],
 [4.2,5.55,[-65,10],[2.0,2.0],[1.4,1.45],1.3,0],[5.55,7.15,[-35,-28],[1.75,1.6],[.9,.95],1.1,0],[7.15,8.3,[-45,-40],[2.6,2.4],[3.6,3.4],.9,0],[8.3,10.25,[-12,-8],[1.45,1.35],[1.55,1.55],1.5,0],
 [10.25,11.7,[95,100],[3.0,2.9],[1.2,1.2],1.0,0],[11.7,13.05,[-105,-35],[1.8,1.8],[.85,.9],1.15,0],[13.05,15.1,[-35,-35],[1.6,3.4],[1.25,1.6],1.2,0]];
const PV=new Set(SHOTS.flatMap(s=>[Math.round((s[0]+.12)*30),Math.round((s[0]+s[1])/2*30)]));   // PREVIEW=shots: 컷마다 시작·가운데 두 장
const shotAt=(t,B)=>{const S=SHOTS.find(s=>t<s[1])||SHOTS[SHOTS.length-1],k=Math.min(1,Math.max(0,(t-S[0])/(S[1]-S[0]))),L=(v)=>v[0]+(v[1]-v[0])*k,a=B.h+L(S[2])*Math.PI/180,d=L(S[3]);
 const lx=B.x+Math.sin(B.h)*S[6],lz=B.z+Math.cos(B.h)*S[6];return {p:[B.x+d*Math.sin(a),L(S[4]),B.z+d*Math.cos(a)],l:[lx,S[5],lz]}};
const CAMB=(process.env.CAMB||'2.5,1.6,0,1.15').split(',').map(Number),Y0=+(process.env.Y0||2.35),Y1=+(process.env.Y1||1.55);
(async()=>{fs.mkdirSync(OUT,{recursive:true});const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 const ctx=await b.newContext({viewport:{width:405,height:720},deviceScaleFactor:8/3,hasTouch:true,isMobile:true});const p=await ctx.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));
 await p.route(/fonts\.|open-meteo|script\.google|googleusercontent/,r=>r.abort());
 await p.route(/chars\/jack\/outfits\/list\.json/,async r=>{const j=JSON.parse(fs.readFileSync(__dirname+'/../../chars/jack/outfits/list.json','utf8')).filter(o=>o.id===(process.env.FIT||'suit_01'));r.fulfill({contentType:'application/json',body:JSON.stringify(j)})});
 await p.route(u=>/127\.0\.0\.1:8802\/(\?|index\.html)/.test(u.href||u),async r=>{let t=fs.readFileSync(__dirname+'/../../index.html','utf8');const [cb,cu,cl,cy]=CAMB;
   const a='let back=onFoot?4.4:8.6+sp*.06,up=onFoot?2.5+walker.y:3.5+sp*.025;',b2='camLook.set(act.x+fx*(onFoot?2:5),onFoot?1.45+walker.y:1.2,act.z+fz*(onFoot?2:5));';if(!t.includes(a)||!t.includes(b2))throw new Error('patch');
   t=t.replace(a,`let back=onFoot?${cb}:8.6+sp*.06,up=onFoot?${cu}+walker.y:3.5+sp*.025;`).replace(b2,`camLook.set(act.x+fx*${cl},${cy}+walker.y,act.z+fz*${cl});if(window.__cam){const C=window.__cam;camera.position.set(C.p[0],C.p[1]+walker.y,C.p[2]);camPos.copy(camera.position);camLook.set(C.l[0],C.l[1]+walker.y,C.l[2])}`);r.fulfill({contentType:'text/html',body:t})});
 await p.addInitScript(()=>{try{localStorage.setItem('ca-player',JSON.stringify({char:'jack',pid:'qa0',name:'ClaudeTest',sent:1}))}catch(e){}});
 await p.clock.install();
 await p.goto(`${BASE}?city=manhattan&hour=14&wx=clear&char=jack`);
 await p.waitForFunction(()=>window.__cityReady&&document.getElementById('start'),null,{timeout:120000});await p.waitForTimeout(1500);await p.evaluate(()=>document.getElementById('start').click());await p.waitForTimeout(4000);
 await p.keyboard.press('KeyF');await p.waitForFunction(()=>window.__walker&&__walker.P&&__walker.P.K,null,{timeout:30000});await p.waitForTimeout(800);
 await p.evaluate(MV=>{window.__h0=__walker.h;__walker.x+=Math.sin(__walker.h)*MV;__walker.z+=Math.cos(__walker.h)*MV;document.querySelectorAll('#hud,#touch,#b-ab,#b-foot,#toast,#ksub').forEach(e=>e&&(e.style.visibility='hidden'))},9);
 const set=async(f,cam)=>p.evaluate(([f,cam])=>{if(cam.x!=null){__walker.x=cam.x;__walker.z=cam.z;__walker.h=cam.h}else __walker.h=window.__h0;__walker.camYaw=cam.yaw;window.__cam=cam.shot||null;window.__pf=f;if(window.__player&&__player.mesh)__player.mesh.visible=false;for(const t of window.__traffic||[])if(t.mesh&&Math.hypot(t.x-__walker.x,t.z-__walker.z)<60)t.mesh.visible=false},[f,cam]);
 const pose=(m,u,k)=>{const st=Object.assign({},window_PU_st,ST0);if(m.st)for(const key in m.st)st[key]=st[key].map((v,i)=>v+(m.st[key][i]-v)*k);const c=JSON.parse(JSON.stringify(m.c));c.c=Object.assign({},PUc,MJ.G);return {u,c,st}};
 const [window_PU_st,PUc]=await p.evaluate(()=>[__PU.st,__PU.c]);const [X0,Z0,H0]=await p.evaluate(()=>[__walker.x,__walker.z,__walker.h]);
 /* 발놀림: 몸(B)은 PATH를 따라 상대 O 둘레를 돌고, 발은 땅에 디딘 채 있다가 원하는 자리에서 7cm(또는 돌아간 각도) 넘게 벌어지면 0.13초 동안 밀며 옮긴다(복싱 스텝: 한 발씩, 가는 쪽 발 먼저).
    디딘 발 자리를 몸 기준 값(st.ff·fr 옆/앞 m, st.fy 발끝 방향)으로 바꿔 넘긴다. 잭 몸 기준 왼쪽 = 월드 (cos h, -sin h), 앞 = (sin h, cos h). 바운스: 골반을 2Hz로 1~2cm 오르내림 */
 const OX=X0+Math.sin(H0)*1.25,OZ=Z0+Math.cos(H0)*1.25,sm=x=>x<=0?0:x>=1?1:x*x*(3-2*x),REST={l:[.1,0],r:[-.1,0]};
 const path=t=>{let i=0;while(i<PATH.length-2&&t>PATH[i+1][0])i++;const [a,b]=[PATH[i],PATH[i+1]],k=sm((t-a[0])/(b[0]-a[0]));const th=(a[1]+(b[1]-a[1])*k)*Math.PI/180,r=a[2]+(b[2]-a[2])*k,al=H0+Math.PI+th;return {x:OX+r*Math.sin(al),z:OZ+r*Math.cos(al),h:H0+th}};
 const toW=(B,lx,lz)=>[B.x+lx*Math.cos(B.h)+lz*Math.sin(B.h),B.z-lx*Math.sin(B.h)+lz*Math.cos(B.h)],toL=(B,w)=>{const dx=w[0]-B.x,dz=w[1]-B.z;return [dx*Math.cos(B.h)-dz*Math.sin(B.h),dx*Math.sin(B.h)+dz*Math.cos(B.h)]};
 const want=(B,s,st)=>{const o=s==='l'?st.ff:st.fr;return toW(B,REST[s][0]+o[0],REST[s][1]+o[1])};
 const FT={},steps=[];
 const feet=(t,st)=>{const B=path(t);if(!FT.l)for(const s of ['l','r'])FT[s]={w:want(B,s,st),y:B.h,mv:null};
  if(!FT.l.mv&&!FT.r.mv){const B2=path(t+.1);let best=null,be=.09;for(const s of ['l','r']){const D=want(B2,s,st),e=Math.hypot(FT[s].w[0]-D[0],FT[s].w[1]-D[1])+.25*Math.abs(FT[s].y-B2.h);if(e>be){be=e;best=s}}
   if(best){FT[best].mv={t0:t,a:FT[best].w.slice(),ay:FT[best].y,b:want(B2,best,st),by:B2.h};steps.push(t)}}
  for(const s of ['l','r']){const M=FT[s].mv;if(M){const k=sm((t-M.t0)/.13);FT[s].w=[M.a[0]+(M.b[0]-M.a[0])*k,M.a[1]+(M.b[1]-M.a[1])*k];FT[s].y=M.ay+(M.by-M.ay)*k;if(k>=1)FT[s].mv=null}}
  const L=toL(B,FT.l.w),R=toL(B,FT.r.w),o=Object.assign({},st);o.ff=[L[0]-REST.l[0],L[1]-REST.l[1]];o.fr=[R[0]-REST.r[0],R[1]-REST.r[1]];
  o.fy=[st.fy[0]+(FT.l.y-B.h)*180/Math.PI,st.fy[1]+(FT.r.y-B.h)*180/Math.PI];o.sq=st.sq+.012+.01*Math.cos(2*Math.PI*2*t);return [o,B]};
 const total=SEQ.reduce((a,s)=>a+s[1],0),N=Math.round(total*FPS),times=[];let t0=0,k=0;
 const camOf=(B,kk)=>({x:B.x,z:B.z,h:B.h,yaw:H0+Y0+(Y1-Y0)*(kk/N)+.15*(B.h-H0),shot:process.env.NOSHOTS?null:shotAt(kk/FPS,B)});
 {const [st,B]=feet(0,pose(BY.guard_0,.02,0).st);await set(Object.assign(pose(BY.guard_0,.02,0),{st}),camOf(B,0));for(let i=0;i<40;i++)await p.waitForTimeout(150)}   // 카메라가 자리 잡을 때까지(실제 시간)
 const now=await p.evaluate(()=>Date.now());await p.clock.pauseAt(now+3000);
 for(const [n,d] of SEQ){const m=BY[n],isP=!/guard|weave|duck|slip|pull/.test(n);times.push({n,t:t0,d,strike:isP?t0+d*(.33-.02)/.76:null,weave:/weave|duck|slip|pull/.test(n)});
  const nf=Math.round(d*FPS);for(let i=0;i<nf;i++){const pr=i/nf,u=/guard/.test(n)?.02:.02+.76*pr,P0=pose(m,u,Math.sin(Math.PI*pr)),[st,B]=feet(k/FPS,P0.st);P0.st=st;
   await set(P0,camOf(B,k));await p.clock.runFor(1000/FPS);const FR=process.env.FRAMES?process.env.FRAMES.split(',').map(Number):null;if(FR&&(k<FR[0]||k>FR[1])){k++;continue}if(!process.env.PREVIEW||(process.env.PREVIEW==='shots'?PV.has(k):i===Math.round(nf*.42)))await p.screenshot({path:`${OUT}/${String(k).padStart(4,'0')}.png`});k++}t0+=d}
 fs.writeFileSync(`${OUT}/times.json`,JSON.stringify({fps:FPS,frames:k,total,times,steps}));console.log(JSON.stringify({frames:k,total,errs}));await b.close()})();
