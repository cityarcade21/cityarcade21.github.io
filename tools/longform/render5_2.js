// 분식집 10분 2 "공주님의 분식집"(2026-12-26): node tools/longform/render5_2.js <timeline.json> <한글글꼴.ttf> <저장.mp4> [시작초] [끝초] [fps]
// 대본 tools/longform/ep_bunsik10_2_build.py → ep_bunsik10_2.json, 시간표 timeline_b10_2.py. render5.js(1분 시험판)를 넓힌 것:
//   무대 구역 여섯(카운터·문 앞·코스 탁자·주방 안쪽·계산대·마감), 줄마다 자리 옮김(pos)·걸어 들어옴(mv)·팔 자세(arm)·효과(fx), 인물을 따라가는 가까운 구도(cu:·two:)
// 시험: STILLS=초,초 [SCALE=.5] / CHECK=1(줄마다 화면에 누가 들어오는지·자막이 얼굴을 가리는지 숫자로) / SHEET=폴더(줄마다 한 장) / POSES=자세,자세…(팔 자세 여섯 개 한 장)
const {chromium}=require('playwright'),fs=require('fs'),{spawn}=require('child_process');
const [TL,FONT,OUT,T0='0',T1='',FPS='30']=process.argv.slice(2);const tl=JSON.parse(fs.readFileSync(TL,'utf8'));
const rd=f=>JSON.parse(fs.readFileSync(__dirname+'/'+f,'utf8')),POSE={...rd('pose_trio.json'),...rd('pose_trio2.json'),...rd('pose_c.json')};
const W=1920,H=1080,fps=+FPS,t0=+T0,t1=T1?+T1:tl.end,SCALE=+(process.env.SCALE||1);
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
const p=await b.newPage({viewport:{width:W,height:H}});const errs=[];p.on('pageerror',x=>errs.push(x.message));
await p.route(/fonts\.|open-meteo|script\.google|googleusercontent/,r=>r.abort());
await p.route(/__kr\.ttf/,r=>r.fulfill({path:FONT,contentType:'font/ttf'}));
await p.route(/cityarcade21\.(github\.io|com)\/(index\.html)?(\?.*)?$/,async r=>{const res=await r.fetch();let t=await res.text();t=t.replace('let kayMP=null;','let kayMP=null;window.__TA={QS,kayModel,kayInst,kayWalk,reset:()=>{kayMP=null},ENV,applyEnv,sunAt,localHour};');r.fulfill({response:res,body:t,headers:{...res.headers(),'content-type':'text/html'}})});
await p.addInitScript(()=>{try{localStorage.setItem('ca-player',JSON.stringify({char:'kay',pid:'qa0',name:'ClaudeTest',sent:1}))}catch(e){}});
await p.goto('https://cityarcade21.com/?city=manhattan&hour=15&date=2026-07-01&char=kay&at=-73.9837,40.7536');await p.waitForTimeout(5000);
await p.click('#tapStart').catch(()=>{});await p.waitForTimeout(800);await p.evaluate(()=>document.getElementById('start')&&document.getElementById('start').click());await p.waitForTimeout(8000);
await p.waitForFunction(()=>window.__TA&&window.__TA.ENV.hs!==undefined,null,{timeout:400000}).catch(()=>{console.log('낮밤 적용 안 됨: 멈춤');process.exit(3)});   // 조각마다 밝기가 달라지지 않게, 적용될 때까지 기다림
await p.waitForTimeout(2500);
await p.addScriptTag({path:__dirname+'/../characters/mouth.js'});
await p.evaluate(async([POSE,tl,W,H,POSES])=>{const T=THREE,sc=window.__scene,{QS,kayModel,kayInst,kayWalk,reset}=window.__TA,KW=window.__KW,wk=window.__walker,DEG=Math.PI/180;
  const f=new FontFace('KR','url(/__kr.ttf)');await f.load();document.fonts.add(f);
  for(const o of sc.children)if(!o.isLight)o.visible=false;if(wk.P)wk.P.root.traverse(o=>o.visible=false);
  sc.background=new T.Color(0xf6ead6);sc.fog=null;
  // ───────── 무대(0.1m 단위, G0를 0.1배) ─────────
  const G0=new T.Group();G0.scale.setScalar(.1);sc.add(G0);const GR={};let cur=G0;
  const grp=(n,vis=true)=>{const g=new T.Group();g.visible=vis;G0.add(g);GR[n]=g;cur=g;return g};
  const M=(c,o={})=>new T.MeshLambertMaterial({color:c,...o}),MB=c=>new T.MeshBasicMaterial({color:c}),add=m=>{cur.add(m);return m};
  const B=(w,h,d,c,x,y,z,ry=0)=>{const m=new T.Mesh(new T.BoxGeometry(w,h,d),typeof c==='number'?M(c):c);m.position.set(x,y,z);m.rotation.y=ry;return add(m)};
  const Cy=(r1,r2,h,c,x,y,z,s=16)=>{const m=new T.Mesh(new T.CylinderGeometry(r1,r2,h,s),typeof c==='number'?M(c):c);m.position.set(x,y,z);return add(m)};
  const Sp=(r,c,x,y,z)=>{const m=new T.Mesh(new T.SphereGeometry(r,16,12),typeof c==='number'?M(c):c);m.position.set(x,y,z);return add(m)};
  const Dome=(r,c,x,y,z)=>{const m=new T.Mesh(new T.SphereGeometry(r,18,10,0,Math.PI*2,0,Math.PI/2),typeof c==='number'?M(c):c);m.position.set(x,y,z);return add(m)};
  let sd=7;const rnd=()=>(sd=(sd*16807)%2147483647)/2147483647;
  // 글자를 작은 상자로 쌓음. ry: 글자가 보는 방향(0=+z, -90=-x 쪽을 봄)
  const vt=(txt,cw,ch,fs,col,cx,cy,cz,Wd,dep,ry=0)=>{const c=document.createElement('canvas');c.width=cw;c.height=ch;const g=c.getContext('2d');g.fillStyle='#fff';g.font='900 '+fs+'px KR';g.textAlign='center';g.textBaseline='middle';txt.split('|').forEach((t,i,a)=>g.fillText(t,cw/2,ch/2+(i-(a.length-1)/2)*fs*1.2));const d=g.getImageData(0,0,cw,ch).data,px=Wd/cw,pts=[];for(let y=0;y<ch;y++)for(let x=0;x<cw;x++)if(d[(y*cw+x)*4+3]>110)pts.push([x,y]);const im=new T.InstancedMesh(new T.BoxGeometry(px*1.02,px*1.02,dep),typeof col==='number'?M(col):col,pts.length),o=new T.Object3D();pts.forEach(([x,y],i)=>{o.position.set((x-cw/2)*px,-(y-ch/2)*px,dep/2);o.updateMatrix();im.setMatrixAt(i,o.matrix)});im.position.set(cx,cy,cz);im.rotation.y=ry*DEG;return add(im)};
  const WALL=0xdcc49a,WOOD=0x9a6a40,GOLD=0x94701a,RED=0x8a1222,STEEL=0xa9b0b8,ROYAL=0x22364c;
  // 바닥·천장·옆벽·먼 벽
  for(let i=-6;i<6;i++)for(let j=-3;j<15;j++)B(6.9,.3,6.9,(i+j)&1?0xc6bca9:0xaca08b,i*7+3.5,.15,j*7-10);
  B(1,42,49,WALL,-43,21,7.5);B(1,42,53,WALL,-43,21,71.5);B(1,16,13,WALL,-43,30,38.5);   // 왼벽(문 자리 z 32~45는 뚫림)
  B(1,42,120,ROYAL,43,21,40);B(.4,1.2,120,GOLD,42.4,35,40);B(90,1,120,0xd9ccb2,0,38,40);B(90,42,1,WALL,0,21,98);
  for(let i=-1;i<=12;i++)B(88,.6,.8,0xa57b4f,0,37.3,i*8);B(1.2,1.6,49,WOOD,-42.4,.8,7.5);B(1.2,1.6,53,WOOD,-42.4,.8,71.5);B(1.2,1.6,120,WOOD,42.4,.8,40);
  for(const x of [-26,0,26]){B(19,15,.5,0x8a5a36,x,20,97.4);B(17,13,.5,MB(0xcfeaff),x,20,97.2);B(.6,13,.7,0x8a5a36,x,20,97);B(17,.6,.7,0x8a5a36,x,20,97)}
  for(const [x,z] of [[-14,72],[15,76]]){Cy(4,4,.5,0xf4efe6,x,7.5,z,24);Cy(.4,.6,7.5,0x555566,x,3.75,z,8);for(const dx of [-6,6]){Cy(1.8,1.8,.6,0xf29bb5,x+dx,4.7,z+2,20);Cy(.25,.35,4.4,0xcccccc,x+dx,2.2,z+2,8)}}
  // 문(왼벽)·바깥·레드 카펫·줄 기둥·안내대
  B(1.6,22.6,1.2,0x6b4226,-43,11.3,31.6);B(1.6,22.6,1.2,0x6b4226,-43,11.3,45.4);B(1.6,1.2,15,0x6b4226,-43,22.6,38.5);
  B(11.5,21,.6,0x7a4a2a,-37,10.8,46.3);B(8,12,.8,MB(0xcfeaff),-37,13.5,46.3);
  const SKY=MB(0xbfe6ff);B(1,70,110,SKY,-92,30,38);B(50,.3,70,0x9aa0a6,-68,.1,38);B(8,34,26,0xd9a27a,-84,17,20);B(8,26,22,0xc9c2b4,-84,13,58);for(const z of [12,20,28])for(const y of [10,19,28])B(.5,4,4,MB(0xe9f6ff),-79.8,y,z);Cy(.8,1,9,0x6b4a2a,-70,4.5,44,8);Sp(5,0x4f9a4a,-70,12,44);
  B(40,.14,11,RED,-23,.37,38.5);B(40,.16,.5,GOLD,-23,.38,33.2);B(40,.16,.5,GOLD,-23,.38,43.8);
  const post=(x,z)=>{Cy(.32,.32,9,GOLD,x,4.8,z,10);Sp(.7,GOLD,x,9.6,z);Cy(1.5,1.6,.5,GOLD,x,.55,z,14)};
  for(const z of [31.3,45.9]){post(-27,z);post(-13,z);const r=Cy(.22,.22,14,0x8a1230,-20,8.3,z,8);r.rotation.z=Math.PI/2}
  B(6.4,10.4,3.4,0x5a3a22,-33.5,5.4,27.6);{const m=B(7,.5,4.4,0x6b4a2a,-33.5,10.9,27.6);m.rotation.x=.28}{const m=B(4.6,.35,3.2,0xfffdf5,-33.5,11.35,27.7);m.rotation.x=.28}
  vt('예약',64,36,26,GOLD,-33.5,6.6,29.35,5,.25);
  // 오른벽: 코스 탁자·초상화·커튼
  B(8.4,6.2,32.4,0x9a927f,30,5.7,37);B(9,.6,33,0x7d7666,30,9.0,37);B(9.2,.25,4,RED,30,9.35,37);
  for(const z of [32,42]){Cy(.5,1.1,.6,GOLD,30,9.6,z,12);Cy(.18,.18,2.4,GOLD,30,10.8,z,8);B(3.6,.3,.3,GOLD,30,11.8,z,Math.PI/2);for(const dz of [-1.6,0,1.6]){Cy(.18,.18,1.4,0xd8cfb8,30,12.6,z+dz,8);Sp(.22,new T.MeshLambertMaterial({color:0xffd070,emissive:0xffb040}),30,13.5,z+dz)}}
  for(const dz of [-6,6])B(.9,13,1,GOLD,42,29,37+dz);for(const dy of [-6,6])B(.9,1,13,GOLD,42,29+dy,37);B(.5,11.4,11.4,0x4a0f22,42.2,29,37);B(.5,2,6.4,GOLD,41.8,27.2,37);for(const dz of [-2.6,0,2.6])B(.5,3,1.4,GOLD,41.8,29.4,37+dz);for(const dz of [-2.6,0,2.6])Sp(.6,GOLD,41.7,31.4,37+dz);
  for(const z of [21.5,52.5]){B(1.2,32,6,0x5a0c1e,42,21,z);B(1.6,1.4,7,GOLD,41.8,36.4,z)}
  // 카운터와 음식
  B(40,8,5,0xd94a4a,0,4,6);B(41,.6,6,0xc4bcab,0,8.3,6);
  Cy(4,4,.8,0x333333,-13,9.0,6.5,28);Cy(3.6,3.6,.4,0xd0331d,-13,9.5,6.5,28);for(let i=0;i<18;i++){const m=Cy(.22,.22,1.4,0xf06a3a,-13+(rnd()-.5)*5,9.8,6.5+(rnd()-.5)*5,8);m.rotation.z=Math.PI/2;m.rotation.y=rnd()*3}
  for(let i=0;i<6;i++){const x=-4+i*1.5;const m=Cy(.6,.6,.7,0x1a1a1a,x,9.2,7,16);m.rotation.z=Math.PI/2;const f2=Cy(.45,.45,.75,0xf4f0e0,x,9.2,7,16);f2.rotation.z=Math.PI/2;const y=Cy(.15,.15,.8,0xffc830,x,9.25,7,8);y.rotation.z=Math.PI/2}
  for(let i=0;i<4;i++){Cy(.08,.08,5,0xd9b98a,-20+i*1.3,11,7.5,6);for(let k=0;k<3;k++){const fc=B(1,.9,.25,0xe8c47a,-20+i*1.3,9.6+k*1.1,7.5);fc.rotation.z=.3*(k-1)}}
  // 계산대·조공함
  B(4.6,2.6,4,0x4a525c,15,9.9,6);{const m=B(3.4,2.2,.3,new T.MeshLambertMaterial({color:0x9fe8c8,emissive:0x2f7a5a}),15,12.2,5.2);m.rotation.x=-.35}B(4.8,.7,1.6,0x2f353c,15,8.95,8.2);for(let i=0;i<3;i++)for(let j=0;j<3;j++)B(.5,.2,.5,0xdfe4e8,14.2+i*.8,11.3,6.6+j*.7);
  for(const x of [-14,0,14]){Cy(.1,.1,3,0x333333,x,36,2,6);const sh=new T.Mesh(new T.ConeGeometry(2.2,1.8,20,1,true),M(0x2f5d50,{side:T.DoubleSide}));sh.position.set(x,34,2);add(sh)}
  const LAMP=new T.MeshLambertMaterial({color:0xfff2c0,emissive:0xffd77a});for(const x of [-14,0,14])Sp(.7,LAMP,x,33.3,2);
  // 주방(뒤벽 앞): 화구·큰 냄비·어묵 통·조리대·재료 선반·냉장고
  B(18,8.6,6,0x8d949c,-27,4.3,-12.7);B(18,.4,6.2,0x30343a,-27,8.8,-12.7);Cy(3.4,3.2,4.4,0x2e2e33,-24.5,11.2,-12.7,24);Cy(3.1,3.1,.3,0xd0331d,-24.5,13.3,-12.7,24);
  Cy(2.6,2.6,5,STEEL,-32,11.5,-12.7,20);Cy(2.4,2.4,.3,0xb98a55,-32,13.9,-12.7,20);for(let i=0;i<5;i++)Cy(.08,.08,6,0xd9b98a,-33+i*.5,15.5,-12.7+((i%2)-.5),6);
  B(20,8.6,6,0xa8acb2,-4,4.3,-12.7);B(20.4,.4,6.2,0xb4b9be,-4,8.8,-12.7);B(6,.4,4,0xd9b98a,-6,9.2,-12.5);for(let i=0;i<5;i++)B(2.4,.06,2.4,GOLD,1.5,9.1+i*.08,-12.4,i*.2);for(let i=0;i<4;i++)Cy(1.7,1.7,.14,0xffffff,-11.5,9.1+i*.16,-12.6,20);
  B(11,8.6,6,0xb08a60,13,4.3,-12.7);for(let i=0;i<3;i++)B(2.4,1.4,3,[0xffc830,0x4f9a4a,0xf4f0e0][i],9.8+i*3.2,9.3,-12.7);
  B(9,21,7,0xdfe4e8,34,10.5,-12.6);B(.3,7,.5,0x8d949c,30.2,13,-9);B(9.05,.2,7.05,0x9aa3ab,34,12.6,-12.6);
  grp('back');   // 뒤벽에 붙은 것(주방 안쪽에서 찍을 때는 숨김)
  B(90,42,1,0xe9d6b0,0,21,-16.5);B(90,1.6,1.2,WOOD,0,.8,-15.9);B(35,6.2,1,0x7a1a14,0,24,-15.9);
  B(10,12.5,.8,0x6b4a2a,-25,20,-15.9);B(9,11.5,1,0x2d2d2d,-25,20,-15.6);
  B(10,12.5,.8,0x6b4a2a,25,19,-15.9);B(9,11.5,1,0x1f6f4a,25,19,-15.6);vt('오늘만|영업',100,120,30,0xffffff,25,19,-15.1,8,.45);
  B(12,.8,4,0xb08a60,36,28,-14.2);for(let i=0;i<2;i++)B(3.6,2.4,2.6,0x16181c,33.5+i*4.6,29.6,-14.2);
  grp('sign0');B(34,5.4,1.6,0xd23a2a,0,24,-15.2);vt('떡볶이 · 김밥',480,72,56,0xfff2c8,0,24,-14.4,32,.7);
  grp('sign1',false);B(34,5.4,1.6,0x6a1b6a,0,24,-15.2);B(34.6,.5,1.8,GOLD,0,26.9,-15.2);B(34.6,.5,1.8,GOLD,0,21.1,-15.2);vt('왕립 분식',420,72,58,0xffe08a,0,24,-14.4,30,.7);for(const x of [-14.5,14.5]){B(2.4,1,.6,GOLD,x,23.6,-14.2);for(const dx of [-.9,0,.9])B(.5,1.3,.6,GOLD,x+dx,24.6,-14.2)}
  const MENU=['메뉴|떡볶이 4|김밥 3|어묵 2|라면 4','궁중 메뉴|붉은 비단 떡','궁중 메뉴|붉은 비단 떡|예복 입은 쌀','궁중 메뉴|붉은 비단 떡|예복 입은 쌀|막대 위 바다','궁중 메뉴|붉은 비단 떡|예복 입은 쌀|막대 위 바다|노란 달'];
  MENU.forEach((m,i)=>{grp('menu'+i,i===0);vt(m,120,140,i?17:19,i?0xffd98a:0xffe9a8,-25,20,-15.1,8.4,.35)});
  // 장면 소품(때에 따라 보임)
  grp('trib',false);B(3.6,3,3.6,GOLD,1.5,10.1,6.3);B(2.2,.3,.5,0x3a2a10,1.5,11.65,6.3);vt('조공',56,30,24,0x7a1a14,1.5,10.1,8.1,3,.2);
  grp('plates',false);for(const z of [27,37,47]){Cy(1.7,1.7,.16,0xffffff,32,9.4,z,22);for(let i=0;i<7;i++){const m=Cy(.04,.04,1.1+i*.12,0xd9b98a,31.2+i*.02,9.4,z-3.4+i*.28,5);m.rotation.z=Math.PI/2}}
  grp('cloche',false);for(const z of [27,37,47]){Dome(1.5,STEEL,32,9.5,z);Sp(.28,GOLD,32,11.1,z)}
  grp('bite',false);for(const [z,l] of [[27,1.5],[37,1.5],[47,.75]]){const m=Cy(.3,.3,l,0xd2491f,32,9.75,z,10);m.rotation.x=Math.PI/2}
  for(let k=1;k<=3;k++){grp('tick'+k,false);if(k===1)B(38,.3,.3,0x30343a,0,25.2,6);const n=[3,4,7][k-1],x0=[-16,-9,2][k-1];for(let i=0;i<n;i++){const m=B(1.7,2.9,.08,i%3?0xfffdf0:0xfff0a0,x0+i*2.2,23.6,6);m.rotation.z=(rnd()-.5)*.25}}
  const STOOL=grp('stool',false);B(3.6,2.2,3,0x8a5a36,0,1.4,0);B(4,.3,3.4,GOLD,0,2.55,0);
  grp('kimbagel',false);{const m=new T.Mesh(new T.TorusGeometry(1.05,.42,10,22),M(0x16181c));m.rotation.x=Math.PI/2;m.position.set(-19.5,9.3,5.4);add(m);const m2=new T.Mesh(new T.TorusGeometry(1.05,.3,8,22),M(0xf4f0e0));m2.rotation.x=Math.PI/2;m2.position.set(-19.5,9.5,5.4);add(m2);Cy(2,2,.16,0xffffff,-19.5,8.85,5.4,20)}
  grp('closed',false);B(7,3.4,.3,0x7a1a14,-37,16,46.9);vt('영업 종료',120,40,26,0xfff2c8,-37,16,47.05,6.4,.2);
  cur=G0;
  const amb=new T.AmbientLight(0xffffff,.05),dl=new T.DirectionalLight(0xfff2dc,.25);dl.position.set(-6,10,8);sc.add(amb,dl,dl.target);
  // 2026-12-26 사용자 "조명이 너무 세다, 눈부시다" → 빛 0.8배(아래 l.intensity), 무대 색·배경 0.85배
  {const sn=new Set();G0.traverse(o=>{for(const m of [].concat(o.material||[]))if(!sn.has(m)&&m!==SKY){sn.add(m);m.color.multiplyScalar(.85)}});sc.background.multiplyScalar(.85)}
  const LIGHTS=sc.children.filter(o=>o.isLight).map(o=>[o,o.intensity]);
  const EVE=[-1.4,0,1.4].map(x=>{const l=new T.PointLight(0xffb060,0,9,1.6);l.position.set(x,2.7,.2);sc.add(l);return l});
  // 손에 드는 것·종이 왕관(미터 단위, 장면에 바로 붙이고 매 프레임 손·머리를 따라감)
  const pm=(c,o)=>new T.MeshLambertMaterial({color:c,...(o||{})});
  const PROP={bell:g=>{const h=new T.Mesh(new T.CylinderGeometry(.011,.011,.09,8),pm(0x5a3a22));h.position.y=.0;const c=new T.Mesh(new T.CylinderGeometry(.014,.05,.07,16),pm(0xf2c230,{emissive:0x5a4200}));c.position.y=-.075;const s=new T.Mesh(new T.SphereGeometry(.014,8,6),pm(0x8a6a10));s.position.y=-.115;g.add(h,c,s)},
    ladle:g=>{const h=new T.Mesh(new T.CylinderGeometry(.009,.009,.34,8),pm(0xc9ccd1));h.position.y=.1;const c=new T.Mesh(new T.SphereGeometry(.045,14,8,0,Math.PI*2,Math.PI/2,Math.PI/2),pm(0xc9ccd1,{side:T.DoubleSide}));c.position.y=.3;c.rotation.x=Math.PI/2;g.add(h,c)},
    tray:g=>{const d=new T.Mesh(new T.CylinderGeometry(.17,.17,.012,24),pm(0xe9ecef));const c=new T.Mesh(new T.SphereGeometry(.12,18,10,0,Math.PI*2,0,Math.PI/2),pm(0xb9c0c8));c.position.y=.006;const k=new T.Mesh(new T.SphereGeometry(.02,8,6),pm(0xe6b422));k.position.y=.135;g.add(d,c,k)},
    skew:g=>{for(let i=0;i<3;i++){const s=new T.Mesh(new T.CylinderGeometry(.004,.004,.34,6),pm(0xd9b98a));s.position.set((i-1)*.035,.1,0);s.rotation.z=(i-1)*-.12;g.add(s);for(let k=0;k<3;k++){const f2=new T.Mesh(new T.BoxGeometry(.05,.035,.012),pm(0xe8c47a));f2.position.set((i-1)*(.035+.012*k*1.6),.14+k*.045,0);f2.rotation.z=.4*(k-1);g.add(f2)}}},
    pick:g=>{const s=new T.Mesh(new T.CylinderGeometry(.003,.003,.11,6),pm(0xd9b98a));s.position.y=.03;const tk=new T.Mesh(new T.CylinderGeometry(.014,.014,.05,8),pm(0xf06a3a));tk.position.y=.09;tk.rotation.z=Math.PI/2;g.add(s,tk)},
    crown:g=>{const c=new T.Mesh(new T.CylinderGeometry(.088,.082,.045,20,1,true),pm(0xffd23a,{side:T.DoubleSide,emissive:0x4a3800}));g.add(c);for(let i=0;i<7;i++){const a=i/7*Math.PI*2,s=new T.Mesh(new T.ConeGeometry(.024,.05,4),pm(0xffd23a,{emissive:0x4a3800}));s.position.set(Math.sin(a)*.085,.045,Math.cos(a)*.085);g.add(s)}},
    sticks:g=>{for(let i=0;i<5;i++){const s=new T.Mesh(new T.CylinderGeometry(.004,.004,.26,6),pm(0xd9b98a));s.position.set((i-2)*.022,.1,0);s.rotation.z=(i-2)*-.09;g.add(s)}}};
  const PI_={};const prop=(w,n)=>{const k=w+n;if(!PI_[k]){const g=new T.Group();PROP[n](g);sc.add(g);PI_[k]=g}return PI_[k]};
  // ───────── 인물 ─────────
  const WS=['k','s','r','p','b','d'];
  const CH={k:'kay',s:'ember',b:'bess',p:'pixie',r:'blackred',d:'deepdark'},FIT={k:'tee',s:'coat',b:'dress'};
  const NAME={k:['케이','#3ad6a8'],s:['세리나','#ff4a4a'],b:['베스','#ff8ad8'],p:['픽시','#bfeaff'],r:['블랙레이','#ff7a3a'],d:['딥다크','#b98aff']};
  // 팔 자세: [뼈, 도, 축(x 앞으로 들기·기본, y, z)] — 인물 기준 축
  const REST={k:'hipr',r:'hipr',p:'hipl',b:'prim',s:'soft',d:'rest0'};   // 'rest'는 인물마다 다른 쉬는 자세(1~4화 pose_*.json의 팔 자세)
  const ARMS={rest0:[],hipr:[['upperarm_r',-40,'lz'],['lowerarm_r',100,'lz']],hipl:[['upperarm_l',40,'lz'],['lowerarm_l',-100,'lz']],soft:[['lowerarm_l',-25],['lowerarm_r',-15]],
    prim:[['upperarm_l',-12],['upperarm_r',-12],['lowerarm_l',-72],['lowerarm_r',-72],['lowerarm_l',-30,'y'],['lowerarm_r',30,'y']],
    cross:[['upperarm_r',-20],['lowerarm_r',-95],['upperarm_l',-20],['lowerarm_l',-95],['lowerarm_l',-40,'y'],['lowerarm_r',40,'y']],
    bell:[['upperarm_r',-28],['lowerarm_r',-66],['upperarm_l',-12],['lowerarm_l',-72],['lowerarm_l',-30,'y']],
    stir:[['upperarm_l',-30],['lowerarm_l',-48],['upperarm_r',-36],['lowerarm_r',-50]],
    ladle:[['upperarm_r',-34],['lowerarm_r',-72]],
    tray:[['upperarm_l',-22],['lowerarm_l',-76],['upperarm_r',-22],['lowerarm_r',-76]],
    hold:[['upperarm_r',-26],['lowerarm_r',-86]],
    lean:[['upperarm_l',-34],['lowerarm_l',-44],['upperarm_r',-34],['lowerarm_r',-44],['spine_01',7]],
    roll:[['upperarm_l',-30],['lowerarm_l',-56],['upperarm_r',-30],['lowerarm_r',-56]],
    eat:[['upperarm_r',-38],['lowerarm_r',-82]]};
  const HOLD={bell:'bell',ladle:'ladle',stir:'ladle',tray:'tray',hold:'skew',eat:'pick'};
  const AX={x:[1,0,0],y:[0,1,0],z:[0,0,1],lx:[1,0,0],ly:[0,1,0],lz:[0,0,1]};
  const C={};
  for(const w of WS){QS.set('char',CH[w]);if(FIT[w])QS.set('fit',FIT[w]);else QS.delete('fit');reset();const _r=Math.random;Math.random=()=>0;const Mo=await kayModel();Math.random=_r;
    const {root,K}=kayInst(Mo);root.position.set(0,.03,0);sc.add(root);kayModel.ch=CH[w];kayWalk(K,0,0);
    C[w]={root,K,base:null,hy:0,hx:0,g:0,y0:.03,hh:0};
    const rot=(bn,ax,dg,wd)=>{const bo=K.B[bn];if(!bo)return;const R=new T.Quaternion().setFromAxisAngle(new T.Vector3(...ax),dg*DEG);if(wd){root.updateMatrixWorld(true);const Pw=new T.Quaternion(),Gw=new T.Quaternion();bo.parent.getWorldQuaternion(Pw);K.g2.getWorldQuaternion(Gw);const Rw=Gw.clone().multiply(R).multiply(Gw.clone().invert());bo.quaternion.premultiply(Pw.clone().invert().multiply(Rw).multiply(Pw))}else bo.quaternion.premultiply(R)};
    C[w].rot=rot;for(const [bn,ax,dg,wd] of (POSE[CH[w]]||[]))if(!/arm_/.test(bn))rot(bn,ax,dg,wd);
    root.updateMatrixWorld(true);{const v=new T.Vector3();K.B.head.getWorldPosition(v);C[w].hh=v.y-root.position.y;const q=new T.Quaternion();K.B.head.getWorldQuaternion(q);C[w].hq0=q.clone().invert()}
    C[w].base=Object.fromEntries(Object.entries(K.B).map(([n,bo])=>[n,bo.quaternion.clone()]));
    const bodyN=Mo.meshes.find(m=>m.name==='body').pos.length;let bg=null;root.traverse(o=>{if(o.isSkinnedMesh&&o.geometry.attributes.position.count===bodyN)bg=o.geometry});
    if(bg){try{C[w].mo=Mouth.setup(Mo,bg,K.B.head,{id:CH[w]})}catch(e){(window.__merr=window.__merr||[]).push(w+':'+e.message)}}
  }
  window.requestAnimationFrame=()=>0;
  const r=window.__R;r.setSize(W,H,false);const cam=new T.PerspectiveCamera(42,W/H,.05,200);
  const cv=document.createElement('canvas');cv.width=W;cv.height=H;const g=cv.getContext('2d');
  // ───────── 시간표 풀기 ─────────
  const SECS=tl.L.filter(e=>e.sec).map(e=>({...e,ts:e.sec>1?e.t-2.15:0}));
  const L=tl.L.filter(e=>e.who);
  for(const e of L){if(e.F){const q=Mouth.track(e.F,60,.8);e.op=q.open;e.rd=q.round}}
  {let ct=0,pc=null,si=0;for(const e of L){while(si+1<SECS.length&&SECS[si+1].t<=e.t)si++;e.sec=SECS[si].sec;if(e.cam!==pc||(SECS[si].t>ct)){ct=Math.max(SECS[si].ts,pc===e.cam&&SECS[si].t<=ct?ct:e.t-.08);if(e.cam!==pc||SECS[si].ts>(e._pct||-1))ct=e===L.find(x=>x.sec===e.sec)?SECS[si].ts:e.t-.08}pc=e.cam;e.ct=ct;e._pct=ct}
    let last=null;for(const e of L){if(last&&last.cam===e.cam&&last.sec===e.sec)e.ct=last.ct;last=e}}
  const sm=(a,b,x)=>{x=Math.min(1,Math.max(0,(x-a)/(b-a)));return x*x*(3-2*x)};
  // 자리·팔 자세·효과를 시간순 열쇠로
  const PK={},AK={},FX=[];for(const w of WS){PK[w]=[];AK[w]=[]}
  for(const s of SECS){for(const w in s.pos||{})PK[w].push({t:s.ts,to:s.pos[w],tp:1});for(const w in s.arm||{})AK[w].push({t:s.ts,a:s.arm[w],cut:1})}
  for(const e of L){for(const w in e.pos||{})PK[w].push({t:e.t-.08,to:e.pos[w],tp:1});for(const w in e.mv||{})PK[w].push({t:e.t-.1,to:e.mv[w],tp:0});for(const w in e.arm||{})AK[w].push({t:e.t-.05,a:e.arm[w],cut:e.t-.08<=e.ct+.01});
    for(const fx of e.fx||[]){const [nm,off]=fx.split('@'),[n0,who]=nm.split(':'),o=(off||'0').split(':');FX.push({n:n0,w:who,t:e.t+ +o[0],d:+(o[1]||0)})}}
  for(const w of WS){PK[w].sort((a,b)=>a.t-b.t);AK[w].sort((a,b)=>a.t-b.t)}
  const fxT=n=>{const x=FX.find(q=>q.n===n);return x?x.t:1e9};
  const SPD=1.15,STR=(KW&&KW.len)||1.3;
  const stateOf=(w,t)=>{let x=0,z=0,yw=0,wb=0,ph=0,hasPrev=false;
    for(const k of PK[w]){if(k.t>t)break;const [tx,tz,ty]=k.to;if(k.tp||!hasPrev){x=tx;z=tz;yw=ty;wb=0;hasPrev=true;continue}
      if(k.to.length>=5){x=k.to[3];z=k.to[4]}const d=Math.hypot(tx-x,tz-z),dur=d/SPD,u=(t-k.t)/dur;if(u>=1){x=tx;z=tz;yw=ty;wb=0;continue}
      const dir=Math.atan2(tx-x,tz-z)/DEG,tt=t-k.t,un=(a,b,m)=>{let dd=((b-a+540)%360)-180;return a+dd*m};
      const y1=un(yw,dir,sm(0,.3,tt));yw=un(y1,ty,sm(dur-.4,dur,tt));wb=Math.min(sm(0,.3,tt),1-sm(dur-.3,dur,tt));ph=d*u/STR*Math.PI*2;x+=(tx-x)*u;z+=(tz-z)*u}
    return {x,z,yaw:yw,wb,ph}};
  const armOf=(w,t)=>{let a='rest',pa='rest',ta=-9,cut=1;for(const k of AK[w]){if(k.t>t)break;pa=a;a=k.a;ta=k.t;cut=k.cut}const m=cut?1:sm(0,.4,t-ta),rs=n=>n==='rest'?REST[w]:n;return {a:rs(a),pa:rs(pa),m}};
  // ───────── 카메라 ─────────
  const CAMS={
    a_wide:[[-.3,1.8,5.6],[-.3,1.45,.3],40],a_side:[[3.6,1.8,3.2],[-.7,1.45,.5],38],a_rear:[[2.35,2.0,-1.45],[-1.5,1.45,1.3],50],
    a_sign:[[-1.1,1.45,4.4],[-.9,2.0,-1.5],40],a_menu:[[-.9,1.65,2.6],[-2.4,1.85,-1.6],34],a_pd:[[-.5,1.62,2.7],[.95,1.5,-.3],32],
    b_wide:[[.7,1.75,6.9],[-2.5,1.4,3.4],36],b_bp:[[-1.3,1.7,5.7],[-2.55,1.5,2.7],34],b_far:[[-.3,1.75,4.4],[1.2,1.6,.05],30],b_rs:[[-1.2,1.75,5.9],[-3.3,1.68,4.4],32],b_kb:[[-3.0,1.7,4.7],[-1.4,1.62,3.1],34],
    c_wide:[[-1.5,1.85,3.7],[3.4,1.4,3.7],40],c_wide2:[[-.6,1.85,4.3],[3.4,1.4,4.3],36],c_krs:[[.4,1.78,3.7],[3.78,1.6,3.7],34],c_rs:[[1.2,1.75,3.6],[3.78,1.65,4.2],32],c_plate:[[2.45,1.95,2.7],[3.2,.95,2.7],32],
    d_rear:[[-.15,1.95,-4.0],[-.15,1.45,.4],34],d_stove:[[-1.5,1.8,-3.3],[-2.1,1.5,-.6],36],
    e_wide:[[1.7,2.65,5.0],[1.7,1.35,.5],38],e_rear:[[1.3,1.9,-3.6],[1.4,1.45,.6],40],e_back:[[2.55,1.25,2.95],[1.75,.98,1.6],30],e_bp:[[-.05,1.8,1.6],[1.05,1.72,.05],38],e_trib:[[-.25,1.4,2.3],[.15,1.03,.63],26],e_knight:[[-1.1,1.7,.9],[1.6,1.55,.85],36],
    f_wide:[[-1.25,1.75,5.1],[-1.25,1.42,.4],29]};
  const AZ={k:-14,s:14,b:12,p:-12,r:14,d:-14};
  const ALIAS={a_b:'cu:b:-20:2.0',a_p:'cu:p:8:1.9',a_d:'cu:d:14:1.9',b_k:'cu:k:-14:2.0',b_b:'cu:b:14:2.0',b_p:'cu:p:10:2.1',c_k:'cu:k:10:1.95',c_s:'cu:s:=28:1.95',c_b:'cu:b:-10:2.0',c_p:'cu:p:10:1.9',c_p2:'cu:p:8:1.4:38',c_d:'cu:d:10:1.9',
    d_d:'cu:d:12:1.9',d_p:'cu:p:-12:1.9',d_b:'cu:b:12:1.9',d_bd:'two:b:d',d_pot:'cu:b:=-24:2.3:34',e_k:'cu:k:-10:2.0',e_s:'cu:s:10:2.0',d_cnt:'cu:@:0:1.75:36',e_b:'cu:b:-14:2.0',e_r:'cu:r:-14:2.0',e_p:'cu:p:-14:1.9',e_d:'cu:d:10:1.9',
    f_p:'cu:p:-10:1.9',f_b:'cu:b:6:2.0',f_d:'cu:d:10:1.9',f_r:'cu:r:-14:2.0',f_k:'cu:k:20:2.0',f_s:'cu:s:-20:2.0'};
  let ST={},SE={};
  const camOf=(name,who,to)=>{name=ALIAS[name]||name;if(CAMS[name]){const c=CAMS[name];return {p:c[0],l:c[1],f:c[2]}}
    const a=name.split(':');
    if(a[0]==='cu'){const w=a[1]==='@'?who:a[1],S=ST[w],dist=+(a[3]||1.9),hy=S.y+C[w].hh;const fix=(a[2]||'')[0]==='=';let az=(a[2]!==undefined&&a[2]!==''?+(fix?a[2].slice(1):a[2]):AZ[w]);
      if(!fix){if(to&&to!=='cam'&&ST[to]&&who===w){const Tg=ST[to],ga0=Math.atan2(Tg.x-S.x,Tg.z-S.z)/DEG-S.yaw,ga=((ga0+540)%360)-180;az+=.5*Math.max(-58,Math.min(58,ga))}
        const clear=azc=>{const dr=(S.yaw+azc)*DEG;for(const w2 of WS){if(w2===w)continue;const O=SE[w2],dx=O.x-S.x,dz=O.z-S.z,dd=Math.hypot(dx,dz);if(dd>dist+.8)continue;let da=Math.atan2(dx,dz)-dr;da=Math.atan2(Math.sin(da),Math.cos(da))/DEG;if(Math.abs(da)<31)return false}return true};
        for(const o of az>=0?[0,12,-12,24,-24,36,-36,48,-48,60,-60]:[0,-12,12,-24,24,-36,36,-48,48,-60,60])if(clear(az+o)){az+=o;break}}
      const dir=(S.yaw+az)*DEG;
      return {p:[S.x+Math.sin(dir)*dist,hy+.03,S.z+Math.cos(dir)*dist],l:[S.x,hy-.03,S.z],f:+(a[4]||30)}}
    if(a[0]==='two'){const A=ST[a[1]],Bq=ST[a[2]],mx=(A.x+Bq.x)/2,mz=(A.z+Bq.z)/2,sep=Math.hypot(A.x-Bq.x,A.z-Bq.z),fx=Math.sin(A.yaw*DEG)+Math.sin(Bq.yaw*DEG),fz=Math.cos(A.yaw*DEG)+Math.cos(Bq.yaw*DEG);
      let px=-(A.z-Bq.z)/Math.max(.01,sep),pz=(A.x-Bq.x)/Math.max(.01,sep);if(px*fx+pz*fz<0||(Math.hypot(fx,fz)<.3&&pz<0)){px=-px;pz=-pz}
      const az=+(a[3]||0)*DEG,dx=px*Math.cos(az)+pz*Math.sin(az),dz=-px*Math.sin(az)+pz*Math.cos(az),dist=+(a[4]||(2.0+sep*.85)),hy=(A.y+C[a[1]].hh+Bq.y+C[a[2]].hh)/2;
      return {p:[mx+dx*dist,hy+.05,mz+dz*dist],l:[mx,hy-.08,mz],f:+(a[5]||34)}}
    return {p:CAMS.a_wide[0],l:CAMS.a_wide[1],f:40}};
  const wp=(w,bn)=>{const v=new T.Vector3();C[w].K.B[bn].getWorldPosition(v);return v};
  const R=(a,b)=>{const v=Math.sin(a*12.9898+b*78.233)*43758.5453;return v-Math.floor(v)};
  const TMPQ=new T.Quaternion(),WALKB=[];for(const s of ['l','r'])for(const n of ['thigh_','calf_','foot_','ball_','upperarm_','lowerarm_','clavicle_'])WALKB.push(n+s);
  let last=-1;const INF={};
  window.__frame=(t)=>{const dt=last<0?1/30:Math.min(.4,Math.max(0,t-last));last=t;
    const cur=L.filter(e=>e.t<=t+.05).pop()||L[0];
    let si=0;while(si+1<SECS.length&&SECS[si+1].ts<=t)si++;const SEC=SECS[si];
    // 장 제목 카드 동안에는 그 장 첫 줄의 구도
    const first=L.find(e=>e.sec===SEC.sec),shot=(cur.sec!==SEC.sec||t<first.t)?first:cur,ct=(cur.sec!==SEC.sec||t<first.t)?SEC.ts:cur.ct;
    const speaking=w=>L.some(e=>e.who===w&&t>=e.t&&t<=e.t+e.d);
    try{kayWalk(C.p.K,dt,0)}catch(e){}
    // 무대: 때에 따라 바뀌는 것
    const sgn=t>=fxT('sign');GR.sign0.visible=!sgn;GR.sign1.visible=sgn;let mi=0;for(let i=1;i<=4;i++)if(t>=fxT('menu'+i))mi=i;for(let i=0;i<5;i++)GR['menu'+i].visible=i===mi;
    const s3=SEC.sec===3;GR.plates.visible=s3;GR.cloche.visible=s3&&t<fxT('cloche');GR.bite.visible=s3&&t>=fxT('cloche');
    for(let k=1;k<=3;k++)GR['tick'+k].visible=SEC.sec===4&&t>=fxT('tick'+k);
    const stoolOn=t>=fxT('stool');GR.kimbagel.visible=t>=fxT('kimbagel');GR.closed.visible=SEC.sec===6;GR.trib.visible=SEC.sec>=5;
    const ev=SEC.sec===6?1:0;for(const [l,i0] of LIGHTS)l.intensity=i0*(.8-.18*ev);for(const l of EVE)l.intensity=.75*ev;SKY.color.setHex(ev?0xf0905a:0xbfe6ff);LAMP.emissive.setHex(ev?0xffc860:0xffd77a);
    // 자리
    for(const w of WS){const S=stateOf(w,t);S.y=.03;if(w==='p'&&stoolOn){S.y+=.24*sm(0,.35,t-fxT('stool'));STOOL.position.set(S.x*10,0,S.z*10);STOOL.visible=true}
      for(const q of FX)if(q.n==='hop'&&q.w===w&&t>=q.t&&t<q.t+.42)S.y+=.13*Math.sin((t-q.t)/.42*Math.PI);
      ST[w]=S;const c=C[w];c.root.position.set(S.x,S.y,S.z);c.root.rotation.y=S.yaw*DEG;c.yaw=S.yaw*DEG;c.hp=new T.Vector3(S.x,S.y+c.hh,S.z)}
    if(!stoolOn)STOOL.visible=false;
    // 카메라
    {const te=shot.t+shot.d;for(const w of WS)SE[w]=stateOf(w,Math.max(t,te))}
    const cs=camOf(shot.cam,shot.who,shot.to),u=Math.min(1,(t-ct)/6),push=1-.035*u;
    cam.fov=cs.f;cam.updateProjectionMatrix();cam.position.set(cs.l[0]+(cs.p[0]-cs.l[0])*push,cs.p[1],cs.l[2]+(cs.p[2]-cs.l[2])*push);cam.lookAt(...cs.l);cam.updateMatrixWorld();cam.matrixWorldInverse.copy(cam.matrixWorld).invert();
    GR.back.visible=cam.position.z>-1.6;const hideSign=!GR.back.visible;if(hideSign){GR.sign0.visible=GR.sign1.visible=false;for(let i=0;i<5;i++)GR['menu'+i].visible=false}
    const spk=cur.who,inf=[];
    WS.forEach((w,i)=>{const c=C[w],S=ST[w];
      // 화면 밖 사람은 그리지 않음(렌더 시간)
      const hv=c.hp.clone().project(cam),pv=new T.Vector3(S.x,S.y+.9,S.z).project(cam),fv=new T.Vector3(S.x,S.y+.1,S.z).project(cam);
      const inV=v=>v.z<1&&Math.abs(v.x)<1.25&&Math.abs(v.y)<1.6;c.root.visible=inV(hv)||inV(pv)||inV(fv);
      c.scr={x:(hv.x+1)/2*W,y:(1-hv.y)/2*H,in:hv.z<1&&Math.abs(hv.x)<.97&&Math.abs(hv.y)<1,d:cam.position.distanceTo(c.hp)};
      if(!c.root.visible){for(const k in PI_)if(k[0]===w&&k.slice(1)!=='crown'&&k.slice(1)!=='sticks')PI_[k].visible=false;if(PI_[w+'crown'])PI_[w+'crown'].visible=false;return}
      for(const n in c.base)c.K.B[n].quaternion.copy(c.base[n]);
      const ph=i*1.37,sp=speaking(w),A=armOf(w,t);
      // 팔 자세(앞 자세에서 부드럽게)
      const deg={};for(const [bn,dg,ax] of ARMS[A.pa]||[]){const k=bn+'|'+(ax||'x');deg[k]=(deg[k]||0)+dg*(1-A.m)}for(const [bn,dg,ax] of ARMS[A.a]||[]){const k=bn+'|'+(ax||'x');deg[k]=(deg[k]||0)+dg*A.m}
      let act=0;   // 움직이는 자세
      if(A.a==='stir'){deg['lowerarm_r|x']+=7*Math.sin(t*4.2+ph);deg['upperarm_r|y']=(deg['upperarm_r|y']||0)+9*Math.cos(t*4.2+ph)}
      if(A.a==='roll'){deg['lowerarm_r|x']+=5*Math.sin(t*5+ph);deg['lowerarm_l|x']+=5*Math.sin(t*5+ph+1)}
      if(A.a==='eat'){const e2=Math.pow(Math.max(0,Math.sin(t*1.5+ph*1.9)),3);deg['lowerarm_r|x']+=-52*e2;deg['upperarm_r|x']+=-14*e2;act=e2}
      for(const q of FX){if(q.w!==w)continue;const tt=t-q.t;
        if(q.n==='bell'&&tt>=-.15&&tt<.6){const e2=sm(-.15,0,tt)*(1-sm(.4,.6,tt));deg['lowerarm_r|x']=(deg['lowerarm_r|x']||0)-14*e2+9*e2*Math.sin(tt*38)}
        if(q.n==='clap'&&tt>=-.3&&tt<1.3){const e2=sm(-.3,0,tt)*(1-sm(1.05,1.3,tt)),cl=Math.max(0,Math.sin((tt/.34)*Math.PI*2+Math.PI/2));for(const s of ['l','r']){deg['upperarm_'+s+'|x']=(deg['upperarm_'+s+'|x']||0)*(1-e2)-30*e2;deg['lowerarm_'+s+'|x']=(deg['lowerarm_'+s+'|x']||0)*(1-e2)-68*e2;deg['lowerarm_'+s+'|y']=(deg['lowerarm_'+s+'|y']||0)*(1-e2)+(s==='l'?-1:1)*(22+20*cl)*e2}}
        if(q.n==='tap'&&tt>=-.5&&tt<1.2){const e2=sm(-.5,0,tt)*(1-sm(.8,1.2,tt));deg['upperarm_r|x']=(deg['upperarm_r|x']||0)-34*e2;deg['lowerarm_r|x']=(deg['lowerarm_r|x']||0)+44*e2}}
      for(const k in deg){const [bn,ax]=k.split('|');if(Math.abs(deg[k])>.01)c.rot(bn,AX[ax],deg[k],ax[0]==='l'?0:1)}
      let bow=0;for(const q of FX)if(q.n==='bow'&&q.w===w){const d2=q.d||1.1,tt=t-q.t;if(tt>=0&&tt<d2+.5)bow=Math.max(bow,sm(0,.35,tt)*(1-sm(d2,d2+.5,tt)))}
      if(bow>0){c.rot('spine_01',[1,0,0],22*bow,1);c.rot('spine_02',[1,0,0],12*bow,1)}
      // 걷기(게임의 걷기 자세를 섞음)
      if(S.wb>0){const sv={};for(const n of WALKB)if(c.K.B[n])sv[n]=c.K.B[n].quaternion.clone();kayModel.ch=CH[w];window.__kf={sp:1.2*S.wb,ph:S.ph};try{kayWalk(c.K,0,1.2*S.wb)}catch(e){}window.__kf=null;for(const n in sv){TMPQ.copy(c.K.B[n].quaternion);c.K.B[n].quaternion.copy(sv[n]).slerp(TMPQ,S.wb)}}
      c.rot('spine_02',[1,0,0],1.2*Math.sin(t*1.75+ph),1);c.rot('pelvis',[0,0,1],.8*Math.sin(t*.45+ph),0);
      // 고개: 말하는 사람은 말 거는 상대(없으면 카메라), 듣는 사람은 말하는 사람 쪽(사람마다 반응이 조금씩 늦음)
      let target=null;if(sp){const me=L.filter(e=>e.who===w&&t>=e.t&&t<=e.t+e.d).pop(),to=me&&me.to;target=to&&to!=='cam'&&C[to]?C[to].hp.clone():cam.position.clone()}else if(S.wb>.3)target=null;else if(spk&&spk!==w&&t>cur.t+.2+.8*R(i,cur.n)&&t<cur.t+cur.d+2.5)target=C[spk].hp.clone();
      let ty=3*Math.sin(t*.41+ph*2.3),tx=2*Math.sin(t*.33+ph*1.7);
      if(target){const hp=c.hp,a=Math.atan2(target.x-hp.x,target.z-hp.z)-c.yaw;let d=Math.atan2(Math.sin(a),Math.cos(a))/DEG;if(Math.abs(d)>115)d=0;ty=Math.max(-58,Math.min(58,d));tx=Math.max(-14,Math.min(14,-(target.y-hp.y)/Math.max(.3,Math.hypot(target.x-hp.x,target.z-hp.z))*40))}
      const k=1-Math.exp(-dt*(4.5+4*R(i,99)));c.hy+=(ty-c.hy)*k;c.hx+=(tx-c.hx)*k;c.g+=((sp?1:0)-c.g)*(1-Math.exp(-dt*5));
      const nod=c.g*(2.6*Math.sin(t*6.1+ph)+1.4*Math.sin(t*9.7+ph*2));
      c.rot('spine_03',[0,1,0],c.hy*.18,1);c.rot('neck_01',[0,1,0],c.hy*.32,1);c.rot('head',[0,1,0],c.hy*.5,1);c.rot('head',[1,0,0],c.hx+nod+10*bow+14*act,1);
      // 말할 때 손짓(물건을 든 팔은 작게)
      const free=/^(rest0|hipr|hipl|soft|bell|ladle|hold)$/.test(A.a)?1:.25,gs=c.g*(14+10*Math.sin(t*3.3+ph))*free;
      if(w==='k')c.rot('lowerarm_l',[1,0,0],-gs,1);
      if(w==='s'){c.rot('lowerarm_l',[1,0,0],-gs,1)}
      if(w==='b'){c.rot('spine_03',[0,1,0],c.g*3*Math.sin(t*1.8),1);c.rot('lowerarm_l',[1,0,0],-gs*.8,1)}
      if(w==='p'){const g2=c.g*(18+12*Math.sin(t*4.1+ph))*free;c.rot('lowerarm_l',[1,0,0],-g2,1);c.rot('spine_03',[0,1,0],c.g*5*Math.sin(t*2.6),1);c.root.position.y=S.y+.035*c.g*Math.abs(Math.sin(t*8.5))}
      if(w==='r'){c.rot('lowerarm_l',[1,0,0],-gs*1.5,1);c.rot('upperarm_l',[1,0,0],-c.g*(10+8*Math.sin(t*2.3))*free,1);c.rot('spine_03',[0,1,0],c.g*4*Math.sin(t*2.6),1)}
      if(w==='d'){c.rot('spine_03',[0,1,0],c.g*3*Math.sin(t*1.6),1);c.rot('lowerarm_l',[1,0,0],-gs*.35,1)}
      if(c.mo){let o=0,rr=0;for(const e of L){if(e.who===w&&e.op&&t>=e.t&&t<e.t+e.d+.1){const q=Math.round((t-e.t)*60);if(q<e.op.length&&e.op[q]>o){o=e.op[q];rr=e.rd[q]}}}c.mo.set(o,rr)}
      c.root.updateMatrixWorld(true);
      // 손에 든 것
      const hn=HOLD[A.a],hp0=HOLD[A.pa];for(const k in PI_)if(k[0]===w&&k.slice(1)!=='crown'&&k.slice(1)!=='sticks')PI_[k].visible=false;
      const useN=A.m>.5?hn:hp0;if(useN&&c.K.B.hand_r){const pr=prop(w,useN);pr.visible=true;const hr=wp(w,'hand_r');
        if(useN==='tray'){const hl=wp(w,'hand_l');pr.position.copy(hr).add(hl).multiplyScalar(.5);pr.position.y+=.04;pr.rotation.set(0,0,0)}
        else{pr.position.copy(hr);const fw=new T.Vector3(Math.sin(c.yaw),0,Math.cos(c.yaw));pr.position.addScaledVector(fw,.05);pr.rotation.set(0,c.yaw,0);
          if(useN==='bell'){pr.position.y-=.04;let sh=0;for(const q of FX)if(q.n==='bell'&&q.w===w){const tt=t-q.t;if(tt>=0&&tt<.6)sh=Math.sin(tt*38)*.5*(1-tt/.6)}pr.rotation.z=sh}
          if(useN==='ladle'){if(A.a==='stir'){pr.rotation.x=Math.PI+.25*Math.sin(t*4.2+ph);pr.rotation.z=.25*Math.cos(t*4.2+ph)}else{pr.rotation.x=.5;let tp=0;for(const q of FX)if(q.n==='tap'&&q.w===w){const tt=t-q.t;if(tt>=-.5&&tt<1.2)tp=sm(-.5,0,tt)*(1-sm(.8,1.2,tt))}pr.rotation.x=.5+1.0*tp}}
          if(useN==='pick'){pr.position.y+=.02}}}
      // 종이 왕관
      const cr=FX.find(q=>q.n==='crown'&&q.w===w);if(cr){const pr=prop(w,'crown');pr.visible=t>=cr.t;if(pr.visible){const hq=new T.Quaternion();c.K.B.head.getWorldQuaternion(hq);const D=hq.multiply(c.hq0),drop=1-sm(0,.3,t-cr.t);pr.quaternion.copy(D);pr.position.copy(wp(w,'head')).add(new T.Vector3(0,(w==='r'?.15:.115)+.25*drop,-.01).applyQuaternion(D))}}
      if(w==='r'&&SEC.sec===5&&c.K.B.pelvis){const pr=prop(w,'sticks');pr.visible=true;pr.position.copy(wp(w,'pelvis')).add(new T.Vector3(-Math.sin(c.yaw)*.13+Math.cos(c.yaw)*.07,-.02,-Math.cos(c.yaw)*.13-Math.sin(c.yaw)*.07));pr.rotation.set(0,c.yaw,0)}else if(PI_[w+'sticks'])PI_[w+'sticks'].visible=false;
    });
    if(C.p.K.dust)C.p.K.dust.visible=C.p.root.visible;
    r.render(sc,cam);g.drawImage(r.domElement,0,0,W,H);
    const stroke=(txt,x,y,sz,col,lw=8)=>{g.font=`900 ${sz}px KR`;const mw=g.measureText(txt).width;if(mw>W-140){sz=Math.floor(sz*(W-140)/mw);g.font=`900 ${sz}px KR`}g.textAlign='center';g.lineJoin='round';g.lineWidth=lw;g.strokeStyle='rgba(0,0,0,.85)';g.strokeText(txt,x,y);g.fillStyle=col;g.fillText(txt,x,y)};
    // 제목·장 제목 카드
    if(t<3.4){const a=sm(0,.4,t)*(1-sm(2.9,3.4,t));g.globalAlpha=a*.5;g.fillStyle='#000';g.fillRect(0,60,W,210);g.globalAlpha=a;stroke('공주님의 분식집',W/2,168,104,'#fff',15);stroke('하루 분식집 · 사장 베스 · 알바 픽시 딥다크',W/2,238,40,'#ffd34a',9);g.globalAlpha=1}
    const tc=t-SEC.ts;
    if(SEC.sec>1&&tc<2.3){if(tc<.3){g.fillStyle=`rgba(255,255,255,${1-sm(0,.3,tc)})`;g.fillRect(0,0,W,H)}
      const a=sm(.05,.3,tc)*(1-sm(1.95,2.3,tc)),s=tc<.3?.7+.3*sm(.05,.3,tc)*1.08:tc<.42?1.08-(tc-.3)/.12*.08:1;g.save();g.translate(W/2,H*.3);g.scale(s,s);g.rotate(-.025);g.globalAlpha=a;
      g.font='900 96px KR';const tw=g.measureText(SEC.title).width;g.fillStyle='#ff5fa8';g.fillRect(-tw/2-70,-78,tw+140,150);g.fillStyle='#fff';g.fillRect(-tw/2-70,72,tw+140,10);
      g.textAlign='center';g.fillStyle='#fff';g.fillText(SEC.title,0,36);g.font='900 44px KR';g.lineWidth=10;g.lineJoin='round';g.strokeStyle='rgba(0,0,0,.85)';g.strokeText('#'+SEC.sec,0,-98);g.fillStyle='#ffd34a';g.fillText('#'+SEC.sec,0,-98);g.restore();g.globalAlpha=1}
    if(t>=3.4&&!(SEC.sec>1&&tc<2.3)){g.font='700 30px KR';g.textAlign='left';const lab='#'+SEC.sec+' '+SEC.title;const wd=g.measureText(lab).width;g.fillStyle='rgba(0,0,0,.45)';g.fillRect(40,40,wd+36,52);g.fillStyle='#fff';g.fillText(lab,58,77)}
    const subs=L.filter(e=>t>=e.t-.05&&t<=e.t+e.d+.35);let la=null;if(subs.length){la=subs[subs.length-1];const [nm,col]=NAME[la.who];g.font='900 34px KR';const nw=g.measureText(nm).width;g.fillStyle=col;g.fillRect(W/2-nw/2-18,H-262,nw+36,48);g.fillStyle='#111';g.textAlign='center';g.fillText(nm,W/2,H-226);
      stroke(la.ko,W/2,H-128,58,'#ffffff',10);stroke(la.en,W/2,H-66,34,'#fff200',7)}
    // 예능 자막(몸을 피해 놓음)
    let capAt=null;
    for(const e of L){const cap=e.cap;if(!cap||t<3.4)continue;const u2=t-e.t-.15;if(u2<0||u2>2.2)continue;if(SEC.sec>1&&tc<2.3)continue;const s=u2<.18?.6+.4*u2/.18*1.15:u2<.3?1.15-(u2-.18)/.12*.15:1;
      const bodies=WS.filter(w=>C[w].root.visible).map(w=>{const a=wp(w,'head');a.y+=.16;a.project(cam);const b2=C[w].K.B.pelvis?wp(w,'pelvis'):C[w].root.position.clone().setY(C[w].hh*.55);b2.project(cam);if(a.z>1)return null;const ax=(a.x+1)/2*W,ay=(1-a.y)/2*H,bx=(b2.x+1)/2*W,by=(1-b2.y)/2*H;const hw=Math.max(60,Math.abs(by-ay)*.42);return [Math.min(ax,bx)-hw,Math.max(ax,bx)+hw,ay-20,by+40]}).filter(Boolean);
      const signs=[];if(GR.back.visible)for(const [x0,x1,y0,y1,zz] of [[-1.75,1.75,2.1,2.7,-1.5],[-3,-2,1.45,2.55,-1.55],[2,3,1.35,2.45,-1.55]]){const a=new T.Vector3(x0,y1,zz).project(cam),b2=new T.Vector3(x1,y0,zz).project(cam);if(a.z>1||b2.z>1)continue;const X0=(Math.min(a.x,b2.x)+1)/2*W,X1=(Math.max(a.x,b2.x)+1)/2*W,Y0=(1-Math.max(a.y,b2.y))/2*H,Y1=(1-Math.min(a.y,b2.y))/2*H;if(X1<0||X0>W||Y1<0||Y0>H)continue;signs.push([X0,X1,Y0,Y1])}
      let fsz=84;g.font='900 84px KR';const mw0=g.measureText(cap).width;if(mw0>W*.6){fsz=Math.floor(84*W*.6/mw0);g.font=`900 ${fsz}px KR`}
      const cw=Math.min(g.measureText(cap).width,W-140)*1.15/2+20,ch=fsz*.74;
      const cand=[[W/2,165],[W*.25,165],[W*.75,165],[W*.15,310],[W*.85,310],[W/2,310],[W*.15,470],[W*.85,470],[W/2,560]];let best=cand[0],bd=-1e9,bs=-1e9,bOn=false;
      for(const [c0x,cy] of cand){const cx=Math.min(Math.max(c0x,cw+30),W-cw-30);let d=1e9;for(const [x0,x1,y0,y1] of bodies){const ex=Math.max(x0-(cx+cw),(cx-cw)-x1),ey=Math.max(y0-(cy+ch),(cy-ch)-y1);d=Math.min(d,ex>0&&ey>0?Math.hypot(ex,ey):Math.max(ex,ey))}if(cy<230&&cx-cw<420)d=Math.min(d,-5);const on=signs.some(([x0,x1,y0,y1])=>cx+cw>x0&&cx-cw<x1&&cy+ch>y0&&cy-ch<y1),sc3=Math.min(d,40)-(on&&d>0?30:0);if(sc3>bs){bs=sc3;bd=d;bOn=on;best=[cx,cy]}}
      capAt={x:best[0],y:best[1],cw,ch,d:bd};
      g.save();g.translate(best[0],best[1]);g.rotate(-.04);g.scale(s,s);if(bOn){g.globalAlpha=.88*(1-sm(1.9,2.2,u2));g.fillStyle='#fff';g.fillRect(-cw/1.15-6,-fsz*.98,2*cw/1.15+12,fsz*1.34)}g.globalAlpha=1-sm(1.9,2.2,u2);stroke(cap,0,0,fsz,'#ff5fa8',14);g.restore()}
    if(t>tl.end-1.2){g.fillStyle=`rgba(0,0,0,${sm(tl.end-1.2,tl.end,t)})`;g.fillRect(0,0,W,H)}
    window.__inf={n:cur.n,who:cur.who,cam:shot.cam,scr:Object.fromEntries(WS.map(w=>[w,C[w].scr])),cap:capAt};
    return cv};
  window.__jpg=(t,sc2)=>{const c=window.__frame(t);if(!sc2||sc2===1)return c.toDataURL('image/jpeg',.9);const c2=document.createElement('canvas');c2.width=Math.round(W*sc2);c2.height=Math.round(H*sc2);c2.getContext('2d').drawImage(c,0,0,c2.width,c2.height);return c2.toDataURL('image/jpeg',.85)};
  window.__lines=L.map(e=>({n:e.n,t:e.t,d:e.d,who:e.who,cam:e.cam,sec:e.sec,ct:e.ct}));
  window.__dbg={li:LIGHTS.map(([o,i])=>o.type[0]+o.color.getHexString()+':'+i.toFixed(3)).join(' '),merr:window.__merr,mo:Object.fromEntries(WS.map(w=>[w,!!C[w].mo])),bones:Object.keys(C.k.K.B).join(' '),KW:KW?KW.len:null,hh:Object.fromEntries(WS.map(w=>[w,+C[w].hh.toFixed(2)]))};
  if(POSES){const names=POSES.split(',');window.__pose=()=>{WS.forEach((w,i)=>{PK[w]=[{t:-1,to:[-2.2+i*.88,1.7,i%2?30:-30],tp:1}];AK[w]=[{t:-1,a:names[i%names.length],cut:1}]});CAMS.a_wide=[[0,1.7,6.3],[0,1.2,1.7],34];for(const e of L)e.cam='a_wide';GR.back.visible=false}}
},[POSE,tl,W,H,process.env.POSES||'']);
const shot=async(t,pre=[.9,.6,.3])=>{for(const d of pre)await p.evaluate(t=>{window.__frame(t)},Math.max(0,t-d));return Buffer.from((await p.evaluate(([t,s])=>window.__jpg(t,s),[t,SCALE])).split(',')[1],'base64')};
if(process.env.DBG){console.log(JSON.stringify(await p.evaluate(()=>window.__dbg)),errs.slice(0,3));await b.close();process.exit(0)}
if(process.env.POSES){await p.evaluate(()=>window.__pose());fs.writeFileSync(OUT,await shot(30));console.log(errs.slice(0,3));await b.close();process.exit(0)}
if(process.env.STILLS){for(const t of process.env.STILLS.split(',').map(Number))fs.writeFileSync(OUT+'_'+t.toFixed(1)+'.jpg',await shot(t));console.log(errs.slice(0,3));await b.close();process.exit(0)}
if(process.env.CHECK||process.env.SHEET){const lines=await p.evaluate(()=>window.__lines),bad=[];let n=0;
  const ONLY=process.env.LINES?new Set(process.env.LINES.split(',').map(Number)):null;
  for(const e of lines){if(ONLY&&!ONLY.has(e.n))continue;const t=e.t+Math.min(e.d*.6,1.4);
    if(process.env.SHEET)fs.writeFileSync(process.env.SHEET+'/'+String(e.n).padStart(3,'0')+'.jpg',await shot(t,[.5,.25]));else await p.evaluate(t=>{window.__frame(t-.3);window.__frame(t)},t);
    const inf=await p.evaluate(()=>window.__inf),ins=Object.keys(inf.scr).filter(w=>inf.scr[w].in),pr=[];
    if(!ins.includes(e.who)&&!/plate|trib|menu|sign|back/.test(e.cam))pr.push('말하는 사람이 화면 밖');
    if(ins.length>5)pr.push('화면에 '+ins.length+'명');if(ins.length<1&&!/plate|trib/.test(e.cam))pr.push('화면에 아무도 없음');
    for(const w of ins){const s=inf.scr[w],hr=95/Math.max(.6,s.d)*(30/(e.fov||32));if(s.y+hr*1.0>H-268&&Math.abs(s.x-W/2)<520)pr.push(w+' 얼굴이 자막 자리(y='+Math.round(s.y)+')');if(s.y<70)pr.push(w+' 머리가 위로 잘림(y='+Math.round(s.y)+')')
      for(const w2 of ins)if(w2!==w&&inf.scr[w2].d<s.d-.25&&Math.hypot(inf.scr[w2].x-s.x,inf.scr[w2].y-s.y)<120/Math.max(.6,inf.scr[w2].d)*1.2)pr.push(w+' 얼굴이 '+w2+'에 가림')}
    if(inf.cap&&inf.cap.d<0)pr.push('분홍 자막이 몸과 겹침('+Math.round(inf.cap.d)+')');
    if(pr.length)bad.push(e.n+' '+e.who+' '+e.cam+': '+pr.join(', '));n++}
  console.log('줄',n,'문제',bad.length);console.log(bad.join('\n'));console.log(errs.slice(0,3));await b.close();process.exit(0)}
const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate',String(fps),'-c:v','mjpeg','-i','-','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p',OUT]);
console.log('빛',await p.evaluate(()=>window.__dbg.li));
const N=Math.round((t1-t0)*fps),st=Date.now();
for(let u=Math.max(0,t0-1.5);u<t0;u+=1/fps)await p.evaluate(t=>{window.__frame(t)},u);   // 조각 이음매에서 고개·입이 튀지 않게 미리 돌림
for(let i=0;i<N;i++){const t=t0+i/fps;const d=await p.evaluate(t=>window.__jpg(t,1),t);if(!ff.stdin.write(Buffer.from(d.split(',')[1],'base64')))await new Promise(r=>ff.stdin.once('drain',r));
  if(i%150===0)console.log(`${i}/${N} ${((Date.now()-st)/1000/(i+1)).toFixed(2)}s/장`)}
ff.stdin.end();await new Promise(r=>ff.on('close',r));console.log('끝',errs.slice(0,3));await b.close()})();
