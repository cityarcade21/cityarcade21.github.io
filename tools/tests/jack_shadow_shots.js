// 잭 쉐도우 복싱 스샷(2026-12-14 잭복싱1): node tools/tests/jack_shadow_shots.js <출력 폴더> [배율]  (서버 8802. 환경변수 ST 스탠스·주먹 값 JSON, ONLY 동작 이름들, YAWS 각도 덮어쓰기, FIT 옷 id, TINT=1 몸 피부를 빨갛게(옷 구멍 원인 보기), CAMB 카메라 당기기 '뒤,위,앞,시선높이', HDUMP 손 방향 숫자)
// 동작 값은 tools/tests/jack_shadow/moves.json(게임에 없는 값은 __pf로만 넣어 찍음). 사진은 390×844 전체 화면이고, 잭 둘레는 (40,290)-(350,705)를 자른다
// 찍는 동안 내 차(잭이 내린 차)와 60m 안 차는 숨긴다(잭을 가림, 2026-12-14 잭복싱2). 100장 목록: MOVES=tools/tests/jack_shadow/moves100.json(gen100.js로 만듦)
const {chromium}=require('playwright');const fs=require('fs');
const [,,OUT,DSF='1']=process.argv;const BASE='http://127.0.0.1:8802/';
const ST=Object.assign({fs:1,ff:[.05,.17],fr:[-.12,-.2],bl:25,sq:.05,hl:25,fy:[-10,-50],piv:35,nk:.5,wr:1,fc:88,th:[[.57,.8,-.26],[.75,.42,.5],[.46,0,.89]]},JSON.parse(process.env.ST||'{}'));
const MJ=JSON.parse(fs.readFileSync(process.env.MOVES||__dirname+'/jack_shadow/moves.json','utf8')),L=MJ.moves;
(async()=>{fs.mkdirSync(OUT,{recursive:true});const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 const ctx=await b.newContext({viewport:{width:390,height:844},deviceScaleFactor:+DSF,hasTouch:true,isMobile:true});const p=await ctx.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));
 await p.route(/fonts\.|open-meteo|script\.google|googleusercontent/,r=>r.abort());
 await p.route(/chars\/jack\/outfits\/list\.json/,async r=>{const j=JSON.parse(fs.readFileSync(__dirname+'/../../chars/jack/outfits/list.json','utf8')).filter(o=>o.id===(process.env.FIT||'bare_01'));r.fulfill({contentType:'application/json',body:JSON.stringify(j)})});
 if(process.env.CAMB){const [cb,cu,cl,cy]=process.env.CAMB.split(',').map(Number);await p.route(u=>/127\.0\.0\.1:8802\/(\?|index\.html)/.test(u.href||u),async r=>{let t=fs.readFileSync(__dirname+'/../../index.html','utf8');
   const a='let back=onFoot?4.4:8.6+sp*.06,up=onFoot?2.5+walker.y:3.5+sp*.025;',b2='camLook.set(act.x+fx*(onFoot?2:5),onFoot?1.45+walker.y:1.2,act.z+fz*(onFoot?2:5));';if(!t.includes(a)||!t.includes(b2))throw new Error('patch');
   t=t.replace(a,`let back=onFoot?${cb}:8.6+sp*.06,up=onFoot?${cu}+walker.y:3.5+sp*.025;`).replace(b2,`camLook.set(act.x+fx*${cl},${cy}+walker.y,act.z+fz*${cl});`);r.fulfill({contentType:'text/html',body:t})})}
 await p.addInitScript(()=>{try{localStorage.setItem('ca-player',JSON.stringify({char:'jack',pid:'qa0',name:'ClaudeTest',sent:1}))}catch(e){}});
 await p.goto(`${BASE}?city=manhattan&hour=14&wx=clear&char=jack`);
 await p.waitForFunction(()=>window.__cityReady&&document.getElementById('start'),null,{timeout:90000});await p.waitForTimeout(1500);await p.evaluate(()=>document.getElementById('start').click());await p.waitForTimeout(4000);
 await p.keyboard.press('KeyF');await p.waitForFunction(()=>window.__walker&&__walker.P&&__walker.P.K,null,{timeout:30000});await p.waitForTimeout(800);
 await p.evaluate(MV=>{window.__kf={ph:0,sp:0};window.__h0=__walker.h;__walker.x+=Math.sin(__walker.h)*MV;__walker.z+=Math.cos(__walker.h)*MV;document.querySelectorAll('#hud,#touch,#b-ab,#b-foot,#toast').forEach(e=>e&&(e.style.visibility='hidden'))},9);
 const only=process.env.ONLY?process.env.ONLY.split(','):null,yaws=process.env.YAWS?process.env.YAWS.split(',').map(Number):null;let n=0,first=1;
 for(const m of L){n++;if(only&&!only.includes(m.n))continue;
  for(const [yi,yaw] of (yaws||[m.yaw]).entries()){
  await p.evaluate(([m,yaw,ST,GP])=>{const [G,P]=GP,st=Object.assign({},__PU.st,ST,m.st||{}),cc=m.c||{s:Object.assign({},__PU.list[m.pk])};cc.c=Object.assign({},__PU.c,G);if(P[m.n])cc.s=Object.assign({},cc.s,{p:P[m.n]});window.__pf={u:m.u||st.s1+.03,c:cc,st};__walker.h=window.__h0;__walker.camYaw=window.__h0+yaw;if(window.__player&&__player.mesh)__player.mesh.visible=false;for(const t of window.__traffic||[])if(t.mesh&&Math.hypot(t.x-__walker.x,t.z-__walker.z)<60)t.mesh.visible=false},[m,yaw,ST,[MJ.G,MJ.P]]);
  await p.waitForTimeout((first?6000:2500)*(+DSF>1?2.6:1));first=0;if(process.env.TINT)await p.evaluate(()=>__walker.P.K.root.traverse(o=>{if(o.isMesh&&o.material&&o.material.map&&/body\.jpg/.test(o.material.map.image&&o.material.map.image.src||'')){o.material.map=null;o.material.color.set(0xff0000);o.material.needsUpdate=true}}));if(process.env.HDUMP)console.log(m.n,await p.evaluate(()=>{const K=__walker.P.K,B=K.B,T=THREE,ri=K.root.getWorldQuaternion(new T.Quaternion()).invert(),f=v=>[v.x,v.y,v.z].map(n=>+n.toFixed(2)),wp=n=>B[n].getWorldPosition(new T.Vector3()),o={};
   for(const s of ['l','r']){const sg=s==='l'?1:-1,hq=B['hand_'+s].getWorldQuaternion(new T.Quaternion()),d0=B['middle_01_'+s].position.clone().normalize(),n0=d0.clone().applyAxisAngle(K.fk[s],sg*Math.PI/2);
    const rel=(a,b)=>wp(b).sub(wp(a)).normalize().applyQuaternion(ri);
    o[s]={fore:f(rel('lowerarm_'+s,'hand_'+s)),hand:f(d0.clone().applyQuaternion(hq).applyQuaternion(ri)),palm:f(n0.clone().applyQuaternion(hq).applyQuaternion(ri)),f1:f(rel('middle_01_'+s,'middle_02_'+s)),f2:f(rel('middle_02_'+s,'middle_03_'+s)),th:f(rel('thumb_01_'+s,'thumb_03_'+s))}}
   return JSON.stringify(o)}));await p.screenshot({path:`${OUT}/${String(n).padStart(L.length>99?3:2,'0')}_${m.n}${yaws?'_'+yi:''}.png`,...(process.env.CAMB?{clip:{x:0,y:222,width:390,height:400}}:{})})}}
 if(process.env.DUMP)console.log(await p.evaluate(()=>{const K=__walker.P.K,B=K.B,v=x=>[x.x,x.y,x.z].map(n=>+n.toFixed(3));return JSON.stringify({fkl:v(K.fk.l),fkr:v(K.fk.r),mid:v(B.middle_01_l.position),th1:v(B.thumb_01_l.position),th2:v(B.thumb_02_l.position),th3:v(B.thumb_03_l.position),idx:v(B.index_01_l.position),idx2:v(B.index_02_l.position)})}));console.log(JSON.stringify({errs}));await b.close()})();
