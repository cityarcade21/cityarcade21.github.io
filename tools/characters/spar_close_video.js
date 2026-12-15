// 잭·케이 근접 스파링 15초 영상(2026-12-15 잭복싱2, 사용자 "근접 영상 만들기")
// 서버 8802 → KEEP=1 DSF=1 python3 tools/characters/spar_close.py <폴더>  (장면 12개 scenes.json + 배경판 t_spar_plates/)
//          → node tools/characters/spar_close_video.js <폴더>   (프레임 1080×1920 30fps + times.json) → python3 tools/tests/jack_shadow_reel_mix.py <폴더> <저장.mp4> → rm -rf t_spar_plates
// 장면마다(1.25초) 가드 → 치기·막기·피하기(장면 자세) → 가드. 그동안 두 사람 짝을 ±7도 돌려(좌우 번갈아) 움직이게 하고, 카메라는 그 장면 배경판 자리에 고정
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const [,,DIR]=process.argv,PORT=process.env.PORT||8802,FPS=30,ROOT=path.join(__dirname,'..','..'),YAW=72;
const SC=JSON.parse(fs.readFileSync(path.join(DIR,'scenes.json'),'utf8')),N=SC.length,SEG=15/N;
const prep=o=>({w:{fin:7,fins:null},...o,ik:o.ik||{}});
const guardOf=(o,rot)=>{const sg=o.id==='jack'?-1:1,r=rot*Math.PI/180,x=sg*3.3;const g=prep({...o,ik:{l:'guard',r:'guard'},spine:[8,0,0],head:[6,0,0],legs:o.id==='jack'?{l:[18,6,20,0],r:[-14,8,18,0]}:{l:[12,6,22,0],r:[-8,8,22,0]},x:+(x*Math.cos(r)).toFixed(3),z:+(-x*Math.sin(r)).toFixed(3)});delete g.aim;return g};
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 const grab=async people=>{const p=await b.newPage({viewport:{width:540,height:960},deviceScaleFactor:1});await p.addInitScript(s=>{window.__scene=s},{people,title:'',nofloor:true});
  await p.goto(`http://127.0.0.1:${PORT}/tools/characters/group_photo.html`);await p.waitForFunction(()=>document.title!=='',null,{timeout:240000});
  const st=await p.evaluate(()=>__GP.P.map(P=>({pl:P.W.pl,pr:P.W.pr,x:P.W._x,pos:P.K.root.position.toArray(),ry:P.K.root.rotation.y})));await p.close();return st};
 // 1) 장면마다 친 자세(장면 그대로)와 가드 자세(같은 짝 돌림, 들어서기 없음)를 받아 둠
 const S=[];for(const sc of SC){const rot=sc.people[0].yaw-YAW;S.push({hit:await grab(sc.people.map(prep)),g:await grab(sc.people.map(o=>guardOf(o,rot)))});console.log('state',sc.name)}
 // 2) 영상 페이지: 첫 장면 사람으로 띄우고 프레임마다 값만 바꿈
 const p=await b.newPage({viewport:{width:540,height:960},deviceScaleFactor:2});p.on('pageerror',e=>console.log('ERR',e.message));
 await p.addInitScript(s=>{window.__scene=s},{people:SC[0].people.map(o=>guardOf(o,SC[0].people[0].yaw-YAW)),title:'',nofloor:true});
 await p.goto(`http://127.0.0.1:${PORT}/tools/characters/group_photo.html`);await p.waitForFunction(()=>document.title!=='',null,{timeout:240000});
 const plates=SC.map(sc=>'data:image/png;base64,'+fs.readFileSync(path.join(ROOT,sc.plate)).toString('base64')),cams=SC.map(sc=>sc.cam);
 await p.evaluate(({S,plates,cams,SEG})=>{const G=__GP,T=THREE;G.sc.traverse(o=>o.frustumCulled=false);const sm=x=>x<=0?0:x>=1?1:x*x*(3-2*x),L=(a,b,k)=>a+(b-a)*k,LA=(a,b,k)=>a.map((v,i)=>L(v,(b||a)[i],k));
  const LR=(a,b,k)=>({r:L(a.r||0,b.r||0,k),f:L(a.f||0,b.f||0,k),e:L(a.e||0,b.e||0,k),t:L(a.t||0,b.t||0,k)});
  const LX=(a,b,k)=>{const o={...b};for(const n of ['head','spine','pel','hip'])if(a[n]||b[n])o[n]=LA(a[n]||[0,0,0],b[n]||[0,0,0],k);if(a.legs&&b.legs)o.legs={l:LA(a.legs.l,b.legs.l,k),r:LA(a.legs.r,b.legs.r,k)};return o};
  let last=-1;window.__frame=t=>{const c=Math.min(S.length-1,Math.floor(t/SEG)),u=(t-c*SEG)/SEG,st=S[c];
   const k=u<.28?0:u<.44?sm((u-.28)/.16):u<.66?1:u<.9?1-sm((u-.66)/.24):0;   // 가드 → 친 자세(0.2초) → 머묾 → 가드
   const dr=((c%2?1:-1)*7*(u-.5))*Math.PI/180;   // 짝을 좌우 번갈아 돌림
   G.P.forEach((P,n)=>{const a=st.g[n],h=st.hit[n],W=P.W;W.pl=LR(a.pl,h.pl,k);W.pr=LR(a.pr,h.pr,k);W._x=LX(a.x,h.x,k);G.poseX(P.K,W,0,null,0);
    const x=L(a.pos[0],h.pos[0],k),z=L(a.pos[2],h.pos[2],k),bob=.12*Math.sin(t*2*Math.PI*1.7+n*1.3);P.K.root.position.set(x*Math.cos(dr)+z*Math.sin(dr),L(a.pos[1],h.pos[1],k)+bob,-x*Math.sin(dr)+z*Math.cos(dr));P.K.root.rotation.y=L(a.ry,h.ry,k)+dr});
   if(c!==last){document.body.style.background=`url(${plates[c]}) center/cover`;last=c}const C=cams[c];
   G.cam.fov=C.fov;G.cam.aspect=innerWidth/innerHeight;G.cam.updateProjectionMatrix();G.cam.position.set(C.x,C.y,C.z);G.cam.lookAt(C.lx,C.ly,C.lz);G.sc.updateMatrixWorld(true);G.r.render(G.sc,G.cam)}},{S,plates,cams,SEG});
 const NF=15*FPS,only=process.env.ONLY?process.env.ONLY.split(',').map(Number):null;
 for(let i=0;i<NF;i++){if(only&&!only.includes(i))continue;await p.evaluate(t=>__frame(t),i/FPS);if(i===0||Math.floor(i/FPS/SEG)!==Math.floor((i-1)/FPS/SEG))await p.waitForTimeout(400);await p.screenshot({path:path.join(DIR,String(i).padStart(4,'0')+'.png')})}
 await b.close();
 // 소리 표시: 치는 장면은 0.28~0.44 사이에 주먹, 피하는 장면(weave·slip·back)은 바람 소리
 const times=[];SC.forEach((sc,c)=>{const t0=c*SEG,n=sc.name;if(/weave|slip|back/.test(n))times.push({n,t:t0+.28*SEG,d:.3,strike:null,weave:true});if(/hook|upper|body|jab|trade|over|circle/.test(n))times.push({n,t:t0+.3*SEG,d:.2,strike:t0+.4*SEG,weave:false})});
 fs.writeFileSync(path.join(DIR,'times.json'),JSON.stringify({fps:FPS,frames:NF,total:15,times,steps:[]}));console.log('done')})();
