// 잭·케이 맨주먹 스파링 영상(2026-12-15 잭복싱2, 사용자 "다양한 샷으로 15초 스파링 영상, 맨해튼 거리에서")
// 서버 8802(저장소 뿌리) → node tools/characters/spar_video.js <프레임 폴더> [plates|frames]
//  plates: 컷마다 같은 카메라 자리에서 게임 맨해튼을 찍어 배경판(<폴더>/plate_NN.png)을 만든다(city_plate.js). frames: 두 인물을 프레임마다 움직여 배경판 위에 찍는다(1080×1920, 30fps)
//  소리·합치기: python3 tools/tests/jack_shadow_reel_mix.py <폴더> <저장.mp4> (times.json을 씀)
// 장면 단위 0.1m. 장면 x(두 사람이 선 줄) = 도시 +z, 장면 +z(주 카메라 쪽) = 도시 -x. 기준점 A는 제목 화면 중심에서 (AX,AZ)m
const {chromium}=require('playwright'),fs=require('fs'),path=require('path'),{execFileSync}=require('child_process');
const [,,OUT,MODE='frames']=process.argv,PORT=process.env.PORT||8802,FPS=30,AX=+(process.env.AX||-6),AZ=+(process.env.AZ||0);
const G0={l:'guard',r:'guard'},dk={l:[30,6,60,0],r:[-4,8,58,0]};
const ST={J:{g:{ik:G0,spine:[8,0,0],head:[6,0,0]},jab:{ik:{l:'punch',r:'guard'},spine:[4,-10,0]},str:{ik:{l:'guard',r:'punch'},spine:[8,-18,0]},back:{ik:G0,spine:[-8,0,0],head:[-8,0,0]},
  block:{ik:G0,spine:[12,0,0],head:[8,0,0]},slip:{ik:G0,spine:[10,0,-14],head:[6,0,-10]},duck:{ik:G0,legs:dk,spine:[28,0,0],head:[-14,0,0]},touch:{ik:{l:'guard',r:'punch'},spine:[12,-6,0],x:-3.8},
  end:{ik:{l:'down',r:'down'},legs:{l:[4,4,6,0],r:[-4,4,6,0]},head:[-4,0,0],spine:[0,0,0]}},
 K:{g:{ik:G0,spine:[8,0,0],head:[6,0,0]},jab:{ik:{l:'punch',r:'guard'},spine:[4,10,0]},str:{ik:{l:'guard',r:'punch'},spine:[8,18,0]},back:{ik:G0,spine:[-14,0,0],head:[-8,0,0]},
  body:{ik:{l:'guard',r:'punch'},spine:[24,16,0],head:[-14,0,0]},slip:{ik:G0,spine:[10,0,14],head:[6,0,10]},duck:{ik:G0,legs:dk,spine:[28,0,0],head:[-14,0,0]},touch:{ik:{l:'punch',r:'guard'},spine:[-2,6,0],x:3.8},
  end:{ik:{l:'down',r:'down'},legs:{l:[2,4,6,0],r:[-2,4,6,0]},head:[-4,0,0],spine:[0,0,0]}}};
// 흐름 [초, 잭 상태, 케이 상태]. 주먹은 0.15초 만에 뻗고 0.25초에 거둔다
const TL=[[0,'g','g'],[.8,'g','g'],[.95,'jab','slip'],[1.2,'g','g'],[1.45,'back','jab'],[1.7,'g','g'],[2.1,'jab','g'],[2.3,'g','g'],[2.45,'str','duck'],[2.8,'g','duck'],[3.05,'g','g'],
 [3.6,'g','g'],[3.8,'block','body'],[4.1,'g','g'],[4.35,'str','back'],[4.65,'g','g'],[5.2,'g','g'],[5.4,'back','jab'],[5.6,'g','g'],[5.8,'slip','str'],[6.1,'g','g'],
 [6.7,'jab','slip'],[6.95,'g','g'],[7.15,'str','duck'],[7.5,'g','duck'],[7.75,'g','g'],[8.3,'duck','str'],[8.65,'g','g'],[8.85,'str','back'],[9.15,'g','g'],
 [9.7,'block','body'],[10.0,'g','g'],[10.2,'jab','g'],[10.4,'g','g'],[10.6,'back','jab'],[10.85,'g','g'],[11.4,'jab','slip'],[11.65,'str','g'],[11.95,'g','g'],
 [12.2,'g','jab'],[12.4,'g','str'],[12.7,'g','g'],[13.3,'g','g'],[13.8,'touch','touch'],[14.4,'touch','touch'],[14.7,'end','end'],[15.01,'end','end']];
const PUNCH=new Set(['jab','str','body']);
// 컷 [시작, 끝, 카메라 {x,y,z,lx,ly,lz,fov}] (장면 단위)
const CUTS=[[0,1.4,{x:-.8,y:11,z:38,lx:-.8,ly:8.6,lz:0,fov:40}],[1.4,2.2,{x:-15,y:14,z:17,lx:4,ly:11.5,lz:0,fov:38}],[2.2,3.3,{x:2,y:3,z:26,lx:0,ly:11,lz:0,fov:52}],[3.3,4.3,{x:2,y:10,z:27,lx:1,ly:9,lz:0,fov:42}],
 [4.3,5.4,{x:22,y:12,z:30,lx:0,ly:9,lz:0,fov:40}],[5.4,6.5,{x:15,y:15,z:17,lx:-4,ly:12.5,lz:0,fov:38}],[6.5,7.8,{x:0,y:34,z:16,lx:0,ly:5,lz:0,fov:46}],[7.8,9.3,{x:-6,y:2.5,z:24,lx:0,ly:12,lz:0,fov:52}],
 [9.3,10.5,{x:-22,y:12,z:30,lx:0,ly:9,lz:0,fov:40}],[10.5,12,{x:-18,y:15,z:-17,lx:0,ly:11,lz:0,fov:40}],[12,13.6,{x:0,y:11,z:42,lx:0,ly:9,lz:0,fov:40}],[13.6,15.01,{x:.5,y:12.5,z:29,lx:.5,ly:10.2,lz:0,fov:44}]];
const toCity=(x,y,z)=>[AX-z/10,AZ+x/10,y/10];
(async()=>{fs.mkdirSync(OUT,{recursive:true});
 if(MODE==='plates'){for(const [i,q] of CUTS.entries()){const c=q[2],a=toCity(c.x,c.y,c.z),b=toCity(c.lx,c.ly,c.lz),f=path.join(OUT,`plate_${String(i).padStart(2,'0')}.png`);if(fs.existsSync(f))continue;
   execFileSync('node',[path.join(__dirname,'city_plate.js'),f,'manhattan',process.env.HOUR||'14','t'+a.join(','),'t'+b.join(','),String(c.fov)],{env:{...process.env,VW:'540',VH:'960'},stdio:'inherit'})}return}
 const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage({viewport:{width:540,height:960},deviceScaleFactor:2});p.on('pageerror',e=>console.log('ERR',e.message));
 const base=(id,x)=>({id,x,z:0,yaw:id==='jack'?65:-65,w:{fin:7,fins:null},ik:{},flat:1,hand:{l:'fist',r:'fist'},spine:[8,0,0],head:[6,0,0],legs:id==='jack'?{l:[18,6,20,0],r:[-14,8,18,0]}:{l:[12,6,22,0],r:[-8,8,22,0]}});
 await p.addInitScript(s=>{window.__scene=s},{people:[base('jack',-5),base('kay',5)],title:'',nofloor:true,cam:CUTS[0][2]});
 await p.goto(`http://127.0.0.1:${PORT}/tools/characters/group_photo.html`);await p.waitForFunction(()=>document.title!=='',null,{timeout:240000});console.log(await p.title());
 const plates=CUTS.map((c,i)=>'data:image/png;base64,'+fs.readFileSync(path.join(OUT,`plate_${String(i).padStart(2,'0')}.png`)).toString('base64'));   // 배경판은 서버 밖(스크래치)에 있어 페이지에 직접 넣음
 await p.evaluate(({ST})=>{const G=__GP,T=THREE;window.__S={};G.sc.traverse(o=>o.frustumCulled=false);   // 뿌리를 옮기면 처음 자리 기준으로 잘려 몸이 끊겨 보였음

  for(const [P,key] of [[G.P[0],'J'],[G.P[1],'K']]){const K=P.K,W=P.W,rp=K.root.position.clone(),ry=K.root.rotation.y;K.root.position.set(0,0,0);K.root.rotation.y=0;const out={},R={};
   for(const s of ['l','r'])R[s]=W['p'+s]?{...W['p'+s]}:{r:W.arm,f:W.fwd,e:W.el,t:0};
   const lowF=()=>{K.root.updateMatrixWorld(true);return Math.min(...['foot_l','foot_r','ball_l','ball_r'].map(n=>K.B[n].getWorldPosition(new T.Vector3()).y))};let f0=null;
   for(const [nm,s] of Object.entries(ST[key])){const lg=s.legs||P.o.legs;W._x={head:s.head||[0,0,0],spine:s.spine||[0,0,0],legs:lg,flat:1,hand:{l:'fist',r:'fist'}};const arm={};
    for(const sd of ['l','r']){W['p'+sd]={...R[sd]};G.solveArm(K,W,sd,s.ik[sd],0,null,0);arm[sd]={...W['p'+sd]}}
    W.pl=arm.l;W.pr=arm.r;G.poseX(K,W,0,null,0);const lf=lowF();if(f0==null&&nm==='g')f0=lf;out[nm]={arm,x:W._x,lf}}
   for(const nm in out)out[nm].dy=f0-out[nm].lf;K.root.position.copy(rp);K.root.rotation.y=ry;window.__S[key]=out}},{ST});
 await p.evaluate(({TL,CUTS,plates,ST})=>{const G=__GP,sm=x=>x<=0?0:x>=1?1:x*x*(3-2*x),L=(a,b,k)=>a+(b-a)*k,LA=(a,b,k)=>a.map((v,i)=>L(v,b[i],k)),LR=(a,b,k)=>({r:L(a.r||0,b.r||0,k),f:L(a.f||0,b.f||0,k),e:L(a.e||0,b.e||0,k),t:L(a.t||0,b.t||0,k)})   // 빈 값은 0(팔 내리기 값에 t가 없어 팔이 사라졌음);
  const LG=(a,b,k)=>({l:LA(a.l,b.l,k),r:LA(a.r,b.r,k)});let lastCut=-1;
  window.__frame=t=>{let i=0;while(i<TL.length-2&&t>=TL[i+1][0])i++;const A=TL[i],B=TL[i+1],k=sm((t-A[0])/(B[0]-A[0]));
   G.P.forEach((P,n)=>{const key=n?'K':'J',s0=__S[key][A[1+n]],s1=__S[key][B[1+n]],W=P.W;W.pl=LR(s0.arm.l,s1.arm.l,k);W.pr=LR(s0.arm.r,s1.arm.r,k);
    W._x={head:LA(s0.x.head,s1.x.head,k),spine:LA(s0.x.spine,s1.x.spine,k),legs:LG(s0.x.legs,s1.x.legs,k),flat:1,hand:{l:'fist',r:'fist'}};G.poseX(P.K,W,0,null,0);
    const x0=ST[key][A[1+n]].x??(n?5:-5),x1=ST[key][B[1+n]].x??(n?5:-5),bob=.15*Math.sin(t*2*Math.PI*1.8+n);P.K.root.position.x=L(x0,x1,k);P.K.root.position.y=P.y0+L(s0.dy,s1.dy,k)+bob});
   let c=CUTS.findIndex(q=>t<q[1]);if(c<0)c=CUTS.length-1;const C=CUTS[c][2];
   if(c!==lastCut){document.body.style.background=`url(${plates[c]}) center/cover`;lastCut=c}
   G.cam.fov=C.fov;G.cam.aspect=innerWidth/innerHeight;G.cam.updateProjectionMatrix();G.cam.position.set(C.x,C.y,C.z);G.cam.lookAt(C.lx,C.ly,C.lz);G.sc.updateMatrixWorld(true);G.r.render(G.sc,G.cam)}},{TL,CUTS,plates,ST});
 const N=Math.round(15*FPS),only=process.env.ONLY?process.env.ONLY.split(',').map(Number):null;
 for(let i=0;i<N;i++){if(only&&!only.includes(i))continue;await p.evaluate(t=>__frame(t),i/FPS);if(i===0||CUTS.some(c=>Math.round(c[0]*FPS)===i))await p.waitForTimeout(400);await p.screenshot({path:path.join(OUT,String(i).padStart(4,'0')+'.png')})}
 await b.close();
 const times=[];for(let j=0;j<TL.length;j++)for(const n of [1,2])if(PUNCH.has(TL[j][n])&&!(j>0&&TL[j-1][n]===TL[j][n]))times.push({n:TL[j][n],t:TL[j][0]-.1,d:.2,strike:TL[j][0]-.03,weave:false});
 for(let j=0;j<TL.length;j++)for(const n of [1,2])if(['duck','slip','back'].includes(TL[j][n])&&!(j>0&&TL[j-1][n]===TL[j][n]))times.push({n:TL[j][n],t:TL[j][0]-.2,d:.3,strike:null,weave:true});
 fs.writeFileSync(path.join(OUT,'times.json'),JSON.stringify({fps:FPS,frames:N,total:15,times,steps:[]}));console.log('done')})();
