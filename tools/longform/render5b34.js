// 롱폼 예능 '하루 분식집' B판(사장 베스·알바 픽시·네이비스, 2026-12-26) 1분, render5.js 복사: REEL=1 node tools/longform/render5b34.js <timeline.json> <한글글꼴.ttf> <저장.mp4> [시작초] [끝초] [fps]  (대본 tools/longform/ep_bunsik_b.json, 배경은 전부 3D 분식집)
// 34초 릴스판(2026-12-27 사용자): 손님은 문에서 걸어 들어와 카운터 앞에서 카메라를 등지고 베스를 봄, 메인 카메라는 측면, 손님 얼굴은 손님용 카메라(guest), 카메라는 덜 바꿈
// 시험: STILLS=초,초
const {chromium}=require('playwright'),fs=require('fs'),{spawn}=require('child_process');
const [TL,FONT,OUT,T0='0',T1='',FPS='30']=process.argv.slice(2);const tl=JSON.parse(fs.readFileSync(TL,'utf8'));const SCR=JSON.parse(fs.readFileSync(__dirname+'/ep_bunsik_b34.json','utf8'));
const rd=f=>JSON.parse(fs.readFileSync(__dirname+'/'+f,'utf8')),POSE={...rd('pose_trio.json'),...rd('pose_trio2.json'),...rd('pose_c.json')};
const V=process.env.REEL==='1',W=V?1080:1920,H=V?1920:1080,fps=+FPS,t0=+T0,t1=T1?+T1:tl.end;
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
const p=await b.newPage({viewport:{width:W,height:H}});const errs=[];p.on('pageerror',x=>errs.push(x.message));
await p.route(/fonts\.|open-meteo|script\.google|googleusercontent/,r=>r.abort());
await p.route(/__kr\.ttf/,r=>r.fulfill({path:FONT,contentType:'font/ttf'}));
await p.route(/cityarcade21\.(github\.io|com)\/(index\.html)?(\?.*)?$/,async r=>{const res=await r.fetch();let t=await res.text();t=t.replace('let kayMP=null;','let kayMP=null;window.__TA={QS,kayModel,kayInst,kayWalk,reset:()=>{kayMP=null},ENV,applyEnv,sunAt,localHour};');r.fulfill({response:res,body:t,headers:{...res.headers(),'content-type':'text/html'}})});
await p.addInitScript(()=>{try{localStorage.setItem('ca-player',JSON.stringify({char:'kay',pid:'qa0',name:'ClaudeTest',sent:1}))}catch(e){}});
await p.goto('https://cityarcade21.com/?city=manhattan&hour=15&date=2026-07-01&char=kay&at=-73.9837,40.7536');await p.waitForTimeout(5000);
await p.click('#tapStart').catch(()=>{});await p.waitForTimeout(800);await p.evaluate(()=>document.getElementById('start')&&document.getElementById('start').click());await p.waitForTimeout(8000);
await p.waitForFunction(()=>window.__TA&&window.__TA.ENV.hs!==undefined,null,{timeout:90000}).catch(()=>console.log('낮밤 적용 안 됨'));await p.waitForTimeout(2500);   // 낮 15시 하늘이 적용될 때까지 기다림
await p.addScriptTag({path:__dirname+'/../characters/mouth.js'});
await p.evaluate(async([POSE,tl,SCR,W,H,LUM,STG])=>{const V=H>W;const T=THREE,sc=window.__scene,{QS,kayModel,kayInst,kayWalk,reset}=window.__TA,wk=window.__walker;
  const f=new FontFace('KR','url(/__kr.ttf)');await f.load();document.fonts.add(f);
  // 도시는 숨기고(빛은 그대로) 3D 분식집을 원점에 세움. 단위: 미터(분식집 무대는 0.1m 단위로 짜서 0.1배)
  for(const o of sc.children)if(!o.isLight)o.visible=false;if(wk.P)wk.P.root.traverse(o=>o.visible=false);
  sc.background=new T.Color(0xf6ead6).multiplyScalar(STG);sc.fog=null;
  const G0=new T.Group();G0.scale.setScalar(.1);sc.add(G0);
  const M=(c,o={})=>{const m=new T.MeshLambertMaterial({color:c,...o});m.color.multiplyScalar(STG);return m},add=m=>{G0.add(m);return m};
  const B=(w,h,d,c,x,y,z,ry=0)=>{const m=new T.Mesh(new T.BoxGeometry(w,h,d),typeof c==='number'?M(c):c);m.position.set(x,y,z);m.rotation.y=ry;return add(m)};
  const Cy=(r1,r2,h,c,x,y,z,s=16)=>{const m=new T.Mesh(new T.CylinderGeometry(r1,r2,h,s),typeof c==='number'?M(c):c);m.position.set(x,y,z);return add(m)};
  const Sp=(r,c,x,y,z)=>{const m=new T.Mesh(new T.SphereGeometry(r,16,12),typeof c==='number'?M(c):c);m.position.set(x,y,z);return add(m)};
  let sd=7;const rnd=()=>(sd=(sd*16807)%2147483647)/2147483647;
  const vt=(txt,cw,ch,fs,col,cx,cy,cz,Wd,dep)=>{const c=document.createElement('canvas');c.width=cw;c.height=ch;const g=c.getContext('2d');g.fillStyle='#fff';g.font='900 '+fs+'px KR';g.textAlign='center';g.textBaseline='middle';txt.split('|').forEach((t,i,a)=>g.fillText(t,cw/2,ch/2+(i-(a.length-1)/2)*fs*1.2));const d=g.getImageData(0,0,cw,ch).data,px=Wd/cw,pts=[];for(let y=0;y<ch;y++)for(let x=0;x<cw;x++)if(d[(y*cw+x)*4+3]>110)pts.push([x,y]);const im=new T.InstancedMesh(new T.BoxGeometry(px*1.02,px*1.02,dep),M(col),pts.length),o=new T.Object3D();pts.forEach(([x,y],i)=>{o.position.set(cx+(x-cw/2)*px,cy-(y-ch/2)*px,cz+dep/2);o.updateMatrix();im.setMatrixAt(i,o.matrix)});add(im)};
  const stool=(x,z,h)=>{Cy(1.8,1.8,.6,0xf29bb5,x,h-.3,z,20);Cy(.25,.35,h-.6,0xcccccc,x,(h-.6)/2,z,8)};
  for(let i=-6;i<6;i++)for(let j=-3;j<15;j++)B(6.9,.3,6.9,(i+j)&1?0xc4bcae:0xaea596,i*7+3.5,.15,j*7-10);
  B(90,42,1,0xfff3e0,0,21,-16.5);B(1,42,120,0xf6e6cc,-43,21,40);B(1,42,33.5,0xa89c8a,43,21,-3.25);B(1,42,75.5,0xa89c8a,43,21,62.25);B(1,20,11,0xa89c8a,43,32,19);B(90,1,120,0xeee2cc,0,38,40);B(90,42,1,0xf6e6cc,0,21,98);
  for(let i=-4;i<=12;i++)B(88,.6,.8,0xa57b4f,0,37.3,i*8);B(90,1.6,1.2,0x9a6a40,0,.8,-15.9);B(1.2,1.6,120,0x9a6a40,-42.4,.8,40);B(1.2,1.6,33.5,0x9a6a40,42.4,.8,-3.25);B(1.2,1.6,75.5,0x9a6a40,42.4,.8,62.25);
  const _s0=G0.children.length;B(34,5.4,1.6,0xd23a2a,0,24,-15.2);B(35,6.2,1,0x7a1a14,0,24,-15.9);vt('떡볶이 · 김밥',600,90,70,0xfff2c8,0,24,-14.4,32,.7);
  window.__set={sign:G0.children.slice(_s0),B,vt,G0};   // 커버(COVER=)에서 간판을 바꿀 때 씀
  B(10,12.5,.8,0x6b4a2a,-24,15,-15.9);B(9,11.5,1,0x2d2d2d,-24,15,-15.6);vt('메뉴|떡볶이 4|김밥 5|어묵 2|라면 4',120,140,19,0xffe9a8,-24,15,-15.1,8.4,.35);
  B(10,12.5,.8,0x6b4a2a,24,15,-15.9);B(9,11.5,1,0x1f6f4a,24,15,-15.6);vt('오늘만|영업',100,120,30,0xffffff,24,15,-15.1,8,.45);
  // 뒤쪽 주방 선반·냄비
  B(60,1,5,0xb08a60,0,13,-13.5);for(const x of [-20,-8,4,16])Cy(2,2,3,0x9aa0a8,x,15,-13.5,18);
  // 카운터와 음식
  B(40,8,5,0xd94a4a,0,4,6);B(41,.6,6,0xf4efe6,0,8.3,6);
  Cy(4,4,.8,0x333333,-13,9.0,6.5,28);Cy(3.6,3.6,.4,0xd0331d,-13,9.5,6.5,28);for(let i=0;i<18;i++){const m=Cy(.22,.22,1.4,0xf06a3a,-13+(rnd()-.5)*5,9.8,6.5+(rnd()-.5)*5,8);m.rotation.z=Math.PI/2;m.rotation.y=rnd()*3}
  for(let i=0;i<6;i++){const x=10+i*1.5;const m=Cy(.6,.6,.7,0x1a1a1a,x,9.2,7,16);m.rotation.z=Math.PI/2;const f2=Cy(.45,.45,.75,0xf4f0e0,x,9.2,7,16);f2.rotation.z=Math.PI/2;const y=Cy(.15,.15,.8,0xffc830,x,9.25,7,8);y.rotation.z=Math.PI/2}
  for(let i=0;i<4;i++){Cy(.08,.08,5,0xd9b98a,-20+i*1.3,11,7.5,6);for(let k=0;k<3;k++){const fc=B(1,.9,.25,0xe8c47a,-20+i*1.3,9.6+k*1.1,7.5);fc.rotation.z=.3*(k-1)}}
  for(const x of [-15,-5,5,15])stool(x,12.5,6.5);
  for(const x of [-14,0,14]){Cy(.1,.1,6,0x333333,x,34,2,6);const sh=new T.Mesh(new T.ConeGeometry(2.4,2.2,20,1,true),M(0x2f5d50,{side:T.DoubleSide}));sh.position.set(x,30.2,2);add(sh);Sp(.9,M(0xfff2c0,{emissive:0xffd77a}),x,29.4,2)}
  // 손님 쪽 작은 탁자 두 개
  for(const x of [-32,32]){Cy(4,4,.5,0xf4efe6,x,7.5,62,24);Cy(.4,.6,7.5,0x555566,x,3.75,62,8)}
  // 오른쪽 벽의 문(손님이 들어오는 곳): 밝은 바깥, 나무 문틀, 열린 문짝
  B(.3,60,90,new T.MeshBasicMaterial({color:0xbfd6e6}),75,20,19);B(33,.3,60,0xaea596,58.5,.15,19);B(1,24,1.2,0x7a4f2c,42.2,12,12.9);B(1,24,1.2,0x7a4f2c,42.2,12,25.1);B(1,1.4,13.4,0x7a4f2c,42.2,23,19);B(10,21,.7,0x8f5f36,37.2,10.8,25.2);Sp(.5,0xffd34a,33.4,10.5,24.6)
  const amb=new T.AmbientLight(0xffffff,.05),dl=new T.DirectionalLight(0xfff2dc,.25);dl.position.set(-6,10,8);sc.add(amb,dl,dl.target);sc.traverse(o=>{if(o.isLight)o.intensity*=LUM});   // 밝기(2026-12-26 사용자 '조명이 너무 세다'): LUM=빛 세기 배수, STG=무대 색 배수(render5d.js와 같음)
  const WS=['b','p','n','k','r','d','s'];   // 2026-12-26 사용자: 오크·잭은 뺌
  const CH={k:'kay',s:'ember',b:'bess',j:'jack',o:'oak',p:'pixie',r:'blackred',n:'navis',d:'deepdark'},FIT={k:'tee',s:'coat',b:'dress',j:'suit_01'};
  // 자리[x,z,몸 방향 도(0=카메라 쪽 +z)]
  const POS={b:[.05,.1,0],p:[-1.2,.2,16],n:[1.15,-.8,-36],k:[-1.75,1.0,55],r:[1.8,1.05,-58],d:[-1.75,1.0,58],s:[1.8,1.05,-55]};   // 직원은 앞뒤 깊이·몸 방향을 다르게, 손님은 카운터 가까이
  if(V)Object.assign(POS,{b:[0,.05,0],p:[-.8,.2,14],n:[.82,-.35,-24],k:[-1.0,1.4,50],r:[1.05,1.4,-52],d:[-1.0,1.4,52],s:[1.05,1.4,-50]});   // 릴스 세로(REEL=1): 좁은 화면에 맞게 모음
  Object.assign(POS,{b:[0,.05,0],p:[-.8,.2,14],n:[1.1,.08,-24],k:[-.5,1.8,164],r:[.62,1.85,-162]});
  const ARM={p:[['upperarm_l',-34],['lowerarm_l',-52],['upperarm_r',-34],['lowerarm_r',-52]]};   // 픽시 떡볶이 젓기(render5.js와 같은 값)
  const C={};
  for(const w of WS){QS.set('char',CH[w]);if(FIT[w])QS.set('fit',FIT[w]);else QS.delete('fit');reset();const _r=Math.random;Math.random=()=>0;const Mo=await kayModel();Math.random=_r;
    const {root,K}=kayInst(Mo);const [x,z,yw]=POS[w];root.position.set(x,.03,z);root.rotation.y=yw*Math.PI/180;sc.add(root);kayWalk(K,0,0);
    C[w]={root,K,base:null,hy:0,hx:0,g:0,y0:.03,hh:0,yaw:yw*Math.PI/180};
    const rot=(bn,ax,dg,wd)=>{const bo=K.B[bn];if(!bo)return;const R=new T.Quaternion().setFromAxisAngle(new T.Vector3(...ax),dg*Math.PI/180);if(wd){root.updateMatrixWorld(true);const Pw=new T.Quaternion(),Gw=new T.Quaternion();bo.parent.getWorldQuaternion(Pw);K.g2.getWorldQuaternion(Gw);const Rw=Gw.clone().multiply(R).multiply(Gw.clone().invert());bo.quaternion.premultiply(Pw.clone().invert().multiply(Rw).multiply(Pw))}else bo.quaternion.premultiply(R)};
    C[w].rot=rot;for(const [bn,ax,dg,wd] of (POSE[CH[w]]||[]))rot(bn,ax,dg,wd);
    root.updateMatrixWorld(true);{const v=new T.Vector3();K.B.head.getWorldPosition(v);C[w].hh=v.y-root.position.y}
    C[w].base=Object.fromEntries(Object.entries(K.B).map(([n,bo])=>[n,bo.quaternion.clone()]));
    const bodyN=Mo.meshes.find(m=>m.name==='body').pos.length;let bg=null;root.traverse(o=>{if(o.isSkinnedMesh&&o.geometry.attributes.position.count===bodyN)bg=o.geometry});
    if(bg){try{C[w].mo=Mouth.setup(Mo,bg,K.B.head,{id:CH[w]})}catch(e){(window.__merr=window.__merr||[]).push(w+':'+e.message)}}
  }
  window.requestAnimationFrame=()=>0;
  const r=window.__R;r.setSize(W,H,false);const cam=new T.PerspectiveCamera(42,W/H,.05,200);
  const cv=document.createElement('canvas');cv.width=W;cv.height=H;const g=cv.getContext('2d');
  const SM={};for(const x of SCR)if(x.n)SM[x.n]=x;
  const L=tl.L.filter(e=>e.who||e.act).map(e=>Object.assign(e,SM[e.n]||{}));
  for(const e of L)if(e.F){const q=Mouth.track(e.F,60,.8);e.op=q.open;e.rd=q.round}
  // 보이는 사람: 'on'이 바뀔 때까지 이어짐
  let on='bpn';for(const e of L){if(e.on)on=e.on;e.vis=on}
  const NAME={k:['케이','#3ad6a8'],s:['세리나','#ff4a4a'],b:['베스','#ff8ad8'],p:['픽시','#bfeaff'],r:['블랙레이','#ff7a3a'],n:['네이비스','#38e8ff'],d:['딥다크','#b98aff']};
  const CAMS={front:[[0,1.62,4.9],[0,1.25,.4],44],trio:[[0,1.62,3.4],[0,1.34,-.2],38],close_b:[[.15,1.6,1.95],[.05,1.5,.1],32],close_p:[[-1.1,1.5,2.0],[-1.2,1.36,.2],32],close_n:[[1.0,1.62,1.1],[1.15,1.54,-.8],32],
    side:[[2.9,1.65,3.0],[-1.7,1.3,.8],36],side2:[[-2.9,1.65,3.0],[1.6,1.3,.8],36],rear:[[-.6,1.95,-1.3],[1.7,1.2,1.1],50]};
  if(V)Object.assign(CAMS,{front:[[0,1.6,6.0],[0,1.08,.5],58],trio:[[0,1.6,4.5],[0,1.26,0],50],close_b:[[.1,1.6,2.3],[0,1.47,.05],46],close_p:[[-.72,1.45,2.3],[-.8,1.24,.2],46],close_n:[[.7,1.62,1.95],[.82,1.45,-.35],46],
    side:[[1.5,1.6,4.6],[-.75,1.12,.6],56],side2:[[-1.5,1.6,4.6],[.75,1.12,.6],56],rear:[[.3,1.95,-1.35],[.62,1.15,1.4],62]});
  Object.assign(CAMS,{open:[[0,1.6,6.0],[0,1.08,.5],58],staff:[[.14,1.6,4.7],[.14,1.26,0],55],enter:[[-3.9,1.65,3.6],[1.6,1.05,1.0],62],main:[[-3.95,1.65,3.75],[.05,1.12,.9],59],guest:[[.08,1.66,-1.12],[.08,1.3,1.8],66]});
  // 걷는 길: 문(x 4.9) → 자리. [시작 초, 도착 초, 시작 x, 시작 z]
  const T_IN=(tl.L.find(e=>e.act&&!e.who)||{t:9}).t,WALK={k:[T_IN-.2,T_IN+4.75,4.75,1.9],r:[T_IN-.2,T_IN+4.9,5.7,1.95]};
  const wAt=(w,t)=>{const q=WALK[w];if(!q)return null;const [px,pz]=POS[w],D=Math.hypot(px-q[2],pz-q[3]),T1=q[1]-q[0],a=.5,v=D/(T1-a/2),u=t-q[0];if(u<=0)return {x:q[2],z:q[3],v:0,d:0,in:false};let sd=u<T1-a?v*u:u<T1?v*(T1-a)+v*(u-T1+a)-v*(u-T1+a)**2/(2*a):D;const f=Math.min(1,sd/D),sp=u<T1-a?v:u<T1?v*(1-(u-T1+a)/a):0;return {x:q[2]+(px-q[2])*f,z:q[3]+(pz-q[3])*f,v:sp,d:sd,in:true,dir:Math.atan2(px-q[2],pz-q[3]),u:u-T1}};
  const sm=(a,b,x)=>{x=Math.min(1,Math.max(0,(x-a)/(b-a)));return x*x*(3-2*x)};
  const wp=(w,bn)=>{const v=new T.Vector3();C[w].K.B[bn].getWorldPosition(v);return v};
  for(const w of WS){C[w].root.updateMatrixWorld(true);C[w].hp0=wp(w,'head')}
  const R=(a,b)=>{const v=Math.sin(a*12.9898+b*78.233)*43758.5453;return v-Math.floor(v)};
  let last=-1;
  window.__frame=(t)=>{const dt=last<0?1/30:Math.min(.1,Math.max(0,t-last));last=t;
    let cur=L.filter(e=>e.t<=t+.05).pop()||L[0];const cov=window.__cov;if(cov){cur={...cur,cam:'cov',vis:cov.vis};CAMS.cov=cov.cam}const vis='bpnkr';
    const speaking=w=>L.some(e=>e.who===w&&t>=e.t&&t<=e.t+e.d);
    try{kayWalk(C.p.K,dt,0)}catch(e){}
    // 카메라(줄마다 정한 구도, 컷 뒤 아주 천천히 다가감)
    const [cp0,lp,fv]=CAMS[cur.cam]||CAMS.front,u=Math.min(1,(t-cur.t)/5),push=1-.04*u;
    cam.fov=fv;cam.updateProjectionMatrix();cam.position.set(lp[0]+(cp0[0]-lp[0])*push,cp0[1],lp[2]+(cp0[2]-lp[2])*push);cam.lookAt(...lp);cam.updateMatrixWorld();
    const spk=cur.who;
    WS.forEach((w,i)=>{const c=C[w];const staffOnly=cur.cam==='open'||cur.cam==='staff',wk0=wAt(w,t);c.root.visible=vis.includes(w)&&!(staffOnly&&!'bpn'.includes(w))&&!(cur.cam==='guest'&&'bpn'.includes(w))&&!(wk0&&!wk0.in);if(!vis.includes(w))return;
      if(c.py0===undefined){c.py0=c.K.B.pelvis.position.y;c.m=0}
      if(wk0){c.root.position.x=wk0.x;c.root.position.z=wk0.z;const y1=POS[w][2]*Math.PI/180,f=sm(-.45,.35,wk0.u??-9),d0=Math.atan2(Math.sin(y1-wk0.dir),Math.cos(y1-wk0.dir));if(wk0.in){c.yaw=wk0.dir+d0*f;c.root.rotation.y=c.yaw}
        c.m=Math.min(1,wk0.v/.7);for(const n in c.base)c.K.B[n].quaternion.copy(c.base[n]);kayModel.ch=CH[w];c.K.ph=wk0.d/1.5*6.2832;kayWalk(c.K,dt,wk0.v)}
      const wq={},wy=c.K.B.pelvis.position.y;if(c.m>0)for(const n in c.base)wq[n]=c.K.B[n].quaternion.clone();
      for(const n in c.base)c.K.B[n].quaternion.copy(c.base[n]);if(c.m>0)for(const n in wq)c.K.B[n].quaternion.slerp(wq[n],c.m);if(wk0)c.K.B.pelvis.position.y=c.py0+(wy-c.py0)*c.m;
      c.root.updateMatrixWorld(true);if(wk0)c.hp0=wp(w,'head');
      const ph=i*1.37,sp=speaking(w);for(const [bn,dg] of (V||cur.cam==='close_p'?[]:ARM[w]||[]))c.rot(bn,[1,0,0],dg,1);
      c.rot('spine_02',[1,0,0],1.2*Math.sin(t*1.75+ph),1);c.rot('pelvis',[0,0,1],.8*Math.sin(t*.45+ph),0);
      // 고개: 말하는 사람은 카메라 쪽, 듣는 사람은 말하는 사람 쪽(사람마다 반응이 조금씩 늦음)
      let target=null;if(c.m>.3)target=null;else if(sp)target=cur.to?C[cur.to].hp0.clone():'bpn'.includes(w)?cam.position.clone():C.b.hp0.clone();else if(spk&&spk!==w&&t>cur.t+.2+.8*R(i,cur.n))target=C[spk].hp0.clone();
      let ty=3*Math.sin(t*.41+ph*2.3),tx=2*Math.sin(t*.33+ph*1.7);
      if(target){const hp=c.hp0,a=Math.atan2(target.x-hp.x,target.z-hp.z)-c.yaw;let d=Math.atan2(Math.sin(a),Math.cos(a))*180/Math.PI;ty=Math.max(-55,Math.min(55,d));tx=Math.max(-14,Math.min(14,-(target.y-hp.y)/Math.max(.3,Math.hypot(target.x-hp.x,target.z-hp.z))*40))}
      const k=1-Math.exp(-dt*(4.5+4*R(i,99)));c.hy+=(ty-c.hy)*k;c.hx+=(tx-c.hx)*k;c.g+=((sp?1:0)-c.g)*(1-Math.exp(-dt*5));
      const nod=c.g*(2.6*Math.sin(t*6.1+ph)+1.4*Math.sin(t*9.7+ph*2));
      c.rot('neck_01',[0,1,0],c.hy*.4,1);c.rot('head',[0,1,0],c.hy*.6,1);c.rot('head',[1,0,0],c.hx+nod,1);
      const gs=c.g*(14+10*Math.sin(t*3.3+ph));
      if(w==='k')c.rot('lowerarm_l',[1,0,0],-gs,1);
      if(w==='s'){c.rot('lowerarm_r',[1,0,0],-gs,1);c.rot('lowerarm_l',[1,0,0],-gs*.4,1)}
      if(w==='b')c.rot('spine_03',[0,1,0],c.g*3*Math.sin(t*1.8),1);
      if(w==='j'){const g2=c.g*(9+6*Math.sin(t*2.6+ph));c.rot('lowerarm_l',[1,0,0],-g2,1)}
      if(w==='o'){const g2=c.g*(12+8*Math.sin(t*1.6+ph));c.rot('lowerarm_r',[1,0,0],-g2,1);c.rot('lowerarm_l',[1,0,0],-g2*.7,1)}
      if(w==='p'){const g2=c.g*(18+12*Math.sin(t*4.1+ph));c.rot('lowerarm_r',[1,0,0],-g2,1);c.rot('spine_03',[0,1,0],c.g*5*Math.sin(t*2.6),1);c.root.position.y=c.y0+.04*c.g*Math.abs(Math.sin(t*8.5))}
      if(w==='r'){c.rot('lowerarm_l',[1,0,0],-gs*1.5,1);c.rot('upperarm_l',[1,0,0],-c.g*(10+8*Math.sin(t*2.3)),1);c.rot('spine_03',[0,1,0],c.g*4*Math.sin(t*2.6),1)}
      if(w==='d'){c.rot('spine_03',[0,1,0],c.g*3*Math.sin(t*1.6),1);c.rot('lowerarm_l',[1,0,0],-gs*.35,1)}
      if(w==='n')c.rot('head',[0,0,1],c.g*2*Math.sin(t*1.1),0);
      if(c.mo){let o=0,rr=0;for(const e of L){if(e.who===w&&e.op&&t>=e.t&&t<e.t+e.d+.1){const q=Math.round((t-e.t)*60);if(q<e.op.length&&e.op[q]>o){o=e.op[q];rr=e.rd[q]}}}c.mo.set(o,rr)}
      c.root.updateMatrixWorld(true)});
    if(C.p.K.dust)C.p.K.dust.visible=C.p.root.visible;
    r.render(sc,cam);g.drawImage(r.domElement,0,0,W,H);if(cov){window.__covdraw(g,W,H);return cv.toDataURL('image/jpeg',.95)}
    const stroke=(txt,x,y,sz,col,lw=8)=>{g.font=`900 ${sz}px KR`;const mw=g.measureText(txt).width;if(mw>W-140){sz=Math.floor(sz*(W-140)/mw);g.font=`900 ${sz}px KR`}g.textAlign='center';g.lineJoin='round';g.lineWidth=lw;g.strokeStyle='rgba(0,0,0,.85)';g.strokeText(txt,x,y);g.fillStyle=col;g.fillText(txt,x,y)};
    // 릴스 자막(2026-12-27 사용자): 한국어 위(크게 흰색), 영어 아래(작게 노랑). 길면 두 줄로 나눔. 글자 안전 영역(y 250~1550, 아래쪽 x 60~890) 안에 둠
    const wrap=(txt,sz,mw)=>{g.font=`900 ${sz}px KR`;if(g.measureText(txt).width<=mw)return [txt];const w=txt.split(' ');let b=null,bd=1e9;for(let i=1;i<w.length;i++){const a=w.slice(0,i).join(' '),c=w.slice(i).join(' '),d=Math.max(g.measureText(a).width,g.measureText(c).width);if(d<bd){bd=d;b=[a,c]}}return b||[txt]};
    const fit=(txt,sz)=>{for(;;sz-=2){const a=wrap(txt,sz,790);g.font=`900 ${sz}px KR`;if(sz<=30||a.every(l=>g.measureText(l).width<=790))return [a,sz]}};
    const lines2=la=>{let y=1330;const [ka,ks]=fit(la.ko,60),[ea,es]=fit(la.en,42);for(const l of ka){stroke(l,475,y,ks,'#ffffff',11);y+=70}y-=8;for(const l of ea){stroke(l,475,y,es,'#fff200',8);y+=50}};
    if(t<3){const a=sm(0,.4,t)*(1-sm(2.4,3,t));g.globalAlpha=a;stroke('공주님의 분식집',W/2,V?360:105,96,'#fff',14);stroke('베스 · 픽시 · 네이비스의 분식집 도전',W/2,V?428:162,V?46:38,'#ffd34a',9);g.globalAlpha=1}
    if(t>=3){g.font='700 30px KR';g.textAlign='left';g.fillStyle='rgba(0,0,0,.45)';const lab='공주님의 분식집';const wd=g.measureText(lab).width;const ly=V?230:0,lx=V?20:0;g.fillRect(40+lx,40+ly,wd+36,52);g.fillStyle='#fff';g.fillText(lab,58+lx,77+ly)}
    const subs=L.filter(e=>e.who&&t>=e.t-.05&&t<=e.t+e.d+.35);if(subs.length){const la=subs[subs.length-1];const [nm,col]=NAME[la.who];g.font='900 34px KR';const nw=g.measureText(nm).width;g.fillStyle=col;const sy=V?-432:0,sx=V?475:W/2;g.fillRect(sx-nw/2-18,H-262+sy,nw+36,48);g.fillStyle='#111';g.textAlign='center';g.fillText(nm,sx,H-226+sy);
      if(V)lines2(la);else{stroke(la.ko,W/2,H-128,58,'#ffffff',10);stroke(la.en,W/2,H-66,34,'#fff200',7)}}   // 2026-12-26 사용자: 한글이 기준(크게 위), 영어는 보조(작게 아래)
    // 예능 자막(몸을 피해 놓음)
    for(const e of L){const cap=e.cap;if(!cap||t<3)continue;const u2=t-e.t-.15;if(u2<0||u2>2.2)continue;if(V&&L.some(q=>q.cap&&q.t>e.t&&t>=q.t+.15))continue;const s=u2<.18?.6+.4*u2/.18*1.15:u2<.3?1.15-(u2-.18)/.12*.15:1;
      const bodies=WS.filter(w=>C[w].root.visible).map(w=>{const a=wp(w,'head');a.y+=.16;a.project(cam);const b2=C[w].K.B.pelvis?wp(w,'pelvis'):C[w].root.position.clone().setY(C[w].hh*.55);b2.project(cam);if(a.z>1)return null;const ax=(a.x+1)/2*W,ay=(1-a.y)/2*H,bx=(b2.x+1)/2*W,by=(1-b2.y)/2*H;const hw=Math.max(60,Math.abs(by-ay)*.42);return [Math.min(ax,bx)-hw,Math.max(ax,bx)+hw,ay-20,by+40]}).filter(Boolean);
      {const q=[[-1.75,2.1],[1.75,2.1],[-1.75,2.72],[1.75,2.72]].map(([x,y])=>new T.Vector3(x,y,-1.45).project(cam));if(q.every(v=>v.z<1)){const xs=q.map(v=>(v.x+1)/2*W),ys=q.map(v=>(1-v.y)/2*H);bodies.push([Math.min(...xs),Math.max(...xs),Math.min(...ys),Math.max(...ys)])}}
      g.font='900 84px KR';const cw=V&&cur.cam.startsWith('close')?0:Math.min(g.measureText(cap).width,W-140)*1.15/2+20,ch=62;
      const cand=V?[cur.cam.startsWith('close')?[235,640]:cur.cam==='trio'?[620,346]:cur.cam==='staff'?[620,346]:cur.cam==='guest'?[W/2,420]:[W/2,400]]:[[W/2,150],[W*.25,150],[W*.75,150],[W*.15,300],[W*.85,300],[W/2,300],[W*.15,470],[W*.85,470],[W/2,560]];let best=cand[0],bd=-1e9;
      for(const [c0x,cy] of cand){const cx=Math.min(Math.max(c0x,cw+30),W-cw-30);let d=1e9;for(const [x0,x1,y0,y1] of bodies){const ex=Math.max(x0-(cx+cw),(cx-cw)-x1),ey=Math.max(y0-(cy+ch),(cy-ch)-y1);d=Math.min(d,ex>0&&ey>0?Math.hypot(ex,ey):Math.max(ex,ey))}if(d>bd+1&&!(bd>=40&&d>=40)){bd=d;best=[cx,cy]}}
      g.save();g.translate(best[0],best[1]);g.rotate(-.04);g.scale(s,s);g.globalAlpha=1-sm(1.9,2.2,u2);if(V&&cur.cam.startsWith('close')){const q=cap.split(' '),m=q.length>1?[q.slice(0,Math.ceil(q.length/2)).join(' '),q.slice(Math.ceil(q.length/2)).join(' ')]:q;m.forEach((l,i)=>stroke(l,0,i*92,84,'#ff5fa8',14))}else stroke(cap,0,0,84,'#ff5fa8',14);g.restore()}
    if(t>tl.end-1.2){g.fillStyle=`rgba(0,0,0,${sm(tl.end-1.2,tl.end,t)})`;g.fillRect(0,0,W,H)}
    return cv.toDataURL('image/jpeg',.9)};
  window.__dbg={merr:window.__merr,mo:Object.fromEntries(WS.map(w=>[w,!!C[w].mo]))};
},[POSE,tl,SCR,W,H,+(process.env.LUM||.8),+(process.env.STG||.85)]);

if(process.env.DBG){console.log(JSON.stringify(await p.evaluate(()=>window.__dbg)),errs.slice(0,3));await b.close();process.exit(0)}
// 릴스 커버 시안: COVER=<시안 파일.js> REEL=1 (시안 파일은 {이름:{t,vis,cam,setup,draw}}를 내보냄)
if(process.env.COVER){const CV=require(require('path').resolve(process.env.COVER));for(const k of (process.env.PICK||Object.keys(CV).join('')).split('')){const c=CV[k];
  await p.evaluate(([c,su,dr])=>{window.__cov=c;const G=window.__set.G0;window.__n0=window.__n0||G.children.length;while(G.children.length>window.__n0)G.remove(G.children[G.children.length-1]);for(const o of window.__set.sign)o.visible=true;(0,eval)('('+su+')')(window.__set);window.__covdraw=(0,eval)('('+dr+')')},[{vis:c.vis,cam:c.cam},String(c.setup||(()=>{})),String(c.draw)]);
  let d;for(let u=c.t-1.2;u<=c.t+1e-6;u+=.1)d=await p.evaluate(t=>window.__frame(t),u);fs.writeFileSync(OUT+'_'+k+'.jpg',Buffer.from(d.split(',')[1],'base64'))}console.log(errs.slice(0,3));await b.close();process.exit(0)}
if(process.env.STILLS){for(const t of process.env.STILLS.split(',').map(Number)){let d;for(let u=t-1.2;u<=t+1e-6;u+=.1)d=await p.evaluate(t=>window.__frame(t),u);fs.writeFileSync(OUT+'_'+t.toFixed(1)+'.jpg',Buffer.from(d.split(',')[1],'base64'))}console.log(errs.slice(0,3));await b.close();process.exit(0)}
if(process.env.MT){const fr=[];for(const w of ['k','s','b','j','o','p','n','r','d'])for(const v of [0,.45]){await p.evaluate(o=>{window.__faceCam=o.w;window.__mt=o},{w,a:0,v});const d=await p.evaluate(t=>window.__frame(t),40);fr.push(Buffer.from(d.split(',')[1],'base64'))}fr.forEach((b,i)=>fs.writeFileSync(OUT+'_'+String(i).padStart(2,'0')+'.jpg',b));await b.close();process.exit(0)}
const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate',String(fps),'-c:v','mjpeg','-i','-','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p',OUT]);
const N=Math.round((t1-t0)*fps),st=Date.now();
for(let u=Math.max(0,t0-1.5);u<t0;u+=1/fps)await p.evaluate(t=>window.__frame(t),u);   // 조각 이음매에서 고개·입이 튀지 않게 미리 돌림
for(let i=0;i<N;i++){const t=t0+i/fps;const d=await p.evaluate(t=>window.__frame(t),t);if(!ff.stdin.write(Buffer.from(d.split(',')[1],'base64')))await new Promise(r=>ff.stdin.once('drain',r));
  if(i%150===0)console.log(`${i}/${N} ${((Date.now()-st)/1000/(i+1)).toFixed(2)}s/장`)}
ff.stdin.end();await new Promise(r=>ff.on('close',r));console.log('끝',errs.slice(0,3));await b.close()})();
