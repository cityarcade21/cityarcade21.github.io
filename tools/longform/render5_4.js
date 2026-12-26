// 분식집 10분 4편 "단체 주문 100인분"(2026-12-26): node tools/longform/render5_4.js <timeline.json> <한글글꼴.ttf> <저장.mp4> [시작초] [끝초] [fps]
// render5.js를 넓힌 것: 무대 세 구역(a 가게 카운터 / b 주방 / c 문 앞, 40m씩 떨어뜨려 세움), 자리표 LAYS(줄의 lay), 구도는 사람 이름으로 자동(w·g:·two:·ms:·cu:) + 소품 구도 FIX,
// 팔은 손 목표 자리에서 거꾸로 찾음(ik), 무대 상태(set: 시계·주문판·밥·칼·가루·김밥 더미 …)는 시각의 함수라 조각으로 나눠 찍어도 같다.
// 시험: STILLS=초,초 (접두어_초.jpg), DBG=1
const {chromium}=require('playwright'),fs=require('fs'),{spawn}=require('child_process');
const [TL,FONT,OUT,T0='0',T1='',FPS='30']=process.argv.slice(2);const tl=JSON.parse(fs.readFileSync(TL,'utf8'));const SCR=JSON.parse(fs.readFileSync(__dirname+'/ep_bunsik10_4.json','utf8'));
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
await p.evaluate(async([POSE,tl,SCR,W,H,LUM,STG])=>{const T=THREE,sc=window.__scene,{QS,kayModel,kayInst,kayWalk,reset}=window.__TA,wk=window.__walker;
  const f=new FontFace('KR','url(/__kr.ttf)');await f.load();document.fonts.add(f);
  for(const o of sc.children)if(!o.isLight)o.visible=false;if(wk.P)wk.P.root.traverse(o=>o.visible=false);
  sc.background=new T.Color(0xf6ead6).multiplyScalar(STG);sc.fog=null;
  // ───── 무대 만들기 도구(단위 0.1m) ─────
  const SETX={a:0,b:40,c:-40},SETS={};let G0=null;
  const mkSet=id=>{const g=new T.Group();g.scale.setScalar(.1);g.position.set(SETX[id],0,0);sc.add(g);SETS[id]=g;G0=g;return g};
  const mk=o=>{const m=new T.MeshLambertMaterial(o);m.color.multiplyScalar(STG);return m},MC={},M=(c,o)=>o?mk({color:c,...o}):(MC[c]=MC[c]||mk({color:c})),add=m=>{G0.add(m);return m};
  const B=(w,h,d,c,x,y,z,ry=0)=>{const m=new T.Mesh(new T.BoxGeometry(w,h,d),typeof c==='number'?M(c):c);m.position.set(x,y,z);m.rotation.y=ry;return add(m)};
  const Cy=(r1,r2,h,c,x,y,z,s=16)=>{const m=new T.Mesh(new T.CylinderGeometry(r1,r2,h,s),typeof c==='number'?M(c):c);m.position.set(x,y,z);return add(m)};
  const Sp=(r,c,x,y,z)=>{const m=new T.Mesh(new T.SphereGeometry(r,14,10),typeof c==='number'?M(c):c);m.position.set(x,y,z);return add(m)};
  const Gp=(x=0,y=0,z=0)=>{const g=new T.Group();g.position.set(x,y,z);G0.add(g);return g};
  const into=(g,fn)=>{const k=G0;G0=g;fn();G0=k;return g};
  let sd=7;const rnd=()=>(sd=(sd*16807)%2147483647)/2147483647;
  // 글자를 작은 상자로 쌓음(전부 3D). ry: 세워 둔 방향
  const vt=(txt,cw,ch,fs,col,cx,cy,cz,Wd,dep)=>{const c=document.createElement('canvas');c.width=cw;c.height=ch;const g=c.getContext('2d');g.fillStyle='#fff';g.font='900 '+fs+'px KR';g.textAlign='center';g.textBaseline='middle';txt.split('|').forEach((t,i,a)=>g.fillText(t,cw/2,ch/2+(i-(a.length-1)/2)*fs*1.2));const d=g.getImageData(0,0,cw,ch).data,px=Wd/cw,pts=[];for(let y=0;y<ch;y++)for(let x=0;x<cw;x++)if(d[(y*cw+x)*4+3]>110)pts.push([x,y]);const im=new T.InstancedMesh(new T.BoxGeometry(px*1.02,px*1.02,dep),M(col),pts.length),o=new T.Object3D();pts.forEach(([x,y],i)=>{o.position.set((x-cw/2)*px,-(y-ch/2)*px,dep/2);o.updateMatrix();im.setMatrixAt(i,o.matrix)});im.position.set(cx,cy,cz);return add(im)};
  const inst=(geo,mat,list)=>{const im=new T.InstancedMesh(geo,mat,list.length),o=new T.Object3D();list.forEach((q,i)=>{o.position.set(q[0],q[1],q[2]);o.rotation.set(q[3]||0,q[4]||0,q[5]||0);o.scale.setScalar(q[6]||1);o.updateMatrix();im.setMatrixAt(i,o.matrix)});return add(im)};
  const stool=(x,z,h)=>{Cy(1.8,1.8,.6,0xf29bb5,x,h-.3,z,20);Cy(.25,.35,h-.6,0xcccccc,x,(h-.6)/2,z,8)};
  const floor=(c1,c2,x0,x1,z0,z1)=>{const A=[],Bb=[];for(let i=x0;i<x1;i++)for(let j=z0;j<z1;j++)((i+j)&1?A:Bb).push([i*7+3.5,.15,j*7+3.5]);inst(new T.BoxGeometry(6.9,.3,6.9),M(c1),A);inst(new T.BoxGeometry(6.9,.3,6.9),M(c2),Bb)};
  const lamps=(xs,z)=>{for(const x of xs){Cy(.1,.1,6,0x333333,x,34,z,6);const sh=new T.Mesh(new T.ConeGeometry(2.4,2.2,20,1,true),M(0x2f5d50,{side:T.DoubleSide}));sh.position.set(x,30.2,z);add(sh);Sp(.9,M(0xfff2c0,{emissive:0xffd77a}),x,29.4,z)}};
  const CLK=[];   // 벽시계(바늘이 무대 상태 clock을 따라감)
  const clock=(x,y,z)=>{const g=Gp(x,y,z);into(g,()=>{const fc=Cy(3.4,3.4,.5,0xfffaf0,0,0,0,32);fc.rotation.x=Math.PI/2;const rm=Cy(3.8,3.8,.4,0x7a1a14,0,0,-.1,32);rm.rotation.x=Math.PI/2;for(let i=0;i<12;i++){const a=i/12*Math.PI*2;const m=B(.25,i%3?.6:1,.2,0x333333,Math.sin(a)*2.8,Math.cos(a)*2.8,.3);m.rotation.z=-a}});
    const hh=new T.Group(),mh=new T.Group();g.add(hh,mh);into(hh,()=>B(.42,1.9,.2,0x222222,0,.95,.45));into(mh,()=>B(.26,2.7,.2,0xd23a2a,0,1.35,.6));Cy(.35,.35,.5,0x222222,x,y,z+.5,12).rotation.x=Math.PI/2;CLK.push([hh,mh])};
  // 김밥 한 줄(누운 원기둥, 단면이 보이는 쪽은 +z)
  const rollG=new T.CylinderGeometry(.3,.3,2.2,14),capG=new T.CylinderGeometry(.24,.24,2.24,14),coreG=new T.CylinderGeometry(.1,.1,2.28,8);
  const rolls=(list)=>{const L2=list.map(q=>[q[0],q[1],q[2],Math.PI/2,0,q[3]||0]);return [inst(rollG,M(0x16201a),L2),inst(capG,M(0xf6f2e6),L2),inst(coreG,M(0xf0a23a),L2)]};

  // ═════ 구역 a: 가게 카운터 ═════
  mkSet('a');floor(0x8f8474,0x7a6e5d,-6,6,-3,9);
  B(90,42,1,0xfff3e0,0,21,-16.5);B(1,42,90,0xf6e6cc,-43,21,25);B(1,42,90,0xb5a488,43,21,25);B(90,1,90,0xeee2cc,0,38,25);
  for(let i=-2;i<=8;i++)B(88,.6,.8,0xa57b4f,0,37.3,i*8);B(90,1.6,1.2,0x9a6a40,0,.8,-15.9);B(1.2,1.6,90,0x9a6a40,-42.4,.8,25);B(1.2,1.6,90,0x9a6a40,42.4,.8,25);
  B(34,5.4,1.6,0xd23a2a,0,24,-15.2);B(35,6.2,1,0x7a1a14,0,24,-15.9);vt('떡볶이 · 김밥',600,90,70,0xfff2c8,0,24,-14.4,32,.7);
  B(10,12.5,.8,0x6b4a2a,-24,15,-15.9);B(9,11.5,1,0x2d2d2d,-24,15,-15.6);vt('메뉴|떡볶이 4|김밥 3|어묵 2|라면 4',120,140,19,0xffe9a8,-24,15,-15.1,8.4,.35);
  B(10,12.5,.8,0x6b4a2a,24,15,-15.9);B(9,11.5,1,0x1f6f4a,24,15,-15.6);
  const sgn1=vt('오늘만|영업',100,120,30,0xffffff,24,15,-15.1,8,.45),sgn2=vt('내일도|영업',100,120,30,0xffe14a,24,15,-15.1,8,.45);sgn2.visible=false;
  clock(35.5,24,-15.6);
  B(47,1,5,0xb08a60,-6.5,13,-13.5);for(const x of [-20,-8,4,13])Cy(2,2,3,0x9aa0a8,x,15,-13.5,18);
  B(40,8,5,0xd94a4a,0,4,6);B(41,.6,6,0xc4baa8,0,8.3,6);
  const tteok=Gp();into(tteok,()=>{Cy(4,4,.8,0x333333,-8,9.0,6.5,28);Cy(3.6,3.6,.4,0xd0331d,-8,9.5,6.5,28);for(let i=0;i<18;i++){const m=Cy(.22,.22,1.4,0xf06a3a,-8+(rnd()-.5)*5,9.8,6.5+(rnd()-.5)*5,8);m.rotation.z=Math.PI/2;m.rotation.y=rnd()*3}
    rolls([0,1,2,3].map(i=>[8+i*.75,8.9,6.6]));for(let i=0;i<4;i++){Cy(.08,.08,5,0xd9b98a,2+i*1.3,11,7.5,6);for(let k=0;k<3;k++){const fc=B(1,.9,.25,0xe8c47a,2+i*1.3,9.6+k*1.1,7.5);fc.rotation.z=.3*(k-1)}}});
  // 전화기(카운터 오른쪽 끝)
  const phone=Gp(18.2,8.6,6);into(phone,()=>{B(2.6,.9,2,0xc81e1e,0,.45,0);B(2.2,.5,1.6,0xa01515,0,1.0,0);Cy(.6,.6,.2,0xf4efe6,0,1.3,.2,14)});
  const hset=Gp(18.2,10.1,6);into(hset,()=>{B(2.3,.36,.45,0xc81e1e,0,0,0);B(.6,.55,.6,0xc81e1e,-.95,-.25,0);B(.6,.55,.6,0xc81e1e,.95,-.25,0)});
  const hsetH=Gp(0,0,0);into(hsetH,()=>{B(.34,2.0,.42,0xc81e1e,.2,0,0);B(.5,.55,.55,0xc81e1e,-.05,.8,0);B(.5,.55,.55,0xc81e1e,-.05,-.8,0)});hsetH.visible=false;
  // 주문판(카운터 왼쪽 끝)
  const board=Gp(-18.5,8.6,6.6);into(board,()=>{B(10.5,7,.6,0x6b4a2a,0,4.6,0);B(9.7,6.2,.6,0x1f4f3a,0,4.6,.15);B(.5,1.4,.5,0x6b4a2a,-4,.6,0);B(.5,1.4,.5,0x6b4a2a,4,.6,0);vt('김밥 100줄|5시까지',160,100,34,0xfff2c8,0,4.6,.5,9.4,.3)});board.visible=false;
  // 쌓인 김밥(5장·6장): 100줄 자리
  const PILE=[];for(const [cx,rows] of [[-11,7],[-3.5,7],[4,7],[11,6]])for(let r=0;r<rows;r++)for(let i=0;i<rows-r;i++)PILE.push([cx+(i-(rows-r-1)/2)*.62,8.9+r*.54,6.3]);PILE.length=100;
  const pile=Gp();let pileM;into(pile,()=>{pileM=rolls(PILE)});for(const x of [-11,-3.5,4,11])into(pile,()=>B(6.4,.3,3,0xe9e2d2,x,8.72,6.3));pile.visible=false;
  for(const x of [-15,-5,5,15])stool(x,12.5,6.5);
  lamps([-14,0,14],2);
  for(const x of [-32,32]){Cy(4,4,.5,0xf4efe6,x,7.5,20,24);Cy(.4,.6,7.5,0x555566,x,3.75,20,8)}
  B(3,.3,4,0xfaf6ea,-32,7.9,20,.3);B(.3,.3,2.4,0x3355aa,-30.2,7.95,20.4,.9);   // 사장 장부·펜

  // ═════ 구역 b: 주방 ═════
  mkSet('b');floor(0x858e92,0x707b80,-6,6,-3,7);
  B(90,42,1,0xf7fbfc,0,21,-16.5);B(90,14,.4,0x9fd0dc,0,7,-15.9);for(let i=-8;i<=8;i++)B(.25,14,.5,0xf7fbfc,i*5,7,-15.8);for(const y of [3.5,7,10.5,14])B(90,.25,.5,0xf7fbfc,0,y,-15.8);
  B(1,42,70,0xeaf3f5,-43,21,15);B(1,42,70,0xa3b0b4,43,21,15);B(90,1,70,0xe6eef0,0,38,15);
  B(64,8.5,6,0xb9c2c8,4,4.25,-12.8);B(65,.5,6.6,0xdfe5e8,4,8.75,-12.8);   // 뒤 조리대
  B(20,3,7,0xaab3ba,20,31,-12.5);B(16,6,5,0xc8d0d6,20,34,-13);   // 후드
  for(const x of [4,12])Cy(2.6,2.6,3.2,0x8b9299,x,10.6,-12.8,20);Cy(2.2,2.2,.3,0x5c2a1c,4,12.3,-12.8,20);
  B(9,20,8,0xd7dde2,34,10,-11.5);B(.4,6,.6,0x8b9299,30.2,13,-7.4);   // 냉장고
  B(17,.8,3.5,0xb08a60,-33,27,-14.5);for(const [x,c] of [[-39.5,0xd94a4a],[-36,0xf0c040],[-32.5,0x4a9a5a],[-29,0xf4efe6],[-26,0x3a6ad0]])Cy(1.3,1.3,3,c,x,28.9,-14.5,14);
  // 역할판(흰 판) + 완성 수 판
  B(17,13,.6,0x8a9299,-13,19,-15.9);B(16,12,.6,0xffffff,-13,19,-15.7);vt('밥|속 재료|말기|썰기|포장',150,150,22,0x2a3a5a,-15,19.4,-15.4,11.5,.3);
  const taste=vt('맛보기',110,36,26,0xe0302a,-8.6,15.2,-15.4,6.6,.35);taste.rotation.z=.14;taste.visible=false;
  B(11,9,.6,0x6b4a2a,22,22,-15.9);B(10,8,.6,0x1f4f3a,22,22,-15.7);vt('완성',80,34,26,0xfff2c8,22,24.3,-15.4,5.4,.3);
  const TLY={};for(const n of [0,1,7,12])(TLY[n]=vt(n+'줄',100,50,40,0xffe14a,22,20.6,-15.4,7,.35)).visible=false;
  clock(-1,31,-15.6);lamps([-14,14],6);
  // 조리 탁자(두 쪽, 칼에 썰리면 가운데가 내려앉음)
  const tbl=[-1,1].map(s=>{const g=Gp(s*16,9.7,7.5);into(g,()=>{B(16,.6,9,0xcfd6da,-s*8,0,0);for(const lx of [1,15])for(const lz of [-3.6,3.6])B(.8,9.4,.8,0x8b9299,-s*lx,-5,lz);
      if(s<0){B(3.4,.15,3.4,0x16201a,11,.4,-1);B(3.8,.2,3.8,0x3c6a3a,6,.4,1.4);Cy(1.8,1.4,1.2,0xf4efe6,3.4,.9,-2,16);Sp(1.5,0xfbfbf5,3.4,1.5,-2).scale.y=.5}
      else{for(const [x,c] of [[-13.5,0xf08a2a],[-11,0x3f9a4a],[-8.5,0xf6d84a],[-6,0xf2a0a8]])Cy(1.1,.9,.9,c,x,.75,-2.6,14)}});return g});
  const cb=[-1,1].map(s=>{const g=Gp(11.5+s*1.3,10.25,7.6);into(g,()=>B(2.6,.4,3.6,0xc99a5a,0,0,0));return g});   // 도마 두 쪽
  const done=Gp(0,10.05,9.6);   // 다 만 김밥(완성 수만큼 보임)
  let doneM;into(done,()=>{doneM=rolls([...Array(12)].map((_,i)=>[-2.2+(i%6)*.66+(i>5?.33:0),.3+(i>5?.54:0),0]))});
  const oni=Gp(11.5,10.45,7.9);into(oni,()=>{const m=new T.Mesh(new T.CylinderGeometry(1.7,1.7,1.1,3),M(0xfbfbf5));m.rotation.x=-Math.PI/2;m.position.y=.95;add(m);B(1.3,.9,1.2,0x16201a,0,.5,0)});oni.visible=false;
  const boxes=Gp(14.6,10.0,8.2);into(boxes,()=>{for(let i=0;i<3;i++)B(3.6,1.4,4.2,i&1?0xc98f55:0xb87d45,rnd()*.4,.7+i*1.45,rnd()*.4)});
  const ribbon=Gp(14.8,14.35,8.3);into(ribbon,()=>{B(3.8,.3,.6,0xff6aa8,0,0,0);B(.6,.3,4.4,0xff6aa8,0,0,0);Sp(.55,0xff6aa8,-.5,.5,0);Sp(.55,0xff6aa8,.5,.5,0)});ribbon.visible=false;
  const crate=B(5,2.5,5,0xc99a5a,0,1.25,0);
  // 밥솥과 불어나는 밥
  B(8,6.5,8,0xb9c2c8,-29,3.25,3);Cy(3,3,4,0xf4f4f0,-29,8.5,3,22);Cy(3.1,3.1,.5,0xd94a4a,-29,10.7,3,22);
  const RICE=[];{const P=[[-29,11.2,3,2.6],[-27.5,9,5.5,2.4],[-26.5,5,7.5,2.6],[-25,1.2,10,3]];for(let i=0;i<26;i++)P.push([-23+i*1.75,1+rnd()*.5,13.8+Math.sin(i*.8)*1.2+rnd()-Math.max(0,i-20)*.7,2.3+rnd()*1.2]);P.forEach((q,i)=>{const m=Sp(1,0xfbfbf5,q[0],q[1],q[2]);m.scale.set(0,0,0);RICE.push([m,q[3],i/P.length])})}
  // 떠다니는 김밥·백 줄 길이 김밥
  const flo=Gp();const FLO=[...Array(12)].map((_,i)=>{const g=new T.Group();flo.add(g);into(g,()=>{rolls([[0,0,0]]);for(let k=0;k<3;k++)Sp(.16,M(0xffe14a,{emissive:0xffc800}),(rnd()-.5)*2.4,-.6-rnd()*1.2,(rnd()-.5)*2)});g.scale.setScalar(1.7);g.userData={x:-15+i*2.7+rnd()*1.5,y:11+rnd()*6,z:8+rnd()*7,p:rnd()*6};return g});flo.visible=false;
  const giant=Gp(-13,10.95,4.6);into(giant,()=>{const m=Cy(.95,.95,70,0x16201a,35,0,0,20);m.rotation.z=Math.PI/2;const c2=Cy(.8,.8,.4,0xf6f2e6,-.1,0,0,20);c2.rotation.z=Math.PI/2;const c3=Cy(.35,.35,.5,0xf0a23a,-.15,0,0,12);c3.rotation.z=Math.PI/2});giant.visible=false;

  // ═════ 구역 c: 문 앞 ═════
  mkSet('c');floor(0x8f8474,0x7a6c5a,-6,6,-3,7);
  const glass=M(0xbfe6f5,{transparent:true,opacity:.28});
  B(90,9,1,0xb8563c,0,4.5,-16.5);B(90,13,1,0xfff3e0,0,35.5,-16.5);   // 아래 벽돌 띠·위 벽
  for(const [x0,x1] of [[-43,-19],[-5,43]]){B(x1-x0,20,.3,glass,(x0+x1)/2,19,-16.5);for(let x=x0;x<=x1;x+=x0<0?8:9.6)B(.9,20,1.2,0x7a4a2a,x,19,-16.5)}
  B(.9,29,1.4,0x7a4a2a,-19,14.5,-16.5);B(.9,29,1.4,0x7a4a2a,-5,14.5,-16.5);B(14.9,1,1.4,0x7a4a2a,-12,23.5,-16.5);B(13,22.5,.4,glass,-12,11.7,-16.5);B(13,1,1.4,0x7a4a2a,-12,.5,-16.5);B(.5,6,.5,0xd0d4d8,-7.2,11,-15.9);
  B(14.9,5,1,0xd23a2a,-12,26.5,-16.4);vt('어서오세요',200,50,36,0xfff2c8,-12,26.5,-15.8,12.5,.4);
  B(5.6,3.2,.4,0xfff3e0,-12,16,-15.9);vt('영업중',90,36,26,0xd23a2a,-12,16,-15.7,5,.3);
  B(1,42,70,0xf6e6cc,-43,21,15);B(1,42,70,0xb5a488,43,21,15);B(90,1,70,0xeee2cc,0,38,15);for(let i=-2;i<=6;i++)B(88,.6,.8,0xa57b4f,0,37.3,i*8);
  clock(-28,31,-15.7);lamps([-14,8],4);
  // 바깥 거리
  B(400,1,60,0xb9b4aa,0,-.6,-48);B(400,1,26,0x55585c,0,-.5,-52);for(let i=-6;i<=6;i++)B(6,.2,.8,0xf4efe6,i*14,-.05,-52);
  [[-70,0xf2c6a0,34],[-44,0xa8cfe0,46],[-18,0xf7e2a0,30],[8,0xe6a8a0,42],[34,0xb8d8b0,36],[62,0xd8c0e8,48]].forEach(([x,c,h],k)=>{B(24,h,10,c,x,h/2,-78);for(let i=0;i<4;i++)for(let j=0;j<Math.floor(h/9);j++)B(3,4,.4,0x6f8fa8,x-7.5+i*5,7+j*9,-72.9)});
  const sky=new T.Mesh(new T.PlaneGeometry(600,200),new T.MeshBasicMaterial({color:new T.Color(0xbfe3ff).multiplyScalar(STG)}));sky.position.set(0,60,-100);add(sky);
  for(const x of [-30,14]){Cy(.9,1.1,12,0x7a5a3a,x,6,-30,8);Sp(6,0x5aa85a,x,15,-30);Sp(4.5,0x6abf6a,x+3,18,-29)}
  Cy(2.2,1.7,4,0xb8563c,-36,2,-11,14);for(const [x,y,z,r] of [[-36,6.5,-11,3],[-37.5,9,-10.5,2.4],[-34.8,9.4,-11.4,2.4],[-36,11.5,-11,2]])Sp(r,0x4a9a5a,x,y,z);   // 화분
  for(const [x,z] of [[30,2],[33,16]]){Cy(4,4,.5,0xf4efe6,x,7.5,z,24);Cy(.4,.6,7.5,0x555566,x,3.75,z,8);stool(x-6,z+1,4.6);stool(x+5.5,z-2,4.6)}
  B(13,.25,7,0xc8402a,-12,.42,-10);   // 발판
  // 배달 상자 더미(6장)
  const dbox=Gp(9,0,-11.8);into(dbox,()=>{for(let c=0;c<4;c++)for(let i=0;i<9-(c&1)*2;i++){B(4.6,1.5,4.2,i&1?0xf4ead0:0xfaf2dc,c*5-7.5+rnd()*.3,.95+i*1.55,rnd()*.4);B(4.7,.5,4.3,0xd23a2a,c*5-7.5,.95+i*1.55,0);const st=Cy(.6,.6,.1,0xffd23a,c*5-7.5+1.2,.95+i*1.55,2.2,5);st.rotation.x=Math.PI/2}});dbox.visible=false;

  const amb=new T.AmbientLight(0xffffff,.05),dl=new T.DirectionalLight(0xfff2dc,.25);dl.position.set(-6,10,8);sc.add(amb,dl,dl.target);sc.traverse(o=>{if(o.isLight)o.intensity*=LUM});   // 밝기: 사용자 지적 '눈부시다' → D판에서 고른 A(LUM 빛 .8, STG 무대 색 .85)


  // ───── 인물 ─────
  const WS=['k','s','r','p','b','d'];
  const CH={k:'kay',s:'ember',b:'bess',p:'pixie',r:'blackred',d:'deepdark'},FIT={k:'tee',s:'coat',b:'dress'};
  // 자리표: 이름 첫 글자가 구역. [x,z,몸 방향 도(0=카메라 쪽 +z),팔,발판 높이]
  const LAYS={
    a1:{d:[-1.95,1.6,56,'cross'],k:[-.2,0,6,'table'],b:[2.45,1.3,-64]},
    a2:{b:[2.62,.62,-80,'L.phone'],k:[.75,-.02,42,'L.hip'],d:[1.6,-.8,34,'cross']},
    a2b:{b:[2.62,.62,-80],k:[.75,-.02,42,'L.hip'],d:[1.6,-.8,34,'cross']},
    a3:{k:[0,-.05,0,'table'],d:[-1.2,-.9,20,'cross'],r:[1.3,-.85,-24,'L.hip'],s:[-2.35,1.45,60,'cross'],b:[2.5,.55,-74],p:[-1.6,.95,36]},
    a5:{b:[2.62,.62,-80,'L.phone'],k:[1.6,-.05,46,'L.hip'],d:[.75,-.8,36,'cross'],r:[.02,-.15,40,'L.hip'],p:[-.72,-.6,44],s:[-1.45,0,52,'cross']},
    a5b:{b:[2.62,.62,-80],k:[1.6,-.05,46,'L.hip'],d:[.75,-.8,36,'cross'],r:[.02,-.15,40,'L.hip'],p:[-.72,-.6,44],s:[-1.45,0,52,'cross']},
    c1:{r:[-1.1,-.55,40],k:[.9,.55,-58,'L.hip'],d:[1.95,-.35,-48,'cross'],b:[1.8,1.5,-76]},
    c2:{r:[-2.0,.25,56,'L.hip'],s:[-.95,-.7,36,'cross'],k:[.9,.55,-58,'L.hip'],d:[1.95,-.35,-48,'cross'],b:[1.8,1.5,-76]},
    c3:{r:[-2.0,.25,56,'L.hip'],s:[-.95,-.7,36,'cross'],p:[-.5,.6,46],k:[.9,.55,-58,'L.hip'],d:[1.95,-.35,-48,'cross'],b:[1.8,1.5,-76]},
    c3h:{r:[-1.9,.3,56,'L.hip'],s:[-.95,-.7,36,'cross'],p:[-2.5,-.3,64],k:[.65,-.3,-50,'L.hip'],d:[1.65,.35,-62,'cross'],b:[1.8,1.5,-76]},
    c4:{k:[.3,1.3,0,'L.hip'],r:[-1.4,-.55,34],p:[-.48,1.6,24],s:[1.2,-.6,-24,'cross'],b:[1.85,.55,-56],d:[-1.95,.45,60,'cross']},
    b0:{d:[-2.6,-.45,52,'cross'],k:[-.2,-1.0,-8,'R.board'],r:[.75,-.25,-24,'L.hip'],s:[1.75,-.7,-36,'cross'],p:[2.5,-.2,-44],b:[2.75,.9,-76]},
    b1:{s:[-1.9,.6,58,'cross'],p:[-1.1,-.2,6,'table',.25],k:[0,-.18,0,'table'],r:[1.15,-.3,-14,'table'],b:[2.2,.75,-64],d:[.58,-1.1,-4,'cross']},
    b2:{r:[.35,-.2,0,'table'],k:[-.95,-.25,14,'table'],s:[-2.1,.5,56,'cross'],p:[1.0,-.3,-14,'table',.25],b:[2.45,.85,-68],d:[-.3,-1.1,6,'cross']}};
  const TABH={a:.86,b:1.0,c:.87};
  // 소품 구도(구역 안 좌표): [카메라, 보는 곳, 화각]
  const FIX={a:{phone:[[1.05,1.3,2.2],[1.82,.96,.6],30],board:[[-1.5,1.4,2.9],[-1.85,1.22,.66],30],pile:[[0,1.55,3.3],[0,1.02,.6],36],sign:[[3.0,1.7,.25],[2.42,1.52,-1.6],36]},
    b:{'two:pd':[[.3,1.6,3.5],[.45,1.4,-.4],40],roles:[[-.9,1.75,1.9],[-1.3,1.85,-1.6],36],rice:[[-.5,1.3,3.9],[-2.2,.8,.6],42],oni:[[.95,1.5,2.5],[1.12,1.14,.79],24],table:[[.5,1.75,4.4],[.5,1.1,.6],40],clock:[[-.1,2.05,1.5],[-.1,3.1,-1.56],30],giant:[[.9,1.6,4.6],[.5,1.1,.9],42]},c:{}};
  const C={};const wposv=(o)=>{const v=new T.Vector3();o.getWorldPosition(v);return v};
  for(const w of WS){QS.set('char',CH[w]);if(FIT[w])QS.set('fit',FIT[w]);else QS.delete('fit');reset();const _r=Math.random;Math.random=()=>0;const Mo=await kayModel();Math.random=_r;
    const {root,K}=kayInst(Mo);root.position.set(0,.03,0);sc.add(root);kayWalk(K,0,0);
    const c=C[w]={w,root,K,base:null,hy:0,hx:0,g:0,y0:.03,hh:0,yaw:0,ph:WS.indexOf(w)*1.37,lay:''};
    c.rot=(bn,ax,dg,wd)=>{const bo=K.B[bn];if(!bo)return;const R=new T.Quaternion().setFromAxisAngle(new T.Vector3(...ax),dg*Math.PI/180);if(wd){const Pw=new T.Quaternion(),Gw=new T.Quaternion();bo.parent.getWorldQuaternion(Pw);K.g2.getWorldQuaternion(Gw);const Rw=Gw.clone().multiply(R).multiply(Gw.clone().invert());bo.quaternion.premultiply(Pw.clone().invert().multiply(Rw).multiply(Pw))}else bo.quaternion.premultiply(R)};
    root.updateMatrixWorld(true);for(const [bn,ax,dg,wd] of (POSE[CH[w]]||[])){c.rot(bn,ax,dg,wd);root.updateMatrixWorld(true)}
    root.updateMatrixWorld(true);c.hh=wposv(K.B.head).y;c.peY=K.B.pelvis?wposv(K.B.pelvis).y:c.hh*.58;c.shY=K.B.upperarm_l?wposv(K.B.upperarm_l).y:c.hh*.9;c.lsg=K.B.upperarm_l&&wposv(K.B.upperarm_l).x<0?-1:1;
    c.base=Object.fromEntries(Object.entries(K.B).map(([n,bo])=>[n,bo.quaternion.clone()]));
    const bodyN=Mo.meshes.find(m=>m.name==='body').pos.length;let bg=null;root.traverse(o=>{if(o.isSkinnedMesh&&o.geometry.attributes.position.count===bodyN)bg=o.geometry});
    if(bg){try{c.mo=Mouth.setup(Mo,bg,K.B.head,{id:CH[w]})}catch(e){(window.__merr=window.__merr||[]).push(w+':'+e.message)}}
  }
  window.requestAnimationFrame=()=>0;
  const r=window.__R;r.setSize(W,H,false);const cam=new T.PerspectiveCamera(42,W/H,.05,400);
  const cv=document.createElement('canvas');cv.width=W;cv.height=H;const g=cv.getContext('2d');
  // ───── 대본 줄 정리: lay·cam·set은 바뀔 때까지 이어짐. 장 제목 자리에 말 없는 줄을 하나 넣어 그 장 첫 구도로 넘어감 ─────
  const SM={};for(const x of SCR)if(x.n)SM[x.n]=x;
  const L=[];let lay='a1',camS='w';const ST=[];   // ST: 무대 상태 변화 [시각,키,값]
  const raw=tl.L.map(e=>e.n?Object.assign({},SM[e.n],e):e);
  raw.forEach((e,i)=>{if(e.sec){const nx=raw[i+1]||{};L.push({who:'',t:e.t,d:.1,lay:nx.lay,cam:nx.cam,set:nx.set,secStart:e.sec,title:e.title});return}L.push(e)});
  const SECS=tl.L.filter(e=>e.sec);
  L.forEach((e,i)=>{if(e.lay)lay=e.lay;if(e.cam)camS=e.cam;e.lay=lay;e.cam=camS;if(e.secStart)e.shot=e.t;else if(e.shot===undefined)e.shot=e.t;for(const k in e.set||{})ST.push([e.t,k,e.set[k]])});
  for(const e of L)if(e.F){const q=Mouth.track(e.F,60,.8);e.op=q.open;e.rd=q.round}
  const stv=(k,t,def)=>{let v=def,pv=def,tt=-99;for(const s of ST){if(s[0]>t+.02)break;if(s[1]===k){pv=v;v=s[2];tt=s[0]}}return [v,pv,t-tt]};   // [지금 값, 앞 값, 바뀐 지 몇 초]
  const NAME={k:['케이','#3ad6a8'],s:['세리나','#ff4a4a'],b:['베스','#ff8ad8'],p:['픽시','#bfeaff'],r:['블랙레이','#ff7a3a'],d:['딥다크','#b98aff']};
  const sm=(a,b,x)=>{x=Math.min(1,Math.max(0,(x-a)/(b-a)));return x*x*(3-2*x)},cl=(v,a,b)=>Math.max(a,Math.min(b,v));
  const R=(a,b)=>{const v=Math.sin(a*12.9898+b*78.233)*43758.5453;return v-Math.floor(v)};
  // ───── 자리 놓기 ─────
  const loc=(c,x,y,z)=>{const s=Math.sin(c.yaw),co=Math.cos(c.yaw);return new T.Vector3(c.root.position.x+x*co+z*s,c.root.position.y-.03+y,c.root.position.z-x*s+z*co)};   // 인물 기준(왼쪽 +x, 위, 앞 +z) → 세계. y는 발바닥에서
  const place=(name)=>{const Ly=LAYS[name],ox=SETX[name[0]];for(const w of WS){const c=C[w],q=Ly[w];c.root.visible=!!q;if(!q)continue;c.y0=.03+(q[4]||0);c.root.position.set(ox+q[0],c.y0,q[1]);c.yaw=q[2]*Math.PI/180;c.root.rotation.y=c.yaw;c.arm=q[3]||'';c.hy=0;c.hx=0;
      for(const n in c.base)c.K.B[n].quaternion.copy(c.base[n]);c.root.updateMatrixWorld(true);c.hp0=wposv(c.K.B.head);c.pe0=c.K.B.pelvis?wposv(c.K.B.pelvis):c.hp0.clone().setY(c.hp0.y*.58)}
    for(const id in SETS)SETS[id].visible=id===name[0];const pq=Ly.p;crate.visible=!!(pq&&pq[4]);if(pq&&pq[4])crate.position.set(pq[0]*10,1.25,pq[1]*10)};
  // ───── 팔: 손목 목표에서 거꾸로(두 뼈) ─────
  const aim=(bo,from,to)=>{const p0=wposv(bo),d0=from.clone().sub(p0).normalize(),d1=to.clone().sub(p0).normalize(),Rw=new T.Quaternion().setFromUnitVectors(d0,d1),Pw=new T.Quaternion();bo.parent.getWorldQuaternion(Pw);bo.quaternion.premultiply(Pw.clone().invert().multiply(Rw).multiply(Pw));bo.updateWorldMatrix(false,true)};
  const ik=(c,s,tw,pole)=>{const U=c.K.B['upperarm_'+s],Lo=c.K.B['lowerarm_'+s],Hd=c.K.B['hand_'+s];if(!U||!Lo||!Hd)return;U.updateWorldMatrix(true,true);
    const S=wposv(U),E=wposv(Lo),Hp=wposv(Hd),a=S.distanceTo(E),b2=E.distanceTo(Hp),v=tw.clone().sub(S),cL=cl(v.length(),Math.abs(a-b2)+.01,a+b2-.004),dir=v.normalize();
    const cosA=cl((a*a+cL*cL-b2*b2)/(2*a*cL),-1,1),sinA=Math.sqrt(1-cosA*cosA);let pp=pole.clone().sub(dir.clone().multiplyScalar(pole.dot(dir)));if(pp.lengthSq()<1e-6)pp.set(0,-1,0);pp.normalize();
    const E2=S.clone().add(dir.clone().multiplyScalar(a*cosA)).add(pp.multiplyScalar(a*sinA)),T2=S.clone().add(dir.multiplyScalar(cL));
    aim(U,E,E2);aim(Lo,wposv(Hd),T2)};
  // 팔 자세: 인물 기준 [손목 자리],[팔꿈치 쪽]. 한쪽용은 왼팔 기준으로 적고 오른팔이면 x를 뒤집음
  const PRE={
    table:(c,t,h)=>{const y=h+.1,a=.035*Math.sin(t*5.5+c.ph);return {l:[[.15,y+.012*Math.sin(t*11+c.ph),.37+a],[.7,-.5,-.5]],r:[[-.15,y,.37-a],[-.7,-.5,-.5]]}},
    cross:c=>({l:[[-.11,c.shY-.27,.17],[.8,-.6,.1]],r:[[.13,c.shY-.31,.14],[-.8,-.6,.1]]}),
    carry:c=>({l:[[.17,c.shY-.33,.3],[.6,-.7,-.3]],r:[[-.17,c.shY-.33,.3],[-.6,-.7,-.3]]}),
    hip:c=>[[.2,c.peY+.05,-.03],[1,0,-.8]],
    phone:c=>[[.15,c.hh-.08,.08],[.3,-1,.3]],
    board:c=>[[.62,c.shY+.12,-.3],[0,-1,-.2]],
    up:(c,t)=>[[.3,c.shY+.26+.03*Math.sin(t*9),.24],[.8,-.8,-.1]],
    mouth:c=>[[.05,c.hh-.17,.19],[.8,-1,.1]],
    count:(c,t,h,u)=>[[.3-.6*((u*.55)%1),h+.34+.03*Math.abs(Math.sin(u*7)),.5],[.5,-1,-.2]]};
  const arms=(c,t,h,u,extra)=>{const done={};const one=(side,nm)=>{const fn=PRE[nm];if(!fn)return;const q=fn(c,t,h,u);const sg=side==='l'?1:-1;const bs=c.lsg>0?side:(side==='l'?'r':'l');ik(c,bs,loc(c,q[0][0]*sg,q[0][1],q[0][2]),loc(c,q[1][0]*sg,q[1][1],q[1][2]).sub(loc(c,0,0,0)));done[side]=1};
    for(const sp of [c.arm,extra].filter(Boolean).join(',').split(',')){if(!sp)continue;if(sp[1]==='.')one(sp[0].toLowerCase(),sp.slice(2));else{const q=PRE[sp](c,t,h,u);for(const side of ['l','r']){const bs=c.lsg>0?side:(side==='l'?'r':'l');ik(c,bs,loc(c,...q[side][0]),loc(c,...q[side][1]).sub(loc(c,0,0,0)));done[side]=1}}}return done};
  // ───── 구도 ─────
  const CAMC={};
  const camFor=(spec,name)=>{const key=name+'|'+spec;if(CAMC[key])return CAMC[key];const ox=SETX[name[0]],fx=FIX[name[0]][spec];if(fx)return CAMC[key]={p:[fx[0][0]+ox,fx[0][1],fx[0][2]],l:[fx[1][0]+ox,fx[1][1],fx[1][2]],f:fx[2]};
    let [kind,rest]=spec.includes(':')?spec.split(':'):['w',''];let az=null;if(rest.includes('@')){const q=rest.split('@');rest=q[0];az=+q[1]}
    let who=(kind==='w'?WS:rest.split('')).filter(w=>LAYS[name][w]);if(!who.length)who=WS.filter(w=>LAYS[name][w]);
    const fv=kind==='cu'?30:kind==='ms'?32:kind==='two'?34:40,hw=kind==='cu'?.17:.26;let top=-9,bot=9,ys=0;const hs=[];
    for(const w of who){const c=C[w],h=c.hp0;top=Math.max(top,h.y+.25);bot=Math.min(bot,kind==='cu'?h.y-.3:kind==='ms'?c.pe0.y+.08:kind==='two'?c.pe0.y-.02:c.pe0.y-.42);ys+=LAYS[name][w][2];hs.push(h)}
    const azo=az||0;az=(who.length===1?cl(ys*.5,-40,40):who.length===2?cl(ys/2*.4,-28,28):0)+azo;const az0=az,oth=WS.filter(w=>LAYS[name][w]&&!who.includes(w));let res=null;
    for(const off of kind==='w'?[0]:[0,-15,15,-30,30,-45,45,-60,60]){az=(az0+off)*Math.PI/180;
    const dx=Math.sin(az),dz=Math.cos(az),rx=dz,rz=-dx;let a0=1e9,a1=-1e9,f0=1e9,f1=-1e9;for(const h of hs){const a=h.x*rx+h.z*rz,f2=h.x*dx+h.z*dz;a0=Math.min(a0,a);a1=Math.max(a1,a);f0=Math.min(f0,f2);f1=Math.max(f1,f2)}
    const ca=(a0+a1)/2,cf=(f0+f1)/2,hxx=(a1-a0)/2+hw,tv=Math.tan(fv*Math.PI/360),d=Math.max((top-bot)/(1.12*tv),hxx/(.8*16/9*tv),1.0)+(f1-cf),Hh=(d-(f1-cf))*tv,cy=(top+bot)/2-.2*Hh;
    const lx=ca*rx+cf*dx,lz=ca*rz+cf*dz;const cand={p:[lx+dx*d,cy,lz+dz*d],l:[lx,cy,lz],f:fv};if(!res)res=cand;
      let blocked=false;for(const w of oth){const h=C[w].hp0,a=h.x*rx+h.z*rz-ca,f2=h.x*dx+h.z*dz;if(f2>f1+.12&&f2<cf+d-.2&&Math.abs(a)<(hxx+.18)*(1-(f2-cf)/d)+.1&&h.y+.25>bot)blocked=true}
      if(!blocked){res=cand;break}}
    return CAMC[key]=res};
  let last=-1,curLay='';
  window.__frame=(t)=>{const dt=last<0?1/30:Math.min(.1,Math.max(0,t-last));last=t;
    const cur=L.filter(e=>e.t<=t+.05).pop()||L[0];if(cur.lay!==curLay){place(cur.lay);curLay=cur.lay}
    const Ly=LAYS[cur.lay],zone=cur.lay[0],ox=SETX[zone],th=TABH[zone];
    const speaking=w=>L.some(e=>e.who&&e.who.includes(w)&&t>=e.t&&t<=e.t+e.d);
    try{kayWalk(C.p.K,dt,0)}catch(e){}
    // 무대 상태
    {const [ck]=stv('clock',t,'2:00'),[hh,mm]=ck.split(':').map(Number),run=(t-cur.shot)*.0006;for(const [hg,mg] of CLK){mg.rotation.z=-(mm/60+run)*Math.PI*2;hg.rotation.z=-((hh%12)+mm/60)/12*Math.PI*2}
      const [rg]=stv('ring',t,0);phone.rotation.z=rg?.07*Math.sin(t*55):0;phone.position.y=8.6+(rg?.12*Math.abs(Math.sin(t*40)):0);
      board.visible=!!stv('board',t,0)[0];
      const [pl]=stv('pile',t,0);pile.visible=pl>0;tteok.visible=!pl;for(const m of pileM)m.count=pl||1;
      const [s2,,s2t]=stv('sign2',t,0);const fl=s2?sm(.5,1.3,s2t):0;sgn1.visible=fl<.5;sgn2.visible=fl>=.5;const sx=Math.abs(Math.cos(fl*Math.PI));sgn1.scale.x=sgn2.scale.x=Math.max(.02,sx);
      taste.visible=!!stv('taste',t,0)[0];const [ty]=stv('tally',t,0);for(const n in TLY)TLY[n].visible=+n===ty;for(const m of doneM)m.count=Math.max(1,Math.min(12,ty));done.visible=ty>0;
      const [rv,rp,rt]=stv('rice',t,0),lv=(rp+(rv-rp)*sm(0,1.7,rt))/2;for(const [m,sz,th2] of RICE){const k=sm(th2*.95,th2*.95+.12,lv)*sz*(1+.05*Math.sin(t*3+th2*40));m.scale.set(k,k*.55,k)}
      oni.visible=!!stv('oni',t,0)[0];ribbon.visible=!!stv('ribbon',t,0)[0];
      const [cu,,cut]=stv('cut',t,0),ck2=cu?sm(.25,.6,cut):0;tbl[0].rotation.z=-.07*ck2;tbl[1].rotation.z=.07*ck2;cb[0].position.x=11.5-1.3-.5*ck2;cb[1].position.x=11.5+1.3+.5*ck2;cb[0].rotation.z=-.1*ck2;cb[1].rotation.z=.1*ck2;
      const [gi,,git]=stv('giant',t,0);giant.visible=!!gi;if(gi){const k=sm(.2,1.2,git);giant.scale.set(Math.max(.01,k),1,1)}
      const [fo,fp,fot]=stv('float',t,0),fk=fo?sm(.3,1.4,fot):(fp?1-sm(0,.45,fot):0);flo.visible=fk>0.01;FLO.forEach((gq,i)=>{const u=gq.userData;gq.position.set(u.x+(i===3?fk*sm(8,22,fot)*30:0)+Math.sin(t*.7+u.p)*.8,10.5+(u.y+2-10.5)*fk+Math.sin(t*1.6+u.p)*.7*fk,u.z);gq.rotation.set(0,Math.sin(t*.5+u.p)*.6*fk,Math.sin(t*.9+u.p)*.4*fk)});
      dbox.visible=!!stv('boxes',t,0)[0]}
    // 카메라(구도가 이어지는 동안 아주 천천히 다가감)
    const cs=camFor(cur.cam,cur.lay),u=Math.min(1,(t-cur.shot)/7),push=1-.045*u;
    cam.fov=cs.f;cam.updateProjectionMatrix();cam.position.set(cs.l[0]+(cs.p[0]-cs.l[0])*push,cs.p[1],cs.l[2]+(cs.p[2]-cs.l[2])*push);cam.lookAt(...cs.l);cam.updateMatrixWorld();
    const spk=cur.who?cur.who[0]:'',lookAll=stv('look',t,'')[0];
    // 말하는 사람이 보는 사람: 대본 to, 없으면 바로 앞에 말한 다른 사람
    let toW=cur.to||'';if(!toW&&spk){for(let i=L.indexOf(cur)-1;i>=0&&L[i].t>cur.t-9;i--){const q=L[i].who;if(q&&!q.includes(spk)&&Ly[q[0]]){toW=q[0];break}}}
    const phoneOn=Ly.b&&(Ly.b[3]||'').includes('phone');
    WS.forEach((w,i)=>{const c=C[w];if(!c.root.visible)return;for(const n in c.base)c.K.B[n].quaternion.copy(c.base[n]);
      const ph=c.ph,sp=speaking(w),lu=t-cur.t;
      // 몸짓: 콩콩
      let jy=0;if(cur.act==='jump'&&cur.who.includes(w)&&lu<.95)jy=.11*Math.abs(Math.sin(lu/.475*Math.PI));
      if(w==='p')jy+=.04*c.g*Math.abs(Math.sin(t*8.5));c.root.position.y=c.y0+jy;
      c.rot('spine_02',[1,0,0],1.2*Math.sin(t*1.75+ph),1);c.rot('pelvis',[0,0,1],.8*Math.sin(t*.45+ph),0);
      // 고개
      let target=null;if(lookAll&&lookAll!==w&&Ly[lookAll])target=C[lookAll].hp0.clone();
      else if(sp){target=cam.position.clone();if(toW&&toW!=='cam'&&toW!==w&&Ly[toW])target=C[toW].hp0.clone()}
      else if(spk&&spk!==w&&t>cur.t+.15+.7*R(i,cur.n||0))target=C[spk].hp0.clone();
      let ty=3*Math.sin(t*.41+ph*2.3),tx=2*Math.sin(t*.33+ph*1.7);
      if(target){const hp=c.hp0,ang=q=>{const a=Math.atan2(q.x-hp.x,q.z-hp.z)-c.yaw;return Math.atan2(Math.sin(a),Math.cos(a))*180/Math.PI};let d=ang(target);
        if(sp&&target!==cam.position){const dc=ang(cam.position);let df=d-dc;df=Math.atan2(Math.sin(df*Math.PI/180),Math.cos(df*Math.PI/180))*180/Math.PI;d=dc+cl(df,-42,42)}
        ty=cl(d,-58,58);tx=cl(-(target.y-hp.y)/Math.max(.3,Math.hypot(target.x-hp.x,target.z-hp.z))*40,-14,14)}
      const k=1-Math.exp(-dt*(4.5+4*R(i,99)));c.hy+=(ty-c.hy)*k;c.hx+=(tx-c.hx)*k;c.g+=((sp?1:0)-c.g)*(1-Math.exp(-dt*5));
      const nod=c.g*(2.6*Math.sin(t*6.1+ph)+1.4*Math.sin(t*9.7+ph*2));
      c.rot('spine_03',[0,1,0],c.hy*.15,1);c.rot('neck_01',[0,1,0],c.hy*.35,1);c.rot('head',[0,1,0],c.hy*.5,1);c.rot('head',[1,0,0],c.hx+nod,1);
      c.root.updateMatrixWorld(true);
      // 팔
      let ex='';if(cur.act==='count'&&cur.who.includes(w))ex='R.count';if(cur.act==='jump'&&cur.who.includes(w)&&lu<1.3)ex='R.up';if(cur.mouth&&w!=='k')ex='R.mouth';
      const dn=arms(c,t,th-(c.y0-.03),lu,ex);const gs=c.g*(14+10*Math.sin(t*3.3+ph));
      if(w==='k'&&!dn.l)c.rot('lowerarm_l',[1,0,0],-gs,1);
      if(w==='s'&&!dn.r){c.rot('lowerarm_r',[1,0,0],-gs,1);c.rot('lowerarm_l',[1,0,0],-gs*.4,1)}
      if(w==='p'&&!dn.r){const g2=c.g*(18+12*Math.sin(t*4.1+ph));c.rot('lowerarm_r',[1,0,0],-g2,1)}
      if(w==='r'&&!dn.r){c.rot('lowerarm_r',[1,0,0],-gs*1.5,1);c.rot('upperarm_r',[1,0,0],-c.g*(10+8*Math.sin(t*2.3)),1)}
      if(w==='d'&&!dn.l)c.rot('lowerarm_l',[1,0,0],-gs*.35,1);
      if(c.mo){let o=0,rr=0;for(const e of L){if(e.who&&e.who.includes(w)&&e.op&&t>=e.t&&t<e.t+e.d+.1){const q=Math.round((t-e.t)*60);if(q<e.op.length&&e.op[q]>o){o=e.op[q];rr=e.rd[q]}}}c.mo.set(o,rr)}
      c.root.updateMatrixWorld(true)});
    // 수화기: 베스가 받으면 손에(귀 옆), 아니면 전화기 위
    hsetH.visible=!!phoneOn&&zone==='a';hset.visible=!phoneOn;if(zone==='a'){if(phoneOn){const c=C.b,hp=wposv(c.K.B[c.lsg>0?'hand_l':'hand_r']),ear=loc(c,.1,c.hh-.02,.03);hsetH.position.set((hp.x*.5+ear.x*.5-ox)*10,(hp.y*.5+ear.y*.5)*10+.3,(hp.z*.5+ear.z*.5)*10);hsetH.rotation.set(0,c.yaw,-.1)}else{const rg=stv('ring',t,0)[0];hset.position.set(18.2,10.1+(rg?.2*Math.abs(Math.sin(t*40)):0),6);hset.rotation.set(0,0,rg?.07*Math.sin(t*55):0)}}
    if(C.p.K.dust)C.p.K.dust.visible=C.p.root.visible;
    r.render(sc,cam);g.drawImage(r.domElement,0,0,W,H);
    // 자동 점검용: 얼굴 원(화면 좌표)·몸 상자·자막 상자
    const info=window.__info={heads:{},caps:[],sub:null,cam:cur.cam,lay:cur.lay,n:cur.n||0};const PX=v=>{const q=v.clone().project(cam);return [(q.x+1)/2*W,(1-q.y)/2*H,q.z]};
    for(const w of WS){const c=C[w];if(!c.root.visible)continue;const hc=wposv(c.K.B.head);hc.y+=.09;const a=PX(hc),b2=PX(hc.clone().setY(hc.y+.15)),pe=PX(c.K.B.pelvis?wposv(c.K.B.pelvis):hc.clone().setY(hc.y-.7));info.heads[w]=[a[0],a[1],Math.abs(b2[1]-a[1]),hc.distanceTo(cam.position),pe[0],pe[1],a[2]<1?1:0]}
    const stroke=(txt,x,y,sz,col,lw=8)=>{g.font=`900 ${sz}px KR`;const mw=g.measureText(txt).width;if(mw>W-140){sz=Math.floor(sz*(W-140)/mw);g.font=`900 ${sz}px KR`}g.textAlign='center';g.lineJoin='round';g.lineWidth=lw;g.strokeStyle='rgba(0,0,0,.85)';g.strokeText(txt,x,y);g.fillStyle=col;g.fillText(txt,x,y)};
    // 제목·장 이름
    const sec=SECS.filter(s=>s.t<=t+.05).pop()||SECS[0];
    if(t<3.4){const a=sm(0,.4,t)*(1-sm(2.8,3.4,t));g.globalAlpha=a;stroke('하루 분식집',W/2,190,104,'#fff',14);stroke('단체 주문 100인분',W/2,276,58,'#ffd34a',11);g.globalAlpha=1}
    else{const us=t-sec.t;if(sec.sec>1&&us<2.3){const a=sm(0,.25,us)*(1-sm(1.9,2.3,us)),s=us<.2?.7+.3*us/.2*1.1:us<.32?1.1-(us-.2)/.12*.1:1;g.save();g.globalAlpha=a;g.translate(W/2,210);g.scale(s,s);stroke('#'+sec.sec+'  '+sec.title,0,0,96,'#fff',14);g.restore();g.globalAlpha=1}
      if(sec.sec>1&&us<.22){g.fillStyle=`rgba(255,255,255,${1-us/.22})`;g.fillRect(0,0,W,H)}
      g.font='700 30px KR';g.textAlign='left';g.fillStyle='rgba(0,0,0,.45)';const lab='#'+sec.sec+' '+sec.title;const wd=g.measureText(lab).width;g.fillRect(40,40,wd+36,52);g.fillStyle='#fff';g.fillText(lab,58,77)}
    const subs=L.filter(e=>e.who&&t>=e.t-.05&&t<=e.t+e.d+.35);if(subs.length){const la=subs[subs.length-1];const [nm,col]=la.who.length>1?['다 같이','#ffe14a']:NAME[la.who];g.font='900 34px KR';const nw=g.measureText(nm).width;g.fillStyle=col;g.fillRect(W/2-nw/2-18,H-262,nw+36,48);g.fillStyle='#111';g.textAlign='center';g.fillText(nm,W/2,H-226);
      stroke(la.ko,W/2,H-128,58,'#ffffff',10);const kw=Math.min(W-140,g.measureText(la.ko).width);stroke(la.en,W/2,H-66,34,'#fff200',7);info.sub=[W/2-Math.max(kw,nw+36)/2,H-262,W/2+Math.max(kw,nw+36)/2,H-40,la.who]}
    // 분홍 예능 자막(얼굴·몸을 피해 놓음)
    for(const e of L){const cap=e.cap;if(!cap||t<3.4)continue;const u2=t-e.t-.15;if(u2<0||u2>2.3)continue;const s=u2<.18?.6+.4*u2/.18*1.15:u2<.3?1.15-(u2-.18)/.12*.15:1;
      const bodies=WS.filter(w=>C[w].root.visible).map(w=>{const a=wposv(C[w].K.B.head);a.y+=.16;a.project(cam);const b2=C[w].pe0.clone();b2.project(cam);if(a.z>1)return null;const ax=(a.x+1)/2*W,ay=(1-a.y)/2*H,bx=(b2.x+1)/2*W,by=(1-b2.y)/2*H;const hw=Math.max(60,Math.abs(by-ay)*.42);return [Math.min(ax,bx)-hw,Math.max(ax,bx)+hw,ay-20,by+40]}).filter(Boolean);
      g.font='900 84px KR';const tw=Math.min(g.measureText(cap).width,W-140);const faces=Object.values(info.heads).filter(h=>h[6]);
      const top=t-sec.t<2.4&&sec.sec>1?330:150;let best=null,bd=-1e9,bs=1;
      for(const sc2 of [1,.8,.65]){const cw=tw*sc2*1.12/2+16,ch=58*sc2;
        for(const cy of [150,270,390,510,630,720])for(const fx of [.5,.25,.75,.14,.86,.38,.62]){if(cy<top||cy+ch>H-275)continue;const cx=Math.min(Math.max(W*fx,cw+30),W-cw-30);let df=1e9,db=1e9;
          for(const h of faces){const qx=Math.max(cx-cw,Math.min(h[0],cx+cw)),qy=Math.max(cy-ch,Math.min(h[1],cy+ch));df=Math.min(df,Math.hypot(h[0]-qx,h[1]-qy)-h[2]*1.15)}
          for(const [x0,x1,y0,y1] of bodies){const ex=Math.max(x0-(cx+cw),(cx-cw)-x1),ey=Math.max(y0-(cy+ch),(cy-ch)-y1);db=Math.min(db,ex>0&&ey>0?Math.hypot(ex,ey):Math.max(ex,ey))}
          const sco=Math.min(df,60)*3+Math.min(db,40)-cy*.02-(1-sc2)*120;if(sco>bd){bd=sco;best=[cx,cy,cw,ch,df];bs=sc2}}
        if(best&&best[4]>=24)break}
      const cw=best[2],ch=best[3],s2=s*bs;
      info.caps.push([best[0]-cw,best[1]-ch,best[0]+cw,best[1]+ch,cap]);g.save();g.translate(best[0],best[1]);g.rotate(-.04);g.scale(s2,s2);g.globalAlpha=1-sm(2.0,2.3,u2);stroke(cap,0,0,84,'#ff5fa8',14);g.restore()}
    if(t>tl.end-1.2){g.fillStyle=`rgba(0,0,0,${sm(tl.end-1.2,tl.end,t)})`;g.fillRect(0,0,W,H)}
    return cv.toDataURL('image/jpeg',.9)};
  window.__dbg={merr:window.__merr,mo:Object.fromEntries(WS.map(w=>[w,!!C[w].mo])),hh:Object.fromEntries(WS.map(w=>[w,[+C[w].hh.toFixed(2),+C[w].shY.toFixed(2),+C[w].peY.toFixed(2),C[w].lsg,!!C[w].K.B.hand_l]])),bones:Object.keys(C.k.K.B).join(' ')};
},[POSE,tl,SCR,W,H,+(process.env.LUM||.8),+(process.env.STG||.85)]);

if(process.env.DBG){console.log(JSON.stringify(await p.evaluate(()=>window.__dbg)),errs.slice(0,3));await b.close();process.exit(0)}
if(process.env.CHECK){   // 영상 전 자동 점검: 줄마다 한 장(가운데 시각). 말하는 사람이 화면에 있는지, 자막·분홍 자막이 얼굴을 가리는지, 앞사람에게 가려지는지
  const Ls=tl.L.filter(e=>e.n&&e.t>=t0&&e.t<t1),bad=[];let nS=0,nC=0;const circRect=(h,q)=>{const cx=Math.max(q[0],Math.min(h[0],q[2])),cy=Math.max(q[1],Math.min(h[1],q[3]));return Math.hypot(h[0]-cx,h[1]-cy)<h[2]*.9};
  for(const e of Ls){const t=e.t+Math.min(e.d*.5,1.0);let d;for(const u of [t-.3,t-.2,t-.1,t])d=await p.evaluate(t=>window.__frame(t),u);const I=await p.evaluate(()=>window.__info);
    if(process.env.CHECK!=='2')fs.writeFileSync(OUT+'_'+String(e.n).padStart(3,'0')+'.jpg',Buffer.from(d.split(',')[1],'base64'));
    const pr=[];for(const w of e.who||''){const h=I.heads[w];if(!h||!h[6]||h[0]<h[2]*.3||h[0]>W-h[2]*.3||h[1]<h[2]*.2||h[1]>H-262){pr.push('말하는 '+w+' 얼굴이 화면 밖/자막 띠');continue}
      for(const o in I.heads){if(o===w)continue;const q=I.heads[o];if(q[3]<h[3]-.25){const hw=q[2]*1.5,bx=[Math.min(q[0],q[4])-hw,q[1]-q[2],Math.max(q[0],q[4])+hw,Math.max(q[5],q[1]+q[2])];if(circRect([h[0],h[1],h[2]*.6],bx))pr.push('말하는 '+w+'를 '+o+'가 가림')}}}
    if(I.sub){nS++;for(const w in I.heads)if(circRect(I.heads[w],I.sub))pr.push('자막이 '+w+' 얼굴에 닿음')}else if(e.who)pr.push('자막 없음');
    for(const c of I.caps){nC++;if(c[0]<0||c[2]>W||c[1]<0)pr.push('분홍 자막 화면 밖');for(const w in I.heads)if(circRect(I.heads[w],c))pr.push('분홍 자막이 '+w+' 얼굴에 닿음');if(I.sub&&c[3]>I.sub[1])pr.push('분홍 자막이 자막과 겹침')}
    if(pr.length)bad.push(e.n+' '+e.t.toFixed(1)+'초 ['+I.lay+' '+I.cam+'] '+[...new Set(pr)].join(' / '))}
  console.log('점검 줄',Ls.length,'자막',nS,'분홍 자막',nC,'문제 줄',bad.length);console.log(bad.join('\n'));await b.close();process.exit(0)}
if(process.env.STILLS){for(const t of process.env.STILLS.split(',').map(Number)){let d;for(let u=t-.5;u<=t+1e-6;u+=.1)d=await p.evaluate(t=>window.__frame(t),u);fs.writeFileSync(OUT+'_'+t.toFixed(1)+'.jpg',Buffer.from(d.split(',')[1],'base64'))}console.log(errs.slice(0,3));await b.close();process.exit(0)}
const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate',String(fps),'-c:v','mjpeg','-i','-','-c:v','libx264','-preset','veryfast','-crf','16','-pix_fmt','yuv420p',OUT]);
const N=Math.round((t1-t0)*fps),st=Date.now();
for(let u=Math.max(0,t0-1.5);u<t0;u+=1/fps)await p.evaluate(t=>window.__frame(t),u);   // 조각 이음매에서 고개·입이 튀지 않게 미리 돌림
for(let i=0;i<N;i++){const t=t0+i/fps;const d=await p.evaluate(t=>window.__frame(t),t);if(!ff.stdin.write(Buffer.from(d.split(',')[1],'base64')))await new Promise(r=>ff.stdin.once('drain',r));
  if(i%300===0)console.log(`${i}/${N} ${((Date.now()-st)/1000/(i+1)).toFixed(2)}s/장`)}
ff.stdin.end();await new Promise(r=>ff.on('close',r));console.log('끝',errs.slice(0,3));await b.close()})();
