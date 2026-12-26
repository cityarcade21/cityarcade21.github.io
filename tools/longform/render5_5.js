// 분식집 10분 5 "심야 분식집"(2026-12-26): node tools/longform/render5_5.js <timeline.json> <한글글꼴.ttf> <저장.mp4> [시작초] [끝초] [fps]
// render5.js를 넓힌 것. 대본 tools/longform/ep_bunsik10_5.json(만드는 곳 ep_bunsik10_5_build.py). 배경은 전부 3D(밤 분식집: 계산대·창가 탁자·문 앞 세 구역).
// 대본 열쇠: cam(CAMS 이름) on(보이는 사람) lay(LAY 자리 묶음) ps(자세 p:nod,s:stir) show(소품 +cup,-cup) sign(간판 네 글자 불) fx(flicker·sing·dawn) cap(분홍 자막)
// 시험: STILLS=초,초 (그 초의 한 장씩) / CHECK=1 (줄마다 머리가 화면 안인지·자막에 가리는지 숫자로) / DBG=1
const {chromium}=require('playwright'),fs=require('fs'),{spawn}=require('child_process');
const [TL,FONT,OUT,T0='0',T1='',FPS='30']=process.argv.slice(2);const tl=JSON.parse(fs.readFileSync(TL,'utf8'));const SCR=JSON.parse(fs.readFileSync(__dirname+'/ep_bunsik10_5.json','utf8'));
const rd=f=>JSON.parse(fs.readFileSync(__dirname+'/'+f,'utf8')),POSE={...rd('pose_trio.json'),...rd('pose_trio2.json'),...rd('pose_c.json')};
const W=1920,H=1080,fps=+FPS,t0=+T0,t1=T1?+T1:tl.end;
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
const p=await b.newPage({viewport:{width:W,height:H}});const errs=[];p.on('pageerror',x=>errs.push(x.message));
await p.route(/fonts\.|open-meteo|script\.google|googleusercontent/,r=>r.abort());
await p.route(/__kr\.ttf/,r=>r.fulfill({path:FONT,contentType:'font/ttf'}));
await p.route(/cityarcade21\.(github\.io|com)\/(index\.html)?(\?.*)?$/,async r=>{const res=await r.fetch();let t=await res.text();t=t.replace('let kayMP=null;','let kayMP=null;window.__TA={QS,kayModel,kayInst,kayWalk,reset:()=>{kayMP=null},ENV,applyEnv,sunAt,localHour};');r.fulfill({response:res,body:t,headers:{...res.headers(),'content-type':'text/html'}})});
await p.addInitScript(()=>{try{localStorage.setItem('ca-player',JSON.stringify({char:'kay',pid:'qa0',name:'ClaudeTest',sent:1}))}catch(e){}});
await p.goto('https://cityarcade21.com/?city=manhattan&hour=15&date=2026-07-01&char=kay&at=-73.9837,40.7536');await p.waitForTimeout(5000);
await p.click('#tapStart').catch(()=>{});await p.waitForTimeout(800);await p.evaluate(()=>document.getElementById('start')&&document.getElementById('start').click());await p.waitForTimeout(8000);
await p.waitForFunction(()=>window.__TA&&window.__TA.ENV.hs!==undefined,null,{timeout:90000}).catch(()=>console.log('낮밤 적용 안 됨'));await p.waitForTimeout(2500);
await p.addScriptTag({path:__dirname+'/../characters/mouth.js'});
await p.evaluate(async([POSE,tl,SCR,W,H])=>{const T=THREE,sc=window.__scene,{QS,kayModel,kayInst,kayWalk,reset}=window.__TA,wk=window.__walker;
  const f=new FontFace('KR','url(/__kr.ttf)');await f.load();document.fonts.add(f);
  // 도시와 도시 빛은 모두 끄고 밤 분식집을 원점에 세움. 무대는 0.1m 단위(G0 0.1배)
  for(const o of sc.children)o.visible=false;if(wk.P)wk.P.root.traverse(o=>o.visible=false);
  sc.background=new T.Color(0x070a14);sc.fog=null;
  const G0=new T.Group();G0.scale.setScalar(.1);sc.add(G0);let PAR=G0;
  const SK=.34,M=(c,o={})=>{const m=new T.MeshLambertMaterial({color:c,...o});m.color.multiplyScalar(SK);return m},MB=c=>new T.MeshBasicMaterial({color:c}),add=m=>{PAR.add(m);return m};
  const B=(w,h,d,c,x,y,z,ry=0)=>{const m=new T.Mesh(new T.BoxGeometry(w,h,d),typeof c==='number'?M(c):c);m.position.set(x,y,z);m.rotation.y=ry;return add(m)};
  const Cy=(r1,r2,h,c,x,y,z,s=16)=>{const m=new T.Mesh(new T.CylinderGeometry(r1,r2,h,s),typeof c==='number'?M(c):c);m.position.set(x,y,z);return add(m)};
  const Sp=(r,c,x,y,z)=>{const m=new T.Mesh(new T.SphereGeometry(r,16,12),typeof c==='number'?M(c):c);m.position.set(x,y,z);return add(m)};
  const grp=(fn)=>{const g=new T.Group();G0.add(g);const o=PAR;PAR=g;fn();PAR=o;return g};
  // SK: 게임 인물은 빛 합이 2쯤일 때 맞는 밝기라, 무대 색만 낮춰 밤 느낌을 냄
  let sd=7;const rnd=()=>(sd=(sd*16807)%2147483647)/2147483647;
  // 글자를 작은 상자로 쌓음(3D). ry: 벽에 붙일 때 돌림
  const vt=(txt,cw,ch,fs,col,cx,cy,cz,Wd,dep,ry=0)=>{const c=document.createElement('canvas');c.width=cw;c.height=ch;const g=c.getContext('2d');g.fillStyle='#fff';g.font='900 '+fs+'px KR';g.textAlign='center';g.textBaseline='middle';txt.split('|').forEach((t,i,a)=>g.fillText(t,cw/2,ch/2+(i-(a.length-1)/2)*fs*1.2));const d=g.getImageData(0,0,cw,ch).data,px=Wd/cw,pts=[];for(let y=0;y<ch;y++)for(let x=0;x<cw;x++)if(d[(y*cw+x)*4+3]>110)pts.push([x,y]);
    const mat=typeof col==='number'?M(col):col,im=new T.InstancedMesh(new T.BoxGeometry(px*1.02,px*1.02,dep),mat,pts.length),o=new T.Object3D();pts.forEach(([x,y],i)=>{o.position.set((x-cw/2)*px,-(y-ch/2)*px,dep/2);o.updateMatrix();im.setMatrixAt(i,o.matrix)});im.position.set(cx,cy,cz);im.rotation.y=ry;add(im);return im};
  const stool=(x,z,h)=>{Cy(1.8,1.8,.6,0xf29bb5,x,h-.3,z,20);Cy(.25,.35,h-.6,0xcccccc,x,(h-.6)/2,z,8)};
  // 바닥·벽·천장
  for(let i=-6;i<6;i++)for(let j=-3;j<15;j++)B(6.9,.3,6.9,(i+j)&1?0xf2ece2:0xcfc4b2,i*7+3.5,.15,j*7-10);
  B(90,42,1,0xfff3e0,0,21,-16.5);B(1,42,120,0xf6e6cc,-43,21,40);B(1,42,120,0xf6e6cc,43,21,40);B(90,1,120,0xeee2cc,0,38,40);B(90,42,1,0xf6e6cc,0,21,98);
  for(let i=-4;i<=12;i++)B(88,.6,.8,0xa57b4f,0,37.3,i*8);B(90,1.6,1.2,0x9a6a40,0,.8,-15.9);B(1.2,1.6,120,0x9a6a40,-42.4,.8,40);B(1.2,1.6,120,0x9a6a40,42.4,.8,40);
  // 간판 '심야분식': 글자마다 따로 켜짐(세리나 마법)
  B(35,7,1,0x3a1118,0,24,-15.9);B(33.6,5.8,1.2,0x1c0a10,0,24,-15.6);
  const SG=[...'심야분식'].map((ch,i)=>{const m=new T.MeshLambertMaterial({color:0x2c2226});vt(ch,96,96,84,m,-11.4+i*7.6,24,-14.9,5.6,.6);return m});
  const signL=new T.PointLight(0xff5a8c,0,60,1.6);signL.position.set(0,24,-9);G0.add(signL);
  const setSign=s=>{let n=0;SG.forEach((m,i)=>{const on=s[i]==='1';n+=on;m.color.setHex(on?0xffb0c8:0x2c2226);m.emissive.setHex(on?0xff3f80:0)});signL.intensity=.28*n};
  // 메뉴판·안내판·시계
  B(10,12.5,.8,0x6b4a2a,-24,15,-15.9);B(9,11.5,1,0x2d2d2d,-24,15,-15.6);vt('메뉴|떡볶이 4|김밥 3|어묵 2|호떡 2|라면 4',120,150,18,0xffe9a8,-24,15,-15.1,8.2,.35);
  B(10,12.5,.8,0x6b4a2a,24,15,-15.9);B(9,11.5,1,0x1f3f6f,24,15,-15.6);vt('밤에만|엽니다',110,120,30,0xffffff,24,15,-15.1,8.2,.45);
  const CK={x:35.5,y:27.5,z:-15.8};{const c=Cy(3.6,3.6,.6,0x6b4a2a,CK.x,CK.y,CK.z,40);c.rotation.x=Math.PI/2;const f2=Cy(3.2,3.2,.7,M(0xfffbf0,{emissive:0x55504a}),CK.x,CK.y,CK.z+.1,40);f2.rotation.x=Math.PI/2;
    for(let i=0;i<12;i++){const a=i/12*Math.PI*2,m=B(i%3?.18:.3,i%3?.5:.8,.2,0x222222,CK.x+Math.sin(a)*2.7,CK.y+Math.cos(a)*2.7,CK.z+.5);m.rotation.z=-a}}
  const hand=(w,l,c)=>{const g=new T.Group();g.position.set(CK.x,CK.y,CK.z+.65);G0.add(g);const m=new T.Mesh(new T.BoxGeometry(w,l,.15),M(c));m.position.y=l/2-.2;g.add(m);return g};const hH=hand(.34,1.9,0x222222),hM=hand(.2,2.7,0xc0392b);Sp(.25,0x222222,CK.x,CK.y,CK.z+.8);
  const HOUR=[10,11,12,13,14,15,17];   // 장 번호 → 시계 시각(1장=밤 11시 … 6장=새벽 5시)
  // 뒤쪽 주방 선반·냄비·노래하는 밥솥
  B(60,1,5,0xb08a60,0,13,-13.5);for(const x of [-20,-8,4])Cy(2,2,3,0x9aa0a8,x,15,-13.5,18);
  const cooker=grp(()=>{Cy(2.5,2.3,2.6,0xfafafa,0,1.3,0,24);const t=Sp(2.5,0xf0f0f0,0,2.6,0);t.scale.y=.45;B(1.6,.9,.3,0x333333,0,1.3,2.4);Sp(.22,M(0xff3030,{emissive:0xff2020}),.0,1.3,2.6)});cooker.position.set(16,13.5,-13.5);
  // 계산대와 음식
  B(40,8,5,0xd94a4a,0,4,6);B(41,.6,6,0xf4efe6,0,8.3,6);
  Cy(4,4,.8,0x333333,-13,9.0,6.5,28);Cy(3.6,3.6,.4,0xd0331d,-13,9.5,6.5,28);for(let i=0;i<18;i++){const m=Cy(.22,.22,1.4,0xf06a3a,-13+(rnd()-.5)*5,9.8,6.5+(rnd()-.5)*5,8);m.rotation.z=Math.PI/2;m.rotation.y=rnd()*3}
  for(let i=0;i<6;i++){const x=8.5+i*1.5;const m=Cy(.6,.6,.7,0x1a1a1a,x,9.2,5,16);m.rotation.z=Math.PI/2;const f2=Cy(.45,.45,.75,0xf4f0e0,x,9.2,5,16);f2.rotation.z=Math.PI/2;const y=Cy(.15,.15,.8,0xffc830,x,9.25,5,8);y.rotation.z=Math.PI/2}
  for(let i=0;i<4;i++){Cy(.08,.08,5,0xd9b98a,-19.5+i*1.1,11,5,6);for(let k=0;k<3;k++){const fc=B(1,.9,.25,0xe8c47a,-19.5+i*1.1,9.6+k*1.1,5);fc.rotation.z=.3*(k-1)}}
  for(const x of [-15,-5,5,15])stool(x,12.5,6.5);
  // 전등(밤 빛은 전등이 만든다)
  const LAMPS=[];const lamp=(x,z,k=1)=>{Cy(.1,.1,6,0x333333,x,34,z,6);const sh=new T.Mesh(new T.ConeGeometry(2.4,2.2,20,1,true),M(0x2f5d50,{side:T.DoubleSide}));sh.position.set(x,30.2,z);add(sh);const bm=M(0xfff2c0,{emissive:0xffd77a});Sp(.9,bm,x,29.4,z);const l=new T.PointLight(0xffc98a,.62*k,85,1.3);l.position.set(x,28.6,z);G0.add(l);LAMPS.push({l,bm,k:.62*k})};
  lamp(-14,3);lamp(0,3);lamp(14,3);lamp(-31,28,.9);lamp(31,27,.8);
  const amb=new T.AmbientLight(0x8492e0,.68),moon=new T.DirectionalLight(0x9fb4ff,.25),fill=new T.DirectionalLight(0xffe2c0,.25),dawnL=new T.DirectionalLight(0xffa860,0);
  moon.position.set(-7,6,4);fill.position.set(1,3,8);dawnL.position.set(-9,2.2,3);for(const l of [moon,fill,dawnL]){l.target.position.set(0,1,1);sc.add(l,l.target)}sc.add(amb);
  // 왼쪽 벽 창: 밤하늘·달·별·건물 그림자(전부 3D). 새벽에는 색이 바뀌고 해가 뜸
  const SKY=[MB(0x0a1030),MB(0x101a45),MB(0x1a2658)],SKYN=[0x0a1030,0x101a45,0x1a2658],SKYD=[0x7f9fe0,0xf5a9a6,0xffc473];
  SKY.forEach((m,i)=>B(.2,7,38,m,-42.4,26.5-i*7,29));
  const stars=grp(()=>{for(let i=0;i<46;i++)B(.1,.22,.22,MB(0xffffff),-42.25,16+rnd()*13,11+rnd()*36)});
  const moonM=grp(()=>{const m=Sp(2,MB(0xfff3c4),0,0,0);m.scale.x=.08});moonM.position.set(-42.2,25.5,39);
  const sunM=grp(()=>{const m=Sp(3,MB(0xffb050),0,0,0);m.scale.x=.06});sunM.position.set(-42.3,6,27);
  const WIN=[];for(let z=10.5;z<47;){const w=2.2+rnd()*3,h=3+rnd()*9;B(.3,h,w,MB(0x04060d),-42.15,9+h/2,z+w/2);for(let k=0;k<h*w*.25;k++){const m=MB(0xffd46a);WIN.push(m);B(.1,.35,.3,m,-41.98,9.6+rnd()*(h-1.2),z+.4+rnd()*(w-.8))}z+=w+.15}
  for(const [y,h,z,d] of [[9,.9,29,39.6],[30,.9,29,39.6],[19.5,.5,29,38],[19.5,21,10,.9],[19.5,21,48,.9],[19.5,21,22.7,.5],[19.5,21,35.3,.5]])B(.9,h,d,0x6b4a2a,-41.9,y,z);
  B(2.2,.5,39.6,0x7d593a,-41.3,8.6,29);
  // 오른쪽 벽 문(유리문·종·발판)
  B(.9,22,1,0x6b4a2a,42.2,11,19.6);B(.9,22,1,0x6b4a2a,42.2,11,31.4);B(.9,1,12.8,0x6b4a2a,42.2,22.4,25.5);B(.5,21.8,10.8,0x2f5d50,42.3,10.9,25.5);B(.2,11,8.4,MB(0x0e1638),42.0,14.5,25.5);B(.5,.5,2,0xd8b24a,41.8,10,29.6);
  Sp(.7,M(0xe0b84a,{emissive:0x5a4410}),41.2,23.6,25.5);B(10,.15,16,0x8a3b3b,36,.32,25.5);vt('어서 오세요',220,50,40,0xffe9a8,36,.42,25.5,9,.1).quaternion.setFromRotationMatrix(new T.Matrix4().makeBasis(new T.Vector3(0,0,1),new T.Vector3(1,0,0),new T.Vector3(0,1,0)));
  vt('영업중',150,60,44,M(0xfff4f6,{emissive:0x2fa8ff}),41.9,25.5,25.5,7,.3,-Math.PI/2);
  // 창가 서서 먹는 탁자
  B(8,.6,26,0xb08a60,-29,10,28);for(const [x,z] of [[-32,16.5],[-26,16.5],[-32,39.5],[-26,39.5]])Cy(.35,.35,9.7,0x555566,x,4.85,z,8);
  // 소품(대본 show로 켜고 끔)
  const PR={};
  PR.cup=grp(()=>{Cy(.42,.32,1.0,0xfafafa,0,.5,0,16);Cy(.36,.36,.05,0x6a3a1a,0,.98,0,16)});PR.cup.position.set(17,8.6,7.6);
  PR.tcup=grp(()=>{Cy(.42,.32,1.0,0xfafafa,0,.5,0,16);Cy(.36,.36,.05,0x6a3a1a,0,.98,0,16)});PR.tcup.position.set(-30.5,10.3,20.5);
  PR.mount=grp(()=>{Cy(2.1,1.3,.9,0xfafafa,0,.45,0,24);for(let i=0;i<34;i++){const h=rnd(),m=Cy(.2,.2,1.2,0xf06a3a,(rnd()-.5)*3.2*(1-h),.9+h*2.6,(rnd()-.5)*3.2*(1-h),8);m.rotation.z=Math.PI/2;m.rotation.y=rnd()*3}Sp(.5,0xfffaf0,.7,2.6,.6);Sp(.5,0xfffaf0,-.6,3.1,.2);Sp(.5,0xfffaf0,.1,3.7,-.2)});PR.mount.position.set(13.2,8.6,7.2);
  PR.phone=grp(()=>{for(const a of [0,2.1,4.2]){const m=Cy(.07,.07,2.6,0x222222,Math.sin(a)*.7,1.1,Math.cos(a)*.7,6);m.rotation.z=Math.sin(a)*.5;m.rotation.x=-Math.cos(a)*.5}Cy(.08,.08,1.6,0x222222,0,2.9,0,6);const ph=B(.16,1.7,.95,0x111111,0,4.3,0);const rg=new T.Mesh(new T.TorusGeometry(1.5,.14,10,36),M(0xffffff,{emissive:0xfff0e0}));rg.position.set(0,4.3,0);rg.rotation.y=Math.PI/2;add(rg)});PR.phone.position.set(-6.8,8.6,7.2);PR.phone.rotation.y=-.35;
  const bowl=(y)=>{Cy(1.25,.75,.55,0xfafafa,0,y,0,20);Cy(1.27,1.27,.08,0xd23a2a,0,y+.28,0,20)};
  PR.bowl1=grp(()=>bowl(.28));PR.bowl2=grp(()=>bowl(.62));PR.bowl5=grp(()=>{bowl(.96);bowl(1.3);bowl(1.64)});for(const k of ['bowl1','bowl2','bowl5'])PR[k].position.set(4.6,8.6,7.6);
  PR.dbowl=grp(()=>{Cy(1.5,.9,.7,0xfafafa,0,.35,0,20);Cy(1.3,1.3,.1,0xd0331d,0,.68,0,20)});PR.dbowl.position.set(15.5,8.6,7.4);
  PR.hott=grp(()=>{Cy(1.9,1.9,.15,0xfafafa,0,.08,0,24);for(let i=0;i<4;i++)Cy(1.2,1.25,.3,0xc98a3a,(rnd()-.5)*.5,.3+i*.32,(rnd()-.5)*.5,18)});PR.hott.position.set(11.5,8.6,7.6);
  const STEAM=[];PR.ramen=grp(()=>{Cy(1.7,1.5,1.1,0xe2b23a,0,.55,0,24);Cy(1.55,1.55,.1,0xe2622a,0,1.08,0,24);B(.9,.25,.5,0x333333,0,.9,1.9);B(.9,.25,.5,0x333333,0,.9,-1.9);for(let i=0;i<7;i++){const m=Sp(.5,new T.MeshBasicMaterial({color:0xffffff,transparent:true,opacity:.3}),0,2,0);STEAM.push(m)}});PR.ramen.position.set(-29,10.3,28);
  PR.till=grp(()=>{B(3.4,1.1,2.6,0x333842,0,.55,0);B(3,.2,2.2,0x555c6a,0,1.2,0);for(let i=0;i<5;i++)Cy(.32,.32,.12,0xe8c040,-1+i*.5,1.36,.3-(i%2)*.6,12)});PR.till.position.set(-2,8.6,7.2);
  for(const k in PR)PR[k].visible=false;
  const WS=['k','s','r','p','b','d'];
  const CH={k:'kay',s:'ember',b:'bess',p:'pixie',r:'blackred',d:'deepdark'},FIT={k:'tee',s:'coat',b:'dress'};
  // 자리 묶음 [x,z,몸 방향 도(0=카메라 쪽 +z)]. 계산대 뒤 직원은 깊이·방향이 서로 다르다
  const SA=[-1.25,.22,20],SB=[.15,-.75,0],SC=[1.35,.15,-18],SD=[-.6,.2,22],CR=[2.05,1.15,-58],CL=[-2.2,1.15,72],DR=[3.5,2.65,-82],W1=[-3.72,1.75,78],W2=[-3.66,2.75,92],W3=[-3.72,3.75,106];
  const LAY={L1:{s:SA,r:SB,p:SC},L2d:{s:SA,r:SB,p:SC,k:DR},L2:{s:SA,r:[1.3,.12,-25],p:[.1,-.75,8],k:CR},
    L3d:{s:SA,r:[1.3,.12,-25],p:[.1,-.75,8],k:CR,b:DR},L3:{s:[.3,-.8,-5],r:[1.3,.12,-25],p:[-.2,.2,18],k:CR,b:CL},
    L4d:{s:SA,r:[-.5,-.8,10],p:[1.15,.1,-20],d:DR,k:W1,b:W2},L4:{s:SA,r:[-.5,-.8,10],p:[1.15,.1,-20],d:CR,k:W1,b:W2},
    L5:{k:W1,b:W2,d:W3,s:[-2.95,1.05,25],r:[-2.15,.95,-25],p:[-2.9,4.32,178]},
    L6:{s:[-.2,.2,5],p:[1.4,.12,-12],r:[-1.5,.15,28],k:CR,b:CL,d:[-3.0,1.9,70]}};
  // 자세: 매 프레임 더하는 뼈 돌림(몸 기준 x축: -는 팔 앞으로 듦, +는 숙임), y는 몸 높이, zz는 조는 사람
  const PS={'':{},stir:{a:[['upperarm_l',-34],['lowerarm_l',-52],['upperarm_r',-34],['lowerarm_r',-52]],stir:1},cross:{a:[['upperarm_r',-20],['lowerarm_r',-95],['upperarm_l',-20],['lowerarm_l',-95]]},
    cast:{a:[['upperarm_l',-150],['upperarm_r',-150],['lowerarm_l',-12],['lowerarm_r',-12],['spine_03',-6]],cast:1},
    nod:{a:[['spine_03',7],['neck_01',12],['head',24]],zz:1},stirnod:{a:[['upperarm_l',-34],['lowerarm_l',-52],['upperarm_r',-34],['lowerarm_r',-52],['neck_01',12],['head',22]],stir:1,zz:1},
    slump:{a:[['spine_01',20],['spine_02',20],['spine_03',18],['neck_01',8],['head',6],['upperarm_l',-78],['upperarm_r',-78],['lowerarm_l',-22],['lowerarm_r',-22]],zz:2},
    peek:{a:[['upperarm_l',-60],['upperarm_r',-60],['lowerarm_l',-100],['lowerarm_r',-100]],y:-.42},phone:{a:[['upperarm_r',-58],['lowerarm_r',-78]]}};
  const C={};
  for(const w of WS){QS.set('char',CH[w]);if(FIT[w])QS.set('fit',FIT[w]);else QS.delete('fit');reset();const _r=Math.random;Math.random=()=>0;const Mo=await kayModel();Math.random=_r;
    const {root,K}=kayInst(Mo);root.position.set(0,.03,0);sc.add(root);kayWalk(K,0,0);
    C[w]={root,K,base:null,hy:0,hx:0,g:0,y0:.03,hh:0,yaw:0,x:0,z:0,py:0};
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
  // 대본과 시간표를 합치고, 이어지는 상태(보이는 사람·자리·자세·소품·간판)를 줄마다 풀어 둠
  const SM={};for(const x of SCR)if(x.n)SM[x.n]=x;
  const E=[];let chap=0,CHAP=[null];for(const e of tl.L){if(e.sec){chap=e.sec;CHAP[chap]={title:e.title,clock:SCR.find(x=>x.sec===e.sec).clock,t:e.t};continue}E.push(Object.assign(e,SM[e.n]||{},{chap}))}
  {let on='spr',lay='L1',sign='0000',ps={},show={};for(const e of E){if(e.act==='card'){e.card=1;continue}
    if(e.on)on=e.on;if(e.lay)lay=e.lay;if(e.sign)sign=e.sign;if(e.ps){ps={...ps};for(const kv of e.ps.split(',')){const [a,b2]=kv.split(':');ps[a]=b2||''}}
    if(e.show){show={...show};for(const s of e.show.split(',')){show[s.slice(1)]=s[0]==='+'}}
    e.vis=on;e.L=lay;e.S=sign;e.P=ps;e.SH=show}
   for(let i=E.length-1;i>=0;i--)if(E[i].card){const n=E[i+1];Object.assign(E[i],{vis:'',L:n.L,S:n.S,P:n.P,SH:n.SH})}}
  const L=E.filter(e=>e.who);
  {let nx=1e9;for(let i=L.length-1;i>=0;i--)if(L[i].cap){L[i].capEnd=Math.min(2.4,nx-L[i].t-.05);nx=L[i].t}}
  for(const e of L)if(e.F){const q=Mouth.track(e.F,60,.8);e.op=q.open;e.rd=q.round}
  const NAME={k:['케이','#3ad6a8'],s:['세리나','#ff4a4a'],b:['베스','#ff8ad8'],p:['픽시','#bfeaff'],r:['블랙레이','#ff7a3a'],d:['딥다크','#b98aff']};
  // 구도 [카메라 자리],[보는 곳],화각. 머리뼈 높이: 케이 1.73 세리나 1.75 블랙레이 1.92 픽시 1.46 베스 1.71 딥다크 1.84 → 가까운 구도는 머리뼈-0.3을 봄(얼굴이 위쪽 3분의 1, 자막 띠는 계산대·탁자 높이)
  const CAMS={
    clock:[[2.6,1.75,2.4],[2.62,2.62,-1.6],27],sign:[[.4,1.5,4.6],[0,2.05,-1.5],36],sign6:[[-1.2,1.5,4.6],[-.6,2.05,-1.5],30],cooker:[[1.25,1.72,1.5],[1.6,1.6,-1.35],25],door:[[.9,1.62,3.25],[3.55,1.38,2.65],34],window:[[-.6,1.65,2.9],[-4.3,1.85,2.9],42],
    front:[[0,1.68,4.3],[0,1.3,.4],44],front4:[[.3,1.66,4.1],[.3,1.3,.3],43],front6:[[.1,1.68,4.3],[0,1.3,.4],44],
    close_s:[[-1.0,1.65,2.6],[-1.25,1.45,.22],32],close_p:[[.5,1.42,2.4],[1.35,1.16,.15],28],close_r:[[.4,1.8,1.8],[.15,1.62,-.75],32],
    two_sr:[[-.3,1.68,3.1],[-.55,1.5,-.2],34],two_sp:[[.2,1.6,3.6],[.05,1.32,.1],40],two_pr:[[1.25,1.62,3.0],[.8,1.4,-.2],34],
    two_kr:[[.85,1.68,3.4],[1.62,1.5,.6],32],close_k:[[1.2,1.65,3.4],[2.05,1.5,1.15],22],close_r2:[[1.0,1.8,2.6],[1.3,1.62,.12],32],close_p2:[[.3,1.45,1.8],[.1,1.16,-.75],32],
    side:[[2.9,1.7,3.0],[-1.0,1.4,.6],36],side2:[[-3.3,1.68,2.6],[.5,1.4,.5],38],
    two_bp:[[-.8,1.55,3.6],[-1.2,1.3,.65],34],close_b:[[-1.2,1.62,3.2],[-2.2,1.41,1.15],30],close_s3:[[.1,1.68,1.9],[.3,1.45,-.8],30],close_p3:[[0,1.42,2.3],[-.2,1.16,.2],32],
    close_p4:[[1.7,1.3,2.3],[1.15,1.0,.1],24],close_pR:[[1.6,1.45,2.4],[1.15,1.16,.1],24],close_d:[[1.7,1.74,3.5],[2.05,1.54,1.15],30],two_dr:[[.6,1.72,3.9],[.75,1.5,.2],38],close_r4:[[-.2,1.8,1.9],[-.5,1.62,-.8],28],win_kb:[[-.9,1.62,2.4],[-3.7,1.42,2.25],32],
    tab_wide:[[.6,1.68,2.9],[-3.2,1.35,1.95],44],tab_mid:[[-.4,1.65,2.75],[-3.7,1.42,2.75],38],tab_right:[[-.5,1.68,3.7],[-2.95,1.45,1.25],34],tab_r:[[-1.5,1.8,3.2],[-2.15,1.62,.95],30],tab_p:[[-1.3,1.5,5.7],[-3.0,1.15,4.0],34],
    close_k5:[[-1.4,1.65,1.95],[-3.72,1.51,1.75],24],close_b5:[[-1.3,1.63,2.85],[-3.66,1.49,2.75],24],close_d5:[[-1.4,1.76,3.65],[-3.72,1.62,3.75],24],
    close_s6:[[.25,1.67,2.7],[-.15,1.45,.2],28],two_sr6:[[-.8,1.7,3.3],[-.85,1.5,.2],32],close_r6:[[-1.3,1.8,2.6],[-1.5,1.62,.15],32],close_p6:[[.9,1.45,2.3],[1.45,1.08,.25],32],close_d6:[[-1.5,1.74,3.5],[-3.0,1.54,1.9],30]};
  const sm=(a,b,x)=>{x=Math.min(1,Math.max(0,(x-a)/(b-a)));return x*x*(3-2*x)};
  const wp=(w,bn)=>{const v=new T.Vector3();C[w].K.B[bn].getWorldPosition(v);return v};
  const R=(a,b)=>{const v=Math.sin(a*12.9898+b*78.233)*43758.5453;return v-Math.floor(v)};
  const lerpC=(m,a,b,k)=>m.color.setHex(a).lerp(new T.Color(b),k);
  const dawn0=(E.find(e=>e.fx==='dawn')||{t:1e9}).t;
  const LUM=.8,ALL=[amb,moon,fill,dawnL,signL,...LAMPS.map(o=>o.l)];
  let last=-1;
  window.__frame=(t)=>{const dt=last<0?1/30:Math.min(.1,Math.max(0,t-last));last=t;
    const cur=E.filter(e=>e.t<=t+.05).pop()||E[0];const vis=cur.vis;
    const speaking=w=>L.some(e=>e.who.includes(w)&&t>=e.t&&t<=e.t+e.d);
    try{kayWalk(C.p.K,dt,0)}catch(e){}
    // 무대 상태: 간판·소품·시계·빛
    setSign(cur.S);for(const k in PR)PR[k].visible=!!cur.SH[k];
    {const c0=HOUR[cur.chap-1],c1=HOUR[cur.chap],ct=CHAP[cur.chap].t,h=c0+(c1-c0)*sm(ct+.3,ct+1.9,t);hH.rotation.z=-h/12*Math.PI*2;hM.rotation.z=-h*Math.PI*2}
    const dk=sm(dawn0+.4,dawn0+5,t),fl=cur.fx==='flicker'?(R(Math.floor(t*14),3)<.45?.15:1):1;
    for(const o of LAMPS){o.l.intensity=o.k*fl*(1-.45*dk);o.bm.emissive.setHex(fl<1?0x332a18:0xffd77a)}
    fill.intensity=.25;amb.intensity=.68+.3*dk;lerpC(amb,0x8492e0,0xffd9c0,dk);moon.intensity=.25*(1-dk);dawnL.intensity=.55*dk;
    SKY.forEach((m,i)=>lerpC(m,SKYN[i],SKYD[i],dk));stars.visible=dk<.5;moonM.position.y=25.5-10*dk;moonM.visible=dk<.7;sunM.position.y=6+8.5*dk;for(const m of WIN)m.color.setHex(dk>.6?0x39404f:0xffd46a);
    const sing=cur.fx==='sing';cooker.position.y=13.5+(sing?.5*Math.abs(Math.sin(t*9)):0);cooker.rotation.z=sing?.12*Math.sin(t*9):0;
    STEAM.forEach((m,i)=>{const u=(t*.45+i/7)%1;m.position.set(Math.sin(i*2.4+t)*.5,1.3+u*5,Math.cos(i*1.7)*.5);m.scale.setScalar(.5+u*1.3);m.material.opacity=.32*(1-u)});
    for(const l of ALL)l.intensity*=LUM;   // 2026-12-26 사용자(D판에서 고름): 눈부시지 않게 모든 빛 0.8배
    // 카메라(줄마다 정한 구도, 컷 뒤 아주 천천히 다가감)
    const [cp0,lp,fv]=CAMS[cur.cam]||CAMS.front,u=Math.min(1,(t-cur.t)/5),push=1-.04*u;
    cam.fov=fv;cam.updateProjectionMatrix();cam.position.set(lp[0]+(cp0[0]-lp[0])*push,cp0[1],lp[2]+(cp0[2]-lp[2])*push);cam.lookAt(...lp);cam.updateMatrixWorld();
    const spk=cur.who?cur.who[0]:null,lay=LAY[cur.L];
    for(const w of WS){const c=C[w],q=lay[w];if(q){c.x=q[0];c.z=q[1];c.yaw=q[2]*Math.PI/180}}
    const hpos=w=>new T.Vector3(C[w].x,C[w].y0+C[w].hh+C[w].py,C[w].z);
    WS.forEach((w,i)=>{const c=C[w];c.root.visible=vis.includes(w)&&!!lay[w];if(!c.root.visible)return;for(const n in c.base)c.K.B[n].quaternion.copy(c.base[n]);
      const ps=PS[cur.P[w]||'']||{},ph=i*1.37,sp=speaking(w);c.py=ps.y||0;
      c.root.position.set(c.x,c.y0+c.py,c.z);c.root.rotation.y=c.yaw;
      for(const [bn,dg] of ps.a||[])c.rot(bn,[1,0,0],dg,1);
      if(ps.stir){const a=t*3.2;c.rot('lowerarm_r',[1,0,0],7*Math.sin(a),1);c.rot('upperarm_r',[0,0,1],5*Math.cos(a),1);c.rot('lowerarm_l',[1,0,0],4*Math.sin(a+1),1)}
      if(ps.cast){const a=8*Math.sin(t*11);c.rot('upperarm_l',[0,0,1],a,1);c.rot('upperarm_r',[0,0,1],-a,1)}
      c.rot('spine_02',[1,0,0],1.2*Math.sin(t*1.75+ph),1);c.rot('pelvis',[0,0,1],.8*Math.sin(t*.45+ph),0);
      // 고개: 말하는 사람은 카메라 쪽, 듣는 사람은 말하는 사람 쪽(사람마다 반응이 조금씩 늦음). 조는 사람은 꾸벅꾸벅
      let target=null;if(sp)target=cam.position.clone();else if(spk&&!cur.who.includes(w)&&t>cur.t+.2+.8*R(i,cur.n))target=hpos(spk);
      let ty=3*Math.sin(t*.41+ph*2.3),tx=2*Math.sin(t*.33+ph*1.7);
      if(ps.zz){ty=0;tx=ps.zz===1?5*Math.sin(t*1.1+ph)+4*Math.max(0,Math.sin(t*.55+ph)):1.5*Math.sin(t*1.2)}
      else if(target){const hp=hpos(w),a=Math.atan2(target.x-hp.x,target.z-hp.z)-c.yaw;let d=Math.atan2(Math.sin(a),Math.cos(a))*180/Math.PI;ty=Math.max(-55,Math.min(55,d));tx=Math.max(-14,Math.min(14,-(target.y-hp.y)/Math.max(.3,Math.hypot(target.x-hp.x,target.z-hp.z))*40))}
      const k=1-Math.exp(-dt*(4.5+4*R(i,99)));c.hy+=(ty-c.hy)*k;c.hx+=(tx-c.hx)*k;c.g+=((sp&&!ps.zz?1:0)-c.g)*(1-Math.exp(-dt*5));
      const nod=c.g*(2.6*Math.sin(t*6.1+ph)+1.4*Math.sin(t*9.7+ph*2));
      c.rot('neck_01',[0,1,0],c.hy*.4,1);c.rot('head',[0,1,0],c.hy*.6,1);c.rot('head',[1,0,0],c.hx+nod,1);
      const gs=c.g*(14+10*Math.sin(t*3.3+ph)),free=!ps.a;
      if(free){
        if(w==='k')c.rot('lowerarm_l',[1,0,0],-gs,1);
        if(w==='s'){c.rot('lowerarm_r',[1,0,0],-gs,1);c.rot('lowerarm_l',[1,0,0],-gs*.4,1)}
        if(w==='p'){const g2=c.g*(18+12*Math.sin(t*4.1+ph));c.rot('lowerarm_r',[1,0,0],-g2,1)}
        if(w==='r'){c.rot('lowerarm_l',[1,0,0],-gs*1.5,1);c.rot('upperarm_l',[1,0,0],-c.g*(10+8*Math.sin(t*2.3)),1)}
        if(w==='d')c.rot('lowerarm_l',[1,0,0],-gs*.35,1)}
      if(w==='b'||w==='d')c.rot('spine_03',[0,1,0],c.g*3*Math.sin(t*1.8),1);
      if(w==='r'||w==='p')c.rot('spine_03',[0,1,0],c.g*4.5*Math.sin(t*2.6),1);
      if(w==='p'&&!ps.zz)c.root.position.y+=.04*c.g*Math.abs(Math.sin(t*8.5));
      if(c.mo){let o=0,rr=0;for(const e of L){if(e.who.includes(w)&&e.op&&t>=e.t&&t<e.t+e.d+.1){const q=Math.round((t-e.t)*60);if(q<e.op.length&&e.op[q]>o){o=e.op[q];rr=e.rd[q]}}}c.mo.set(o*(ps.zz?.6:1),rr)}
      c.root.updateMatrixWorld(true)});
    if(C.p.K.dust)C.p.K.dust.visible=C.p.root.visible;
    r.render(sc,cam);g.drawImage(r.domElement,0,0,W,H);
    const stroke=(txt,x,y,sz,col,lw=8)=>{g.font=`900 ${sz}px KR`;const mw=g.measureText(txt).width;if(mw>W-140){sz=Math.floor(sz*(W-140)/mw);g.font=`900 ${sz}px KR`}g.textAlign='center';g.lineJoin='round';g.lineWidth=lw;g.strokeStyle='rgba(0,0,0,.85)';g.strokeText(txt,x,y);g.fillStyle=col;g.fillText(txt,x,y)};
    // 밥솥 노래: 음표가 밥솥에서 떠오름
    if(sing){const v=new T.Vector3(1.6,1.75,-1.35).project(cam);if(v.z<1){const x0=(v.x+1)/2*W,y0=(1-v.y)/2*H;for(let i=0;i<4;i++){const u2=(t*.6+i/4)%1,x=x0+Math.sin(i*2.1+t*2)*70+(i-1.5)*40,y=y0-u2*260;g.globalAlpha=1-u2;g.fillStyle='#ffe066';g.strokeStyle='#ffe066';g.lineWidth=7;g.beginPath();g.ellipse(x,y,17,12,-.4,0,7);g.fill();g.beginPath();g.moveTo(x+14,y-4);g.lineTo(x+14,y-62);g.lineTo(x+40,y-50);g.stroke()}g.globalAlpha=1}}
    // 제목·장 카드
    const ch=CHAP[cur.chap],lab=`#${cur.chap} ${ch.clock} · ${ch.title}`;
    if(cur.card){const a=sm(cur.t,cur.t+.35,t)*(1-sm(cur.t+cur.d-.4,cur.t+cur.d,t));g.globalAlpha=a;
      if(cur.chap===1){stroke('심야 분식집',W*.36,330,150,'#fff',18);stroke('사장 세리나 · 알바 픽시와 블랙레이 · 밤손님 케이, 베스, 딥다크',W*.36,420,40,'#ffd34a',9);stroke(`#1 ${ch.clock} · ${ch.title}`,W*.36,560,64,'#ff8fc0',12)}
      else{stroke(ch.clock,W*.36,400,110,'#ffd34a',16);stroke(`#${cur.chap} ${ch.title}`,W*.36,520,76,'#fff',13)}g.globalAlpha=1}
    else{g.font='700 30px KR';g.textAlign='left';g.fillStyle='rgba(0,0,0,.5)';const wd=g.measureText(lab).width;g.fillRect(40,40,wd+36,52);g.fillStyle='#fff';g.fillText(lab,58,77)}
    const subs=L.filter(e=>t>=e.t-.05&&t<=e.t+e.d+.35);if(subs.length){const la=subs[subs.length-1];const nm=la.who.length>2?'다 같이':[...la.who].map(w=>NAME[w][0]).join(' · '),col=la.who.length>1?'#ffe066':NAME[la.who][1];g.font='900 34px KR';const nw=g.measureText(nm).width;g.fillStyle=col;g.fillRect(W/2-nw/2-18,H-262,nw+36,48);g.fillStyle='#111';g.textAlign='center';g.fillText(nm,W/2,H-226);
      stroke(la.ko,W/2,H-128,58,'#ffffff',10);stroke(la.en,W/2,H-66,34,'#fff200',7)}   // 한글이 기준(크게 위), 영어는 보조(작게 아래)
    // 예능 자막(몸을 피해 놓음)
    for(const e of L){const cap=e.cap;if(!cap||cur.card)continue;const u2=t-e.t-.15;if(u2<0||u2>e.capEnd)continue;const s=u2<.18?.6+.4*u2/.18*1.15:u2<.3?1.15-(u2-.18)/.12*.15:1;
      const bodies=WS.filter(w=>C[w].root.visible).map(w=>{const a=wp(w,'head');a.y+=.16;a.project(cam);const b2=C[w].K.B.pelvis?wp(w,'pelvis'):C[w].root.position.clone().setY(C[w].hh*.55);b2.project(cam);if(a.z>1)return null;const ax=(a.x+1)/2*W,ay=(1-a.y)/2*H,bx=(b2.x+1)/2*W,by=(1-b2.y)/2*H;const hw=Math.max(60,Math.abs(by-ay)*.42);return [Math.min(ax,bx)-hw,Math.max(ax,bx)+hw,ay-20,by+40]}).filter(Boolean);
      {const a=new T.Vector3(-1.8,2.75,-1.5).project(cam),b2=new T.Vector3(1.8,2.05,-1.5).project(cam);if(a.z<1&&b2.z<1)bodies.push([(a.x+1)/2*W-20,(b2.x+1)/2*W+20,(1-a.y)/2*H-20,(1-b2.y)/2*H+20])}
      g.font='900 84px KR';const cw=Math.min(g.measureText(cap).width,W-140)*1.15/2+20,chh=62;
      const cand=[[W/2,170],[W*.25,170],[W*.75,170],[W*.15,300],[W*.85,300],[W/2,300],[W*.15,470],[W*.85,470],[W/2,560]];let best=cand[0],bd=-1e9;
      for(const [c0x,cy] of cand){const cx=Math.min(Math.max(c0x,cw+30),W-cw-30);let d=1e9;for(const [x0,x1,y0,y1] of bodies){const ex=Math.max(x0-(cx+cw),(cx-cw)-x1),ey=Math.max(y0-(cy+chh),(cy-chh)-y1);d=Math.min(d,ex>0&&ey>0?Math.hypot(ex,ey):Math.max(ex,ey))}if(cy<200&&cx-cw<wdLab+90)d=Math.min(d,-50);if(d>bd+1&&!(bd>=40&&d>=40)){bd=d;best=[cx,cy]}}
      g.save();g.translate(best[0],best[1]);g.rotate(-.04);g.scale(s,s);g.globalAlpha=1-sm(e.capEnd-.3,e.capEnd,u2);stroke(cap,0,0,84,'#ff5fa8',14);g.restore()}
    if(t<.8){g.fillStyle=`rgba(0,0,0,${1-sm(0,.8,t)})`;g.fillRect(0,0,W,H)}
    if(t>tl.end-1.2){g.fillStyle=`rgba(0,0,0,${sm(tl.end-1.2,tl.end,t)})`;g.fillRect(0,0,W,H)}
    return cv.toDataURL('image/jpeg',.9)};
  let wdLab=0;{g.font='700 30px KR';wdLab=Math.max(...CHAP.slice(1).map((c,i)=>g.measureText(`#${i+1} ${c.clock} · ${c.title}`).width))+36}
  // 자동 검사: 그 순간 화면 안에 머리가 들어온 사람, 자막 띠(이름표~영어 자막)에 머리가 가리는 사람
  window.__check=(t)=>{window.__frame(t);const cur=E.filter(e=>e.t<=t+.05).pop()||E[0];const o={n:cur.n,cam:cur.cam,inv:'',sub:'',spk:1};
    for(const w of WS){if(!C[w].root.visible)continue;const a=wp(w,'head');a.project(cam);if(a.z>1)continue;const x=(a.x+1)/2*W,y=(1-a.y)/2*H;if(x>30&&x<W-30&&y>30&&y<H)o.inv+=w;if(x>W*.2&&x<W*.8&&y>H-300&&y<H+60)o.sub+=w}
    if(cur.who&&cur.who.length===1&&!o.inv.includes(cur.who))o.spk=0;if(window.__cdbg){o.dbg=WS.filter(w=>C[w].root.visible).map(w=>{const a=wp(w,'head'),b3=a.clone().project(cam);return w+':'+a.toArray().map(v=>v.toFixed(2)).join(',')+'>'+Math.round((b3.x+1)/2*W)+','+Math.round((1-b3.y)/2*H)+','+b3.z.toFixed(3)}).join(' ')}return o};
  window.__dbg={rn:{tm:r.toneMapping,ex:r.toneMappingExposure,oe:r.outputEncoding,pc:r.physicallyCorrectLights,sh:r.shadowMap.enabled},lights:(()=>{const a=[];sc.traverse(o=>{if(o.isLight)a.push(o.type+':'+o.intensity.toFixed(2)+':'+o.visible+':'+(o.parent===sc?'sc':o.parent.type))});return a})(),mats:[...new Set((()=>{const a=[];C.k.root.traverse(o=>{if(o.material)a.push(o.material.type+(o.material.emissive?':'+o.material.emissive.getHexString():''))});return a})())],merr:window.__merr,mo:Object.fromEntries(WS.map(w=>[w,!!C[w].mo])),E:E.length,L:L.length,bad:E.filter(e=>!CAMS[e.cam]||!LAY[e.L]||Object.values(e.P).some(v=>!PS[v])).map(e=>e.n+':'+e.cam+':'+e.L)};
},[POSE,tl,SCR,W,H]);

if(process.env.DBG){console.log(JSON.stringify(await p.evaluate(()=>window.__dbg)),errs.slice(0,3));await b.close();process.exit(0)}
if(process.env.CDBG){for(const n of process.env.CDBG.split(',').map(Number)){const e=tl.L.find(e=>e.n===n);console.log(JSON.stringify(await p.evaluate(t=>{window.__cdbg=1;return window.__check(t)},e.t+Math.min(e.d*.5,1.2))))}await b.close();process.exit(0)}
if(process.env.CHECK){const LL=tl.L.filter(e=>e.who);const out=[];for(const e of LL){const o=await p.evaluate(t=>window.__check(t),e.t+Math.min(e.d*.5,1.2));out.push(o)}
  console.log('줄',out.length,'| 말하는 사람이 화면 밖:',out.filter(o=>!o.spk).map(o=>o.n+'('+o.cam+')').join(' ')||'없음');
  console.log('머리가 자막 띠에:',out.filter(o=>o.sub).map(o=>o.n+'('+o.cam+':'+o.sub+')').join(' ')||'없음');
  console.log('화면 속 사람 수 분포:',JSON.stringify(out.reduce((a,o)=>{a[o.inv.length]=(a[o.inv.length]||0)+1;return a},{})),'| 0명:',out.filter(o=>!o.inv.length).map(o=>o.n+'('+o.cam+')').join(' '));
  console.log(JSON.stringify(await p.evaluate(()=>window.__dbg.bad)),errs.slice(0,3));await b.close();process.exit(0)}
if(process.env.SHEET){let i=0;for(const e of tl.L.filter(e=>e.who||e.act==='card')){const t=e.t+Math.min(e.d*.55,1.3);await p.evaluate(t=>window.__frame(t),t-.4);await p.evaluate(t=>window.__frame(t),t-.2);const d=await p.evaluate(t=>window.__frame(t),t);fs.writeFileSync(OUT+'_'+String(i++).padStart(3,'0')+'.jpg',Buffer.from(d.split(',')[1],'base64'))}console.log('장',i,errs.slice(0,1));await b.close();process.exit(0)}
if(process.env.STILLS){for(const t of process.env.STILLS.split(',').map(Number)){let d;for(let u=t-1.2;u<=t+1e-6;u+=.1)d=await p.evaluate(t=>window.__frame(t),u);fs.writeFileSync(OUT+'_'+t.toFixed(1)+'.jpg',Buffer.from(d.split(',')[1],'base64'))}console.log(errs.slice(0,3));await b.close();process.exit(0)}
const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate',String(fps),'-c:v','mjpeg','-i','-','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p',OUT]);
const N=Math.round((t1-t0)*fps),st=Date.now();
for(let u=Math.max(0,t0-1.5);u<t0;u+=1/fps)await p.evaluate(t=>window.__frame(t),u);   // 조각 이음매에서 고개·입이 튀지 않게 미리 돌림
for(let i=0;i<N;i++){const t=t0+i/fps;const d=await p.evaluate(t=>window.__frame(t),t);if(!ff.stdin.write(Buffer.from(d.split(',')[1],'base64')))await new Promise(r=>ff.stdin.once('drain',r));
  if(i%300===0)console.log(`${i}/${N} ${((Date.now()-st)/1000/(i+1)).toFixed(2)}s/장`)}
ff.stdin.end();await new Promise(r=>ff.on('close',r));console.log('끝',errs.slice(0,3));await b.close()})();
