// 롱폼 예능 '하루 분식집' 10분 1편 "개업 첫날"(2026-12-26, 세션 "분식집 10분 1"). render5.js를 넓힌 것.
// node tools/longform/render5_1.js <timeline.json> <한글글꼴.ttf> <저장.mp4> [시작초] [끝초] [fps]   (대본 tools/longform/ep_bunsik10_1.json)
// 시험: STILLS=초,초(그 시각 그림 jpg) / CUTS=1(카메라가 바뀌는 줄마다 한 장) / CHECK=1(줄마다 자막·얼굴 겹침, 말하는 사람이 화면에 있는지 숫자로) / DBG=1 / PT='{"k":[["upperarm_r",[0,0,1],60,1]]}'(팔 자세 시험)
// 대본 줄에 쓸 수 있는 것: cam(구도. CAMS 이름, c:k 얼굴, t:k,r 둘, o:k>p 어깨 너머), on(보이는 사람), pos{w:[x,z,도]}(자리 바꿈), mv{w:[x,z,도,초]}(걸어감), arm{w:이름}(팔 자세, 이어짐), fx{w:이름}(그 줄 동안 몸짓),
//   set{menu,st,clock:[시,분],wreath,night,tteok,gimbap,slices,onigiri,bagel,pebble,jewel,stick,course}(무대 소품), puff:[x,z](닌자 연기), to(말 거는 상대), look{w:상대|'cam'}, cap(분홍 자막)
const {chromium}=require('playwright'),fs=require('fs'),{spawn}=require('child_process');
const [TL,FONT,OUT,T0='0',T1='',FPS='30']=process.argv.slice(2);const tl=JSON.parse(fs.readFileSync(TL,'utf8'));const SCR=JSON.parse(fs.readFileSync(__dirname+'/ep_bunsik10_1.json','utf8'));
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
await p.evaluate(v=>{window.__LS=v},+(process.env.LS||.74));
await p.evaluate(async([POSE,tl,SCR,W,H,PT])=>{const T=THREE,sc=window.__scene,{QS,kayModel,kayInst,kayWalk,reset}=window.__TA,wk=window.__walker;
  const f=new FontFace('KR','url(/__kr.ttf)');await f.load();document.fonts.add(f);
  for(const o of sc.children)if(!o.isLight)o.visible=false;if(wk.P)wk.P.root.traverse(o=>o.visible=false);
  const LI=sc.children.filter(o=>o.isLight).map(o=>[o,o.intensity]);
  sc.background=new T.Color(0xbfe6ff);sc.fog=null;
  // ── 무대(0.1m 단위) ──
  const G0=new T.Group();G0.scale.setScalar(.1);sc.add(G0);const GR={};let GP=G0;
  const grp=(n,vis=true,par=G0)=>{const g=new T.Group();g.visible=vis;par.add(g);GR[n]=g;return g},into=(g,fn)=>{const o=GP;GP=g;fn();GP=o};
  const M=(c,o={})=>new T.MeshLambertMaterial({color:c,...o}),add=m=>{GP.add(m);return m};
  const B=(w,h,d,c,x,y,z,ry=0)=>{const m=new T.Mesh(new T.BoxGeometry(w,h,d),typeof c==='number'?M(c):c);m.position.set(x,y,z);m.rotation.y=ry;return add(m)};
  const Cy=(r1,r2,h,c,x,y,z,s=16)=>{const m=new T.Mesh(new T.CylinderGeometry(r1,r2,h,s),typeof c==='number'?M(c):c);m.position.set(x,y,z);return add(m)};
  const Sp=(r,c,x,y,z)=>{const m=new T.Mesh(new T.SphereGeometry(r,14,10),typeof c==='number'?M(c):c);m.position.set(x,y,z);return add(m)};
  let sd=7;const rnd=()=>(sd=(sd*16807)%2147483647)/2147483647;
  const vt=(txt,cw,ch,fs,col,cx,cy,cz,Wd,dep)=>{const c=document.createElement('canvas');c.width=cw;c.height=ch;const g=c.getContext('2d');g.fillStyle='#fff';g.font='900 '+fs+'px KR';g.textAlign='center';g.textBaseline='middle';txt.split('|').forEach((t,i,a)=>g.fillText(t,cw/2,ch/2+(i-(a.length-1)/2)*fs*1.2));const d=g.getImageData(0,0,cw,ch).data,px=Wd/cw,pts=[];for(let y=0;y<ch;y++)for(let x=0;x<cw;x++)if(d[(y*cw+x)*4+3]>110)pts.push([x,y]);const im=new T.InstancedMesh(new T.BoxGeometry(px*1.02,px*1.02,dep),M(col),pts.length),o=new T.Object3D();pts.forEach(([x,y],i)=>{o.position.set(cx+(x-cw/2)*px,cy-(y-ch/2)*px,cz+dep/2);o.updateMatrix();im.setMatrixAt(i,o.matrix)});return add(im)};
  const WALL=0xead9bb,WALL2=0xe2cfae,WOOD=0x9a6a40,GLASS=M(0xbfe6f5,{transparent:true,opacity:.22});
  // 바닥·벽·천장(방 x ±4.3m, z -1.65~6.6m)
  for(let i=-6;i<6;i++)for(let j=0;j<12;j++)B(6.9,.3,6.9,(i+j)&1?0xaaa192:0x90866f,i*7+3.5,.15,j*7-13.5);
  B(90,42,1,WALL,0,21,-16.5);B(1,42,84,WALL2,-43,21,24.5);B(1,42,84,0x9a8c7a,43,21,24.5);B(90,1,84,0xdccfb6,0,38,24.5);
  for(let i=-1;i<=7;i++)B(88,.6,.8,0xa57b4f,0,37.3,i*9);B(90,1.6,1.2,WOOD,0,.8,-15.9);B(1.2,1.6,84,WOOD,-42.4,.8,24.5);B(1.2,1.6,84,WOOD,42.4,.8,24.5);
  // 앞벽: 문(왼쪽)과 큰 창
  B(9,42,1,WALL2,-38.5,21,66);B(11,16,1,WALL2,-28.5,30,66);B(9,42,1,WALL2,-18.5,21,66);B(50,9,1,WALL2,11,4.5,66);B(50,10,1,WALL2,11,33,66);B(7,42,1,WALL2,39.5,21,66);
  B(50,19,.3,GLASS,11,18.5,66);for(const x of [-14,11,36])B(.8,19,1.4,WOOD,x,18.5,66);for(const y of [9,28])B(51,.8,1.4,WOOD,11,y,66);
  B(.8,22,1.4,WOOD,-34,11,66);B(.8,22,1.4,WOOD,-23,11,66);B(11.8,.8,1.4,WOOD,-28.5,22.2,66);
  {const dg=new T.Group();dg.position.set(-34,0,65.4);dg.rotation.y=1.35;G0.add(dg);into(dg,()=>{B(10.4,20.6,.3,GLASS,5.3,10.9,0);B(10.6,.8,.6,WOOD,5.3,21.3,0);B(10.6,.8,.6,WOOD,5.3,.6,0);B(.8,21,.6,WOOD,.4,10.9,0);B(.8,21,.6,WOOD,10.4,10.9,0);B(.4,3,1.2,0xd8b24a,9.2,10.5,0)})}
  Cy(.9,.5,1.1,0xe0b030,-28.5,23.6,64.4,12);Sp(.35,0xb8860b,-28.5,22.8,64.4);B(10,.2,6,0x7a5a3a,-28.5,.35,61);
  // 밖: 인도·차도·건물·나무·가로등
  B(160,.3,26,0xcfcfcf,0,-.05,80);B(160,.3,40,0x4d5258,0,-.1,113);for(let i=-3;i<=3;i++)B(8,.32,.8,0xf2f2f2,i*22,-.08,113);
  const BW=M(0xffe9a0,{emissive:0x000000});
  [[-60,34,0xd98f7a],[-30,46,0x8fb0c8],[2,38,0xe0c58a],[34,52,0x9bbf9b],[66,40,0xc9a0c8]].forEach(([x,h,c])=>{B(30,h,14,c,x,h/2,142);for(let r=0;r<Math.floor(h/9);r++)for(let k=-1;k<=1;k++)B(4,4.5,.4,BW,x+k*8,7+r*9,134.8)});
  Cy(.8,1,10,0x7a5230,24,5,78,8);Sp(5,0x5fae5a,24,13,78);Sp(3.6,0x74c06a,27,16,77);Sp(3.4,0x4f9a4c,21,15.5,79);
  Cy(.35,.45,26,0x444444,-6,13,76,8);const LAMP=M(0xfff2c0,{emissive:0x000000});Sp(1.3,LAMP,-6,26.6,76);
  // 뒷벽: 간판·메뉴판·상태판·시계
  B(38,6.2,1,0x7a1a14,0,29,-15.9);B(37,5.4,1.6,0xd23a2a,0,29,-15.2);vt('하루 분식집',600,90,74,0xfff2c8,0,29,-14.4,34,.7);
  B(14,17,.8,0x6b4a2a,-28,17,-15.9);B(13,16,1,0x2d2d2d,-28,17,-15.6);
  const MENU=['메뉴|떡볶이 4|김밥 3|어묵 2|라면 4','메뉴|떡볶이 4|김밥 3|어묵 2|요정떡볶이 5','메뉴|볶이 2|밥 1|꼬치 0|요정떡볶이 ?','새 메뉴|주먹밥볶이 4|베이글볶이 4|요정스페셜 5|꼬치 0','내일의 메뉴|컵케이크|시나몬롤|베이글|마카롱|주먹밥'];
  MENU.forEach((m,i)=>into(grp('menu'+i,i===0),()=>vt(m,190,230,m.split('|').length>5?25:27,i===4?0xffc0dc:0xffe9a8,-28,17,-15.1,12.4,.35)));
  B(14,17,.8,0x6b4a2a,28,17,-15.9);B(13,16,1,0x1f6f4a,28,17,-15.6);
  ['준비 중','영업 중','재료|소진','영업 끝'].forEach((m,i)=>into(grp('st'+i,i===0),()=>vt(m,150,190,m.includes('|')?52:40,0xffffff,28,17,-15.1,12,.45)));
  {const c=Cy(3,3,.6,0xfdfdf5,39,30,-15.6,28);c.rotation.x=Math.PI/2;const r2=Cy(3.3,3.3,.5,0x333333,39,30,-15.8,28);r2.rotation.x=Math.PI/2;for(let i=0;i<12;i++){const a=i*Math.PI/6;B(.25,.7,.2,0x333333,39+2.5*Math.sin(a),30+2.5*Math.cos(a),-15.2).rotation.z=-a}
    const hh=grp('ch');hh.position.set(39,30,-15.1);into(hh,()=>B(.4,1.7,.2,0x222222,0,.85,0));const mh=grp('cm');mh.position.set(39,30,-15);into(mh,()=>B(.25,2.5,.2,0xd23a2a,0,1.25,0))}
  // 주방: 작업대·선반·냄비·밥솥·냉장고·김(steam)
  B(56,8.5,6,0xd8d2c6,2,4.25,-13);B(57,.5,6.6,0x8a8f96,2,8.75,-13);B(30,1,5,0xb08a60,0,23.5,-13.6);for(const x of [-10,-3,4,11])Cy(1.8,1.8,2.6,0x9aa0a8,x,25.3,-13.6,16);
  Cy(3.4,3.4,4,0x8a9098,20,11,-13,22);Cy(3.5,3.5,.3,0x6f757c,20,13.1,-13,22);B(1.4,.5,.6,0x333333,16,12,-13);B(1.4,.5,.6,0x333333,24,12,-13);
  const STEAM=[];for(let i=0;i<5;i++){const s=Sp(1.1,M(0xffffff,{transparent:true,opacity:.35}),20,14,-13);STEAM.push(s)}
  Cy(2.2,2.2,3,0xf4f4f4,-8,10.5,-13,18);Sp(2.2,0xf4f4f4,-8,12,-13).scale.y=.5;B(1.2,.5,.3,0xd23a2a,-8,10.2,-10.8);
  B(9,19,7,0xcfd6dc,-37,9.5,-12);B(.3,6,.6,0x8a8f96,-33.2,12,-8.6);B(8.8,.2,.3,0x9aa0a8,-37,11.5,-8.45);
  // 카운터와 음식
  B(40,8,5,0xd94a4a,0,4,6);B(41,.6,6,0xf4efe6,0,8.3,6);
  Cy(4,4,.8,0x333333,-10,9.0,6.5,28);Cy(3.6,3.6,.4,0xd0331d,-10,9.5,6.5,28);
  into(grp('tteok'),()=>{for(let i=0;i<18;i++){const m=Cy(.22,.22,1.4,0xf06a3a,-10+(rnd()-.5)*5,9.8,6.5+(rnd()-.5)*5,8);m.rotation.z=Math.PI/2;m.rotation.y=rnd()*3}});
  B(7,.4,4.2,0xe0c090,6,8.8,5.6);
  into(grp('gimbap'),()=>{for(let i=0;i<6;i++){const x=3.4+i*1.05;const m=Cy(.6,.6,.7,0x1a1a1a,x,9.6,5.6,16);m.rotation.z=Math.PI/2;const f2=Cy(.45,.45,.75,0xf4f0e0,x,9.6,5.6,16);f2.rotation.z=Math.PI/2;const y=Cy(.15,.15,.8,0xffc830,x,9.65,5.6,8);y.rotation.z=Math.PI/2}});
  into(grp('slices',false),()=>{for(let i=0;i<110;i++){const x=1.5+rnd()*9.5,z=3.9+rnd()*4,y=9.05+i*.006;Cy(.6,.6,.05,0x1a1a1a,x,y,z,12);Cy(.46,.46,.06,0xf4f0e0,x,y+.01,z,12);Cy(.15,.15,.07,0xffc830,x+.05,y+.02,z,8)}});
  into(grp('fish'),()=>{for(let i=0;i<4;i++){Cy(.08,.08,5,0xd9b98a,-18+i*1.3,11,7.5,6);for(let k=0;k<3;k++){const fc=B(1,.9,.25,0xe8c47a,-18+i*1.3,9.6+k*1.1,7.5);fc.rotation.z=.3*(k-1)}}});
  into(grp('sticks',false),()=>{for(let i=0;i<4;i++)Cy(.08,.08,5,0xd9b98a,-18+i*1.3,11,7.5,6)});
  into(grp('onigiri',false),()=>{for(let i=0;i<4;i++){const x=-3+i*2,m=new T.Mesh(new T.CylinderGeometry(1,1,.8,3),M(0xfafafa));m.position.set(x,9.5,7);m.rotation.x=Math.PI/2;m.rotation.y=Math.PI/6;add(m);B(1,.7,.9,0x1a1a1a,x,9.0,7)}});
  into(grp('bagel',false),()=>{for(let i=0;i<3;i++){const m=new T.Mesh(new T.TorusGeometry(.75,.36,8,16),M(0xd9a55a));m.position.set(-4+i*2.1,9.1,4.8);m.rotation.x=Math.PI/2;add(m)}});
  B(3.6,2.2,3.2,0x333a44,18.2,9.7,6);{const s=B(3,1.8,.3,0x9fe0c0,18.2,11.6,5.2);s.rotation.x=.35}
  Cy(.9,.8,2,M(0xdff3f7,{transparent:true,opacity:.45}),12.9,9.6,6.6,14);
  into(grp('pebble',false),()=>{[[12.6,7.1],[13.4,7.5],[13.9,6.9]].forEach(([x,z],i)=>{Sp(.62,[0x8fa6b8,0xb9c7d2,0x9fb7a8][i],x+1.9,9.0+i*.02,z+.1).scale.y=.6})});
  into(grp('jewel',false),()=>{const m=new T.Mesh(new T.OctahedronGeometry(.8),M(0xff8ad8,{emissive:0x7a2060}));m.position.set(14.6,9.3,5);add(m)});
  into(grp('stick',false),()=>{const m=Cy(.1,.1,5,0xd9b98a,11,8.8,7.6,6);m.rotation.z=Math.PI/2});
  const stool=(x,z,h)=>{Cy(1.8,1.8,.6,0xf29bb5,x,h-.3,z,20);Cy(.25,.35,h-.6,0xcccccc,x,(h-.6)/2,z,8)};for(const x of [-16,0,16])stool(x,12,6.5);
  const BULB=M(0xfff2c0,{emissive:0xffd77a});
  for(const [x,z] of [[-14,2],[0,2],[14,2],[28,36]]){Cy(.1,.1,6,0x333333,x,35,z,6);const sh=new T.Mesh(new T.ConeGeometry(2.4,2.2,20,1,true),M(0x2f5d50,{side:T.DoubleSide}));sh.position.set(x,31.2,z);add(sh);Sp(.9,BULB,x,30.4,z)}
  // 서서 먹는 탁자 두 개, 물(정수기)과 '물은 셀프'
  for(const [x,z] of [[26,30],[29,49]]){Cy(4.6,4.6,.5,0xf4efe6,x,10.5,z,24);Cy(.5,.7,10.2,0x555566,x,5.1,z,8);Cy(2.6,2.6,.3,0x555566,x,.45,z,16)}
  into(grp('course',false),()=>{Cy(2.4,2,.3,0xffffff,26,10.95,30,20);const m=Cy(.6,.6,.7,0x1a1a1a,26,11.45,30,16);const f2=Cy(.45,.45,.75,0xf4f0e0,26,11.45,30,16);Cy(.15,.15,.8,0xffc830,26,11.5,30,8)});
  into(grp('cashbox',false),()=>{B(3.6,1.4,2.6,0x333a44,23,11.5,30);B(3.2,.2,2.2,0x9fe0c0,23,12.3,30)});
  into(grp('tpebble',false),()=>{[[21,28.2],[21.9,27.6],[22.6,28.4]].forEach(([x,z],i)=>{Sp(.62,[0x8fa6b8,0xb9c7d2,0x9fb7a8][i],x,11.1,z).scale.y=.6})});
  into(grp('tjewel',false),()=>{const m=new T.Mesh(new T.OctahedronGeometry(.8),M(0xff8ad8,{emissive:0x7a2060}));m.position.set(21.2,11.6,31.6);add(m)});
  into(grp('tstick',false),()=>{const m=Cy(.12,.12,5.5,0xd9b98a,22.6,10.95,32.6,6);m.rotation.z=Math.PI/2;m.rotation.y=.5});
  B(3.6,11,3.6,0xf7f7f7,40.6,5.5,14);Cy(1.6,1.6,4.2,M(0x8fd0f0,{transparent:true,opacity:.6}),40.6,13.1,14,14);B(.3,1.2,1.2,0x3a8fd0,38.7,8,14);
  {const g2=new T.Group();g2.position.set(42.3,21,14);g2.rotation.y=-Math.PI/2;G0.add(g2);into(g2,()=>{B(11,6,.4,0xffffff,0,0,-.1);B(11.6,6.6,.3,0x2a6fb0,0,0,-.3);vt('물은 셀프',220,90,44,0x2a6fb0,0,0,.1,10,.3)})}
  {const g2=new T.Group();g2.position.set(-42.3,20,18);g2.rotation.y=Math.PI/2;G0.add(g2);into(g2,()=>{B(15,8,.4,0xfff6d8,0,0,-.1);B(15.6,8.6,.3,0xd23a2a,0,0,-.3);vt('오늘의 추천|전부',260,130,44,0xd23a2a,0,0,.1,13,.3)})}
  // 화환(문 옆 왼쪽 벽 앞, 방 안쪽을 봄)
  {const g2=grp('wreath',false);g2.position.set(-11.5,0,61.5);g2.rotation.y=Math.PI;into(g2,()=>{for(const sx of [-1,1]){const l=Cy(.25,.25,22,0x3d7a3d,sx*3.2,10.6,-1.5,6);l.rotation.z=sx*.14}const l3=Cy(.25,.25,21,0x3d7a3d,0,10,-4,6);l3.rotation.x=-.2;
      const disc=(cy,R,cols)=>{Cy(R+.6,R+.6,.5,0x2f6b3a,0,cy,-.2,24).rotation.x=Math.PI/2;for(let i=0;i<Math.round(R*5);i++){const a=i/Math.round(R*5)*6.283;Sp(.95,cols[i%cols.length],R*Math.sin(a),cy+R*Math.cos(a),.4)}for(let i=0;i<Math.round(R*2.6);i++){const a=i/Math.round(R*2.6)*6.283+.3;Sp(.9,cols[(i+1)%cols.length],R*.55*Math.sin(a),cy+R*.55*Math.cos(a),.7)}Sp(1.2,0xffd34a,0,cy,.9)};
      disc(17.5,4.6,[0xff7aa8,0xffffff,0xff4a6a]);disc(8.6,3.4,[0xffe36a,0xffffff,0xff9a3a]);
      B(2.6,15,.15,0xffffff,-3.4,8.2,1.6);B(2.6,15,.15,0xffffff,3.4,8.2,1.6);vt('축|개|업',40,230,34,0xd23a2a,-3.4,10.2,1.7,2.6,.12);vt('도|련|님|화|이|팅',40,260,34,0x222222,3.4,8.4,1.7,2.4,.12)})}
  // 닌자 연기
  const PUFF=[];for(let i=0;i<9;i++){const s=new T.Mesh(new T.SphereGeometry(1,10,8),M(0xd8d8e0,{transparent:true,opacity:.8}));s.visible=false;sc.add(s);PUFF.push(s)}
  const amb=new T.AmbientLight(0xffffff,.05),dl=new T.DirectionalLight(0xfff2dc,.25);dl.position.set(-6,10,8);sc.add(amb,dl,dl.target);
  const nl=new T.PointLight(0xffc070,0,9);nl.position.set(0,2.9,1.2);sc.add(nl);
  // ── 인물 ──
  const WS=['k','s','r','p','b','d'];
  const CH={k:'kay',s:'ember',b:'bess',p:'pixie',r:'blackred',d:'deepdark'},FIT={k:'tee',s:'coat',b:'dress'};
  const C={};
  for(const w of WS){QS.set('char',CH[w]);if(FIT[w])QS.set('fit',FIT[w]);else QS.delete('fit');reset();const _r=Math.random;Math.random=()=>0;const Mo=await kayModel();Math.random=_r;
    const {root,K}=kayInst(Mo);root.position.set(0,.03,0);sc.add(root);kayWalk(K,0,0);
    C[w]={root,K,base:null,hy:0,hx:0,g:0,y0:.03,hh:0,yaw:0,x:0,z:0,ch:CH[w]};
    const rot=(bn,ax,dg,wd)=>{const bo=K.B[bn];if(!bo)return;const R=new T.Quaternion().setFromAxisAngle(new T.Vector3(...ax),dg*Math.PI/180);if(wd){root.updateMatrixWorld(true);const Pw=new T.Quaternion(),Gw=new T.Quaternion();bo.parent.getWorldQuaternion(Pw);K.g2.getWorldQuaternion(Gw);const Rw=Gw.clone().multiply(R).multiply(Gw.clone().invert());bo.quaternion.premultiply(Pw.clone().invert().multiply(Rw).multiply(Pw))}else bo.quaternion.premultiply(R)};
    C[w].rot=rot;for(const [bn,ax,dg,wd] of (POSE[CH[w]]||[]))if(!/arm/.test(bn))rot(bn,ax,dg,wd);
    root.updateMatrixWorld(true);{const v=new T.Vector3();K.B.head.getWorldPosition(v);C[w].hh=v.y-root.position.y}
    C[w].base=Object.fromEntries(Object.entries(K.B).map(([n,bo])=>[n,bo.quaternion.clone()]));
    const bodyN=Mo.meshes.find(m=>m.name==='body').pos.length;let bg=null;root.traverse(o=>{if(o.isSkinnedMesh&&o.geometry.attributes.position.count===bodyN)bg=o.geometry});
    if(bg){try{C[w].mo=Mouth.setup(Mo,bg,K.B.head,{id:CH[w]})}catch(e){(window.__merr=window.__merr||[]).push(w+':'+e.message)}}
  }
  window.requestAnimationFrame=()=>0;
  const r=window.__R;r.setSize(W,H,false);const cam=new T.PerspectiveCamera(42,W/H,.05,300);
  const cv=document.createElement('canvas');cv.width=W;cv.height=H;const g=cv.getContext('2d');
  // ── 대본·상태 ──
  const SM={};let secN=0;for(const x of SCR){if(x.sec)SM['s'+x.sec]=x;else if(x.n)SM[x.n]=x}
  const L=tl.L.map(e=>Object.assign(e,e.sec?SM['s'+e.sec]:SM[e.n]||{}));
  for(const e of L)if(e.F){const q=Mouth.track(e.F,60,.8);e.op=q.open;e.rd=q.round}
  {const S={on:'krs',pos:{},arm:{},set:{menu:0,st:0,clock:[10,0],wreath:0,night:0,tteok:1,gimbap:1,slices:0,onigiri:0,bagel:0,pebble:0,jewel:0,stick:0,course:0,fish:1},cam:'front',sec:0,title:''};
    for(const e of L){if(e.sec){S.sec=e.sec;S.title=e.title;S.time=e.time}if(e.on)S.on=e.on;e.mvs={};
      Object.assign(S.pos,e.pos||{});
      for(const w in (e.mv||{})){const a=e.mv[w];e.mvs[w]={from:(S.pos[w]||[a[0],a[1],a[2]]).slice(),to:a.slice(0,3),dur:a[3]||1.5};S.pos[w]=a.slice(0,3)}Object.assign(S.arm,e.arm||{});Object.assign(S.set,e.set||{});if(e.cam)S.cam=e.cam;
      e.S=JSON.parse(JSON.stringify(S))}}
  const NAME={k:['케이','#3ad6a8'],s:['세리나','#ff4a4a'],b:['베스','#ff8ad8'],p:['픽시','#bfeaff'],r:['블랙레이','#ff7a3a'],d:['딥다크','#b98aff']};
  // 고정 구도 [카메라, 보는 곳, 화각]
  const CAMS={front:[[.2,1.62,4.7],[.2,1.25,.4],46],frontL:[[-1.6,1.6,3.9],[-.6,1.3,.3],40],frontR:[[1.8,1.6,3.9],[.6,1.3,.3],40],
    side:[[3.2,1.65,2.6],[-1.2,1.25,.7],38],side2:[[-3.2,1.65,2.6],[1.2,1.25,.7],38],rear:[[2.1,1.9,-1.25],[-.4,1.25,1.7],52],rear2:[[-2.3,1.9,-1.2],[.6,1.25,1.9],52],
    crisis:[[-.95,1.6,2.6],[-2.75,1.25,-.25],44],crisis2:[[-4.05,1.7,1.7],[-2.3,1.25,-.3],46],closing:[[-1.0,1.6,3.0],[3.0,1.15,3.0],46],closingL:[[-.3,1.6,3.6],[3.0,1.2,2.2],38],closingR:[[-.3,1.6,2.4],[3.0,1.2,3.9],38],tableTop:[[.9,1.75,3.0],[2.3,.95,3.0],30],
    meet:[[.1,1.55,6.1],[.1,1.2,2.0],40],door:[[1.6,1.6,2.6],[-2.6,1.25,5.9],40],doorIn:[[-.3,1.55,3.0],[-2.9,1.3,5.6],36],wr_read:[[-1.05,1.7,2.3],[-1.2,1.25,6.2],40],wr_front:[[1.25,1.6,6.35],[-.75,1.3,4.4],50],
    tables:[[-.5,1.55,3.0],[2.9,1.2,3.0],42],tables2:[[.8,1.6,.95],[2.9,1.2,3.4],42],room:[[-2.3,2.4,6.1],[1.0,1.0,.5],54],room2:[[3.7,2.4,6.1],[-1.0,1.0,.8],54],
    sign:[[0,2.2,3.2],[0,2.85,-1.5],30],menu:[[-2.1,2.95,.65],[-2.7,1.72,-1.5],44],board:[[2.3,1.75,1.6],[2.8,1.7,-1.5],30],self:[[2.95,1.95,1.25],[4.2,1.95,1.4],56],
    counterTop:[[1.4,1.5,1.75],[1.45,.9,.68],32],boardTop:[[.6,1.55,1.9],[.6,.72,.55],32],reg:[[1.5,1.6,2.4],[1.5,1.15,.5],34],close:[[0,1.6,3.6],[0,1.3,1.2],36]};
  const sm=(a,b,x)=>{x=Math.min(1,Math.max(0,(x-a)/(b-a)));return x*x*(3-2*x)};
  const wp=(w,bn)=>{const v=new T.Vector3();C[w].K.B[bn].getWorldPosition(v);return v};
  const R=(a,b)=>{const v=Math.sin(a*12.9898+b*78.233)*43758.5453;return v-Math.floor(v)};
  const face=(S,w)=>{const q=S.pos[w]||[0,0,0];return new T.Vector3(q[0],C[w].y0+C[w].hh+.08,q[1])},fdir=(S,w)=>{const a=((S.pos[w]||[0,0,0])[2])*Math.PI/180;return new T.Vector3(Math.sin(a),0,Math.cos(a))};
  const camOf=(S)=>{const s=S.cam;if(CAMS[s])return CAMS[s];const [k,a,b,c]=s.split(':');
    if(k==='c'){const hp=face(S,a),ang=(b===undefined||b===''?18:+b)*Math.PI/180,dist=+c||1.5,d=fdir(S,a).applyAxisAngle(new T.Vector3(0,1,0),ang);return [[hp.x+d.x*dist,hp.y+.02,hp.z+d.z*dist],[hp.x,hp.y-.14,hp.z],30]}
    if(k==='t'){const ws=a.split(','),hs=ws.map(w=>face(S,w)),mid=hs.reduce((u,v)=>u.add(v),new T.Vector3()).multiplyScalar(1/hs.length);let sep=0;for(const h of hs)sep=Math.max(sep,h.distanceTo(mid)*2);
      const ax=hs[hs.length-1].clone().sub(hs[0]).setY(0).normalize(),n=new T.Vector3(-ax.z,0,ax.x),fs2=ws.map(w=>fdir(S,w)).reduce((u,v)=>u.add(v),new T.Vector3());let sg=n.dot(fs2);if(Math.abs(sg)<.25)sg=n.dot(new T.Vector3(0-mid.x,0,3-mid.z));if(sg<0)n.multiplyScalar(-1);if(b==='-')n.multiplyScalar(-1);
      const dist=(+c||1.75)+sep*.95;return [[mid.x+n.x*dist+ax.x*.25,mid.y+.06,mid.z+n.z*dist+ax.z*.25],[mid.x,mid.y-.2,mid.z],34]}
    if(k==='o'){const [x,y]=a.split('>'),ha=face(S,x),hb=face(S,y),d=hb.clone().sub(ha).setY(0).normalize(),pp=new T.Vector3(-d.z,0,d.x).multiplyScalar(b==='-'?-.42:.42);return [[ha.x-d.x*.95+pp.x,ha.y+.14,ha.z-d.z*.95+pp.z],[hb.x,hb.y-.12,hb.z],36]}
    return CAMS.front};
  // 팔 자세(이어지는 것). 값은 PT 시험으로 맞춤
  const ARMS={
    stir:(c,t)=>{const a=Math.sin(t*3.2);c.rot('upperarm_l',[1,0,0],-34,1);c.rot('lowerarm_l',[1,0,0],-52,1);c.rot('upperarm_r',[1,0,0],-40+6*a,1);c.rot('lowerarm_r',[1,0,0],-50-8*Math.cos(t*3.2),1)},
    cross:(c)=>{c.rot('upperarm_r',[1,0,0],-28,1);c.rot('lowerarm_r',[1,0,0],-62,1);c.rot('lowerarm_r',[0,1,0],68,1);c.rot('upperarm_l',[1,0,0],-20,1);c.rot('lowerarm_l',[1,0,0],-62,1);c.rot('lowerarm_l',[0,1,0],-68,1)},
    chop:(c,t)=>{const a=Math.abs(Math.sin(t*9));c.rot('upperarm_r',[1,0,0],-30,1);c.rot('lowerarm_r',[1,0,0],-45-40*a,1);c.rot('upperarm_l',[1,0,0],-30,1);c.rot('lowerarm_l',[1,0,0],-50,1)},
    chopfast:(c,t)=>{const a=Math.abs(Math.sin(t*26));c.rot('upperarm_r',[1,0,0],-30,1);c.rot('lowerarm_r',[1,0,0],-45-45*a,1);c.rot('upperarm_l',[1,0,0],-30,1);c.rot('lowerarm_l',[1,0,0],-50,1);c.rot('spine_03',[0,1,0],3*Math.sin(t*13),1)},
    carry:(c)=>{c.rot('upperarm_r',[1,0,0],-12,1);c.rot('lowerarm_r',[1,0,0],-80,1);c.rot('upperarm_l',[1,0,0],-12,1);c.rot('lowerarm_l',[1,0,0],-80,1)},
    count:(c,t)=>{const a=Math.sin(t*5);c.rot('upperarm_r',[1,0,0],-25,1);c.rot('lowerarm_r',[1,0,0],-60-10*a,1);c.rot('upperarm_l',[1,0,0],-25,1);c.rot('lowerarm_l',[1,0,0],-60+10*a,1);c.rot('lowerarm_l',[0,1,0],-28,1);c.rot('lowerarm_r',[0,1,0],28,1)},
    hip:(c)=>{c.rot('upperarm_r',[0,0,1],-40,0);c.rot('lowerarm_r',[0,0,1],100,0)},
    hips:(c)=>{c.rot('upperarm_r',[0,0,1],-40,0);c.rot('lowerarm_r',[0,0,1],100,0);c.rot('upperarm_l',[0,0,1],40,0);c.rot('lowerarm_l',[0,0,1],-100,0)},
    hold:(c)=>{c.rot('upperarm_l',[1,0,0],-12,1);c.rot('lowerarm_l',[1,0,0],-72,1);c.rot('upperarm_r',[1,0,0],-12,1);c.rot('lowerarm_r',[1,0,0],-72,1);c.rot('lowerarm_l',[0,1,0],-30,1);c.rot('lowerarm_r',[0,1,0],30,1)},
    point:(c)=>{c.rot('upperarm_r',[1,0,0],-78,1);c.rot('lowerarm_r',[1,0,0],-8,1)},
    wave:(c,t)=>{c.rot('upperarm_r',[1,0,0],-150,1);c.rot('lowerarm_r',[0,0,1],18*Math.sin(t*9),1)},
    up:(c,t)=>{c.rot('upperarm_r',[1,0,0],-155,1);c.rot('upperarm_l',[1,0,0],-155,1);c.rot('lowerarm_r',[1,0,0],-10+8*Math.sin(t*8),1);c.rot('lowerarm_l',[1,0,0],-10-8*Math.sin(t*8),1)},
    chin:(c)=>{c.rot('upperarm_r',[1,0,0],-35,1);c.rot('lowerarm_r',[1,0,0],-125,1);c.rot('upperarm_l',[1,0,0],-15,1);c.rot('lowerarm_l',[1,0,0],-85,1)},
    none:()=>{}};
  const DEF_ARM={k:'hip',s:'none',r:'none',p:'none',b:'hold',d:'none'};
  const SIGNS=[[0,2.9,-1.5,1.9,.35,0],[-2.8,1.7,-1.5,.7,.85,0],[2.8,1.7,-1.5,.7,.85,0],[4.2,2.1,1.4,0,.35,.6],[-4.2,2.0,1.8,0,.45,.8],[-1.15,1.0,6.0,.6,1.0,0]];
  const LS=window.__LS||.74;
  // ── 카메라 계획(사용자 규칙: 5~7초마다, 웃음 줄에서만 짧게) ──
  // 여럿 구도를 5초 넘게 유지하고, 분홍 자막이 있는 웃음 줄만 얼굴 가까이. 구도는 다음 5.5초 동안 말하는 사람 얼굴이 보이고(가림·화면 밖 제외) 여러 명이 들어오는 것을 점수로 고름
  const HARD=/^(menu|self|door|tableTop|counterTop|boardTop|wr_read|room|room2|board|sign)$/;
  CAMS.mid=[[-2.6,1.7,3.7],[1.1,1.2,1.2],50];CAMS.mid2=[[3.7,1.75,4.7],[0,1.15,.9],46];CAMS.meetL=[[-1.5,1.6,5.0],[.2,1.25,2.0],42];CAMS.meetR=[[2.6,1.6,5.0],[-.1,1.25,2.0],42];CAMS.backD=[[4.0,1.8,1.2],[2.2,1.2,4.2],50];CAMS.corner=[[.4,1.7,6.2],[2.9,1.2,2.4],44];CAMS.wide34=[[-3.4,1.7,5.4],[2.6,1.15,2.6],44];
  const GRP=['front','frontL','frontR','side','side2','rear','rear2','meet','meetL','meetR','doorIn','wr_front','tables','tables2','crisis','crisis2','closing','closingL','closingR','mid','mid2','wide34','backD','corner'];
  const pc=new T.PerspectiveCamera(42,W/H,.05,300);
  const see=(S,ct,w)=>{const [p0,l0,f0]=ct;pc.fov=f0;pc.updateProjectionMatrix();pc.position.set(...p0);pc.lookAt(...l0);pc.updateMatrixWorld();const hp=face(S,w),v=hp.clone().project(pc);if(v.z>1)return 0;const x=(v.x+1)/2,y=(1-v.y)/2;if(x<.07||x>.93||y<.05||y>.7)return 0;const d0=hp.distanceTo(pc.position);
    for(const o of S.on){if(o===w)continue;const h=face(S,o),dq=h.distanceTo(pc.position);if(dq>=d0-.1)continue;if(dq<.55&&Math.abs(h.clone().project(pc).x)<1.2)return 0;const a=h.clone();a.y+=.18;const q=h.clone();q.y-=.95;const pa=a.project(pc),pq=q.project(pc),ph2=h.clone().project(pc);const hw=.24/(dq*Math.tan(f0*Math.PI/360)*(W/H));if(ph2.z<1&&Math.abs(v.x-ph2.x)<hw+.02&&v.y<pa.y&&v.y>pq.y)return 0}
    const dir=pc.position.clone().sub(hp).setY(0).normalize(),fc=fdir(S,w).dot(dir),sz=.25/(d0*2*Math.tan(f0*Math.PI/360));return (.35+.65*Math.min(1,Math.max(0,.45+.75*fc)))*Math.min(1,sz/.085)};
  const okCam=(S,ct)=>{const [x,y,z]=ct[0];if(Math.abs(x)>4.15||z<-1.5||z>6.45)return false;for(const w of S.on){const q=S.pos[w];if(q&&Math.hypot(q[0]-x,q[1]-z)<.62)return false}return true};
  {let cut=0,cc=null,kind='',lastG='';const key=S=>JSON.stringify([S.on,S.pos]);let bk='';
    L.forEach((e,i)=>{const S=e.S,want=S.cam,own=e.sec||e.cam,sp0=e.who?e.who[0]:null,t0=e.t;let pick=null,k2='g';
      const T_=(c)=>camOf({...S,cam:c});
      const close=(w,b,c)=>{for(const a of [b===undefined||b===''?18:+b,-18,35,-35,0,50,-50]){const cn='c:'+w+':'+a+(c?':'+c:'');const ct=T_(cn);if((c&&a===+b)||(okCam(S,ct)&&see(S,ct,w)>0))return cn}return null};
      const best=()=>{const ls=L.slice(i).filter(x=>x.who&&x.t<t0+5.5&&x.S.on===S.on&&JSON.stringify(x.S.pos)===JSON.stringify(S.pos)).slice(0,5);const prev=L.slice(0,i).reverse().find(x=>x.who&&x.who[0]!==sp0&&S.on.includes(x.who[0]));
        const cs=GRP.slice();if(own&&!/^c:/.test(want)&&!HARD.test(want))cs.push(want);if(sp0&&prev&&S.pos[sp0]&&S.pos[prev.who[0]]&&Math.hypot(S.pos[sp0][0]-S.pos[prev.who[0]][0],S.pos[sp0][1]-S.pos[prev.who[0]][1])<1.7)cs.push('t:'+sp0+','+prev.who[0],'t:'+sp0+','+prev.who[0]+':-');
        let b=null,bs=-9;for(const c of cs){const ct=T_(c);if(!okCam(S,ct))continue;let v=0;ls.forEach((x,j)=>{for(const w of (x.who.length>1?x.who:[x.who[0]]))v+=(j===0?1.6:1)*(see(S,ct,w)||(j===0?-1.2:-.25))/x.who.length});let n=0;for(const w of S.on)if(see(S,ct,w)>0)n++;v=v/Math.max(1,ls.length+.6)+.13*Math.min(n,4)+(c===want&&own?.25:0)-(c===lastG?.22:0)-(n<2?.3:0);if(v>bs){bs=v;b=c}}return b};
      const moved=key(S)!==bk;bk=key(S);
      const curBad=!cc||(sp0&&e.who.length===1&&!e.off&&see(S,T_(cc),sp0)===0)||!okCam(S,T_(cc));
      const punch=/^c:/.test(want)&&e.cam&&(e.cap||e.hard)&&(e.d>1||e.hard);
      if(e.sec||(e.cam&&(HARD.test(want)||!e.who))){pick=/^c:/.test(want)?(close(...want.split(':').slice(1))||best()):want;k2='h'}
      else if(e.hard||(punch&&(t0-cut>=4.6||kind==='h'&&t0-cut>=2))){pick=close(...want.split(':').slice(1));k2='c';if(!pick){pick=best();k2='g'}}
      else if(kind==='c'||kind==='h'||curBad||t0-cut>=5.4||(moved&&t0-cut>2)){pick=(kind==='c'&&cc&&cc.split(':')[1]===sp0&&t0-cut<3.5&&!curBad)?cc:best();k2=pick===cc?kind:'g'}
      else pick=cc;
      if(!pick)pick=best()||want;
      if(pick!==cc){cc=pick;cut=t0;kind=k2;if(k2==='g')lastG=pick}
      S.cam=cc;e.ct=cut})}
  let last=-1;const PT0=PT?JSON.parse(PT):null;
  const applyStage=(S,t)=>{const st=S.set;for(let i=0;i<5;i++)GR['menu'+i].visible=st.menu===i;for(let i=0;i<4;i++)GR['st'+i].visible=st.st===i;
    for(const k of ['wreath','tteok','gimbap','slices','onigiri','bagel','pebble','jewel','stick','course','fish','cashbox','tpebble','tjewel','tstick'])GR[k].visible=!!st[k];GR.sticks.visible=!st.fish;
    const [hh,mm]=st.clock;GR.ch.rotation.z=-((hh%12)+mm/60)/12*6.2832;GR.cm.rotation.z=-mm/60*6.2832;
    const n=st.night||0;sc.background.setRGB(.749+(.07-.749)*n,.902+(.09-.902)*n,1+(.2-1)*n);for(const [o,i0] of LI)o.intensity=i0*LS*(1-.42*n);amb.intensity=.05;dl.intensity=.25*(1-.6*n);nl.intensity=.9*n;
    BW.emissive.setHex(n>.5?0xcc9a30:0);LAMP.emissive.setHex(n>.5?0xffd77a:0);
    STEAM.forEach((s,i)=>{const u=((t*.35+i/5)%1);s.position.set(20+Math.sin(i*2.1+t)*.6,13.5+u*7,-13);s.scale.setScalar(.6+u*1.2);s.material.opacity=.4*(1-u)})};
  window.__frame=(t)=>{const dt=last<0?1/30:Math.min(.1,Math.max(0,t-last));last=t;
    const cur=L.filter(e=>e.t<=t+.05).pop()||L[0],S=cur.S,vis=S.on;
    const speaking=w=>L.some(e=>e.who&&e.who.includes(w)&&t>=e.t&&t<=e.t+e.d);
    applyStage(S,t);
    // 닌자 연기(줄 시작 뒤 0.9초)
    {let pf=null;for(const e of L)if(e.puff&&t>=e.t&&t<e.t+.9)pf=e;PUFF.forEach((s,i)=>{if(!pf){s.visible=false;return}const u=(t-pf.t)/.9,a=i/9*6.283;s.visible=true;s.position.set(pf.puff[0]+Math.sin(a)*(.15+.5*u),.5+(i%3)*.5+u*.5,pf.puff[1]+Math.cos(a)*(.15+.5*u));s.scale.setScalar(.25+.45*u);s.material.opacity=.85*(1-u)})}
    const [cp0,lp,fv]=camOf(S),u=Math.min(1,Math.max(0,t-cur.ct)/7),push=1-.04*u;
    cam.fov=fv;cam.updateProjectionMatrix();cam.position.set(lp[0]+(cp0[0]-lp[0])*push,cp0[1],lp[2]+(cp0[2]-lp[2])*push);cam.lookAt(...lp);cam.updateMatrixWorld();
    const spk=cur.who?cur.who[0]:null;let prevSpk=null;{const i=L.indexOf(cur);for(let j=i-1;j>=0&&j>i-4;j--)if(L[j].who&&L[j].who[0]!==spk){prevSpk=L[j].who[0];break}}
    WS.forEach((w,i)=>{const c=C[w];c.root.visible=vis.includes(w);if(c.K.dust)c.K.dust.visible=c.root.visible;if(!c.root.visible)return;
      const ph=i*1.37,sp=speaking(w),fx=(cur.fx||{})[w],fu=t-cur.t;
      // 자리(걷는 중이면 사이 값)
      let q=S.pos[w]||[0,0,0],walking=false;const mv=cur.mvs[w];
      if(mv&&fu<mv.dur){const k=sm(0,1,fu/mv.dur),dx=mv.to[0]-mv.from[0],dz=mv.to[1]-mv.from[1];q=[mv.from[0]+dx*k,mv.from[1]+dz*k,Math.atan2(dx,dz)*180/Math.PI];if(fu>mv.dur-.25)q[2]=q[2]+(mv.to[2]-q[2])*sm(mv.dur-.25,mv.dur,fu);walking=true}
      c.x=q[0];c.z=q[1];c.yaw=q[2]*Math.PI/180;let y=c.y0,yawAdd=0,xAdd=0;
      if(fx==='jump')y+=.16*Math.abs(Math.sin(fu*9))*Math.max(0,1-fu/1.2);if(fx==='hop')y+=.07*Math.abs(Math.sin(fu*10));
      if(fx==='shake')xAdd=.012*Math.sin(fu*55);if(fx==='duck')y-=.75*sm(0,.25,fu);if(fx==='spin')yawAdd=6.2832*sm(0,.7,fu);
      if(w==='p'&&!walking)y+=.04*c.g*Math.abs(Math.sin(t*8.5));
      c.root.position.set(c.x+xAdd,y,c.z);c.root.rotation.y=c.yaw+yawAdd;
      for(const n in c.base)c.K.B[n].quaternion.copy(c.base[n]);
      if(walking){kayModel.ch=c.ch;try{kayWalk(c.K,dt,1.25)}catch(e){}}
      else{c.K.mv=0;(ARMS[S.arm[w]||DEF_ARM[w]]||ARMS.none)(c,t+ph);if(PT0&&PT0[w])for(const [bn,ax,dg,wd] of PT0[w])c.rot(bn,ax,dg,wd)}
      c.rot('spine_02',[1,0,0],1.2*Math.sin(t*1.75+ph),1);c.rot('pelvis',[0,0,1],.8*Math.sin(t*.45+ph),0);
      if(fx==='bow'){const k=sm(0,.35,fu)*(1-sm(1.0,1.4,fu));c.rot('spine_01',[1,0,0],22*k,1);c.rot('spine_03',[1,0,0],18*k,1)}
      if(fx==='slump'){const k=sm(0,.4,fu);c.rot('spine_03',[1,0,0],14*k,1);c.rot('head',[1,0,0],16*k,1)}
      if(fx==='lean'){const k=sm(0,.3,fu);c.rot('spine_01',[1,0,0],12*k,1)}
      if(fx==='back'){const k=sm(0,.2,fu);c.rot('spine_01',[1,0,0],-10*k,1)}
      if(fx==='cheer')ARMS.up(c,t);if(fx==='wave')ARMS.wave(c,t);if(fx==='point')ARMS.point(c,t);if(fx==='chopfast')ARMS.chopfast(c,t);if(fx==='chin')ARMS.chin(c,t);
      // 고개: 말하는 사람은 상대(없으면 카메라), 듣는 사람은 말하는 사람
      let target=null;const lk=(cur.look||{})[w];
      if(lk)target=lk==='cam'?cam.position.clone():Array.isArray(lk)?new T.Vector3(...lk):face(S,lk);
      else if(sp){const to=cur.to||(S.cam==='c:'+w?null:prevSpk);target=to&&to!==w&&vis.includes(to)&&S.cam.indexOf('c:')!==0?face(S,to):cam.position.clone()}
      else if(spk&&spk!==w&&vis.includes(spk)&&t>cur.t+.15+.6*R(i,cur.n||0))target=face(S,spk);
      let ty=3*Math.sin(t*.41+ph*2.3),tx=2*Math.sin(t*.33+ph*1.7);
      if(target){const hx0=c.x,hz0=c.z,hy0=c.y0+c.hh+.08,a=Math.atan2(target.x-hx0,target.z-hz0)-c.yaw;let d=Math.atan2(Math.sin(a),Math.cos(a))*180/Math.PI;ty=Math.max(-62,Math.min(62,d));tx=Math.max(-14,Math.min(14,-(target.y-hy0)/Math.max(.3,Math.hypot(target.x-hx0,target.z-hz0))*40))}
      const k=1-Math.exp(-dt*(4.5+4*R(i,99)));c.hy+=(ty-c.hy)*k;c.hx+=(tx-c.hx)*k;c.g+=((sp?1:0)-c.g)*(1-Math.exp(-dt*5));
      let nod=c.g*(2.6*Math.sin(t*6.1+ph)+1.4*Math.sin(t*9.7+ph*2)),hyx=0;
      if(fx==='no')hyx=14*Math.sin(fu*11)*Math.max(0,1-fu/1.3);if(fx==='yes')nod+=10*Math.sin(fu*10)*Math.max(0,1-fu/1.2);
      c.rot('spine_03',[0,1,0],c.hy*.18,1);c.rot('neck_01',[0,1,0],c.hy*.32+hyx*.4,1);c.rot('head',[0,1,0],c.hy*.5+hyx*.6,1);c.rot('head',[1,0,0],c.hx+nod,1);
      // 말할 때 손짓(팔 자세가 일하는 중이면 작게)
      const busy=/stir|chop|carry|count|cross|hold|chin/.test(S.arm[w]||DEF_ARM[w])||walking,gs=c.g*(14+10*Math.sin(t*3.3+ph))*(busy?.25:1);
      if(w==='k')c.rot('lowerarm_l',[1,0,0],-gs*1.2,1);
      if(w==='s'){c.rot('lowerarm_r',[1,0,0],-gs,1);c.rot('lowerarm_l',[1,0,0],-gs*.4,1)}
      if(w==='b')c.rot('spine_03',[0,1,0],c.g*3*Math.sin(t*1.8),1);
      if(w==='p'){c.rot('lowerarm_r',[1,0,0],-gs*1.3,1);c.rot('lowerarm_l',[1,0,0],-gs*.8,1);c.rot('spine_03',[0,1,0],c.g*5*Math.sin(t*2.6),1)}
      if(w==='r'){c.rot('lowerarm_l',[1,0,0],-gs*1.5,1);c.rot('upperarm_l',[1,0,0],-c.g*(busy?2:10+8*Math.sin(t*2.3)),1);c.rot('spine_03',[0,1,0],c.g*4*Math.sin(t*2.6),1)}
      if(w==='d'){c.rot('spine_03',[0,1,0],c.g*3*Math.sin(t*1.6),1);c.rot('lowerarm_l',[1,0,0],-gs*.5,1)}
      if(c.mo){let o=0,rr=0;for(const e of L){if(e.who&&e.who.includes(w)&&e.op&&t>=e.t&&t<e.t+e.d+.1){const q2=Math.round((t-e.t)*60);if(q2<e.op.length&&e.op[q2]>o){o=e.op[q2];rr=e.rd[q2]}}}c.mo.set(o,rr)}
      c.root.updateMatrixWorld(true)});
    if(!window.__norender){r.render(sc,cam);g.drawImage(r.domElement,0,0,W,H)}
    const n=S.set.night||0;if(n){g.fillStyle=`rgba(255,150,60,${.07*n})`;g.fillRect(0,0,W,H);const gr=g.createRadialGradient(W/2,H/2,H*.45,W/2,H/2,H*1.05);gr.addColorStop(0,'rgba(10,10,40,0)');gr.addColorStop(1,`rgba(10,10,40,${.45*n})`);g.fillStyle=gr;g.fillRect(0,0,W,H)}
    const stroke=(txt,x,y,sz,col,lw=8)=>{g.font=`900 ${sz}px KR`;const mw=g.measureText(txt).width;if(mw>W-140){sz=Math.floor(sz*(W-140)/mw);g.font=`900 ${sz}px KR`}g.textAlign='center';g.lineJoin='round';g.lineWidth=lw;g.strokeStyle='rgba(0,0,0,.85)';g.strokeText(txt,x,y);g.fillStyle=col;g.fillText(txt,x,y)};
    // 제목·장 이름(한글)
    const card=L.filter(e=>e.sec&&t>=e.t-.05&&t<e.t+e.d).pop();
    if(card){const uu=t-card.t,a=sm(0,.3,uu)*(1-sm(card.d-.45,card.d,uu));g.globalAlpha=a;g.fillStyle='rgba(0,0,0,.28)';g.fillRect(0,H*.26,W,H*.36);
      if(card.sec===1){stroke('하루 분식집',W/2,H*.26+150,120,'#fff',16);stroke('개업 첫날',W/2,H*.26+250,64,'#ffd34a',11);stroke('케이 사장 · 블랙레이 · 세리나 알바 · 손님 베스 · 픽시 · 딥다크',W/2,H*.26+330,36,'#fff',8)}
      else{stroke('#'+card.sec+'  '+card.title,W/2,H*.26+180,110,'#fff',16);stroke(card.time||'',W/2,H*.26+280,60,'#ffd34a',11)}g.globalAlpha=1}
    if(S.sec&&!(card&&card.sec===1)){g.font='700 30px KR';g.textAlign='left';const lab='#'+S.sec+' '+S.title+(S.time?'  ·  '+S.time:'');const wd=g.measureText(lab).width;g.fillStyle='rgba(0,0,0,.45)';g.fillRect(40,40,wd+36,52);g.fillStyle='#fff';g.fillText(lab,58,77)}
    const subs=L.filter(e=>e.en&&t>=e.t-.05&&t<=e.t+e.d+.35);let subW=0;if(subs.length){const la=subs[subs.length-1];const [nm,col]=la.who.length>1?['다 같이','#ffe36a']:NAME[la.who];g.font='900 34px KR';const nw=g.measureText(nm).width;g.fillStyle=col;g.fillRect(W/2-nw/2-18,H-262,nw+36,48);g.fillStyle='#111';g.textAlign='center';g.fillText(nm,W/2,H-226);
      stroke(la.ko,W/2,H-128,58,'#ffffff',10);subW=Math.min(W-140,g.measureText(la.ko).width);stroke(la.en,W/2,H-66,34,'#fff200',7)}
    // 분홍 예능 자막(몸을 피해 놓음)
    let capBox=null;
    const capE=L.filter(e=>e.cap&&!e.sec&&t-e.t-(e.capd||.15)>=0).pop();
    for(const e of capE?[capE]:[]){const cap=e.cap;const u2=t-e.t-(e.capd||.15);if(u2>2.4)continue;const s=u2<.18?.6+.4*u2/.18*1.15:u2<.3?1.15-(u2-.18)/.12*.15:1;
      const bodies=WS.filter(w=>C[w].root.visible).map(w=>{const a=wp(w,'head');a.y+=.16;a.project(cam);const b2=C[w].K.B.pelvis?wp(w,'pelvis'):C[w].root.position.clone().setY(C[w].hh*.55);b2.project(cam);if(a.z>1||b2.z>1)return null;const ax=(a.x+1)/2*W,ay=(1-a.y)/2*H,bx=(b2.x+1)/2*W,by=(1-b2.y)/2*H;const hw=Math.max(60,Math.abs(by-ay)*.42);return [Math.min(ax,bx)-hw,Math.max(ax,bx)+hw,ay-20,by+40]}).filter(Boolean);
      SIGNS.forEach(([x,y,z,hx,hy,hz],si)=>{if(si===5&&!S.set.wreath)return;let x0=1e9,x1=-1e9,y0=1e9,y1=-1e9,ok=true;for(const sx of [-1,1])for(const sy of [-1,1]){const v=new T.Vector3(x+sx*hx,y+sy*hy,z+sx*hz).project(cam);if(v.z>1)ok=false;const px=(v.x+1)/2*W,py=(1-v.y)/2*H;x0=Math.min(x0,px);x1=Math.max(x1,px);y0=Math.min(y0,py);y1=Math.max(y1,py)}if(ok&&x1>0&&x0<W&&y1>0&&y0<H*.6&&(x1-x0)<W*.8)bodies.push([x0-10,x1+10,y0-10,y1+10,1])});
      g.font='900 84px KR';let sz=84;const mw=g.measureText(cap).width;if(mw>W*.6)sz=Math.floor(84*W*.6/mw);const cw=Math.min(mw,W*.6)*1.15/2+20,ch=62;
      const cand=[[W/2,170],[W*.27,170],[W*.73,170],[W*.2,320],[W*.8,320],[W/2,320],[W*.2,480],[W*.8,480],[W/2,560]];let best=cand[0],bd=-1e9;const ck=e.n+'|'+cur.ct;if(window.__cp&&window.__cp.k===ck){best=window.__cp.b;bd=window.__cp.d}else{
      for(const [c0x,cy] of cand){const cx=Math.min(Math.max(c0x,cw+30),W-cw-30);let d=1e9,sg=0;for(const [x0,x1,y0,y1,sign] of bodies){const ex=Math.max(x0-(cx+cw),(cx-cw)-x1),ey=Math.max(y0-(cy+ch),(cy-ch)-y1);const dd=ex>0&&ey>0?Math.hypot(ex,ey):Math.max(ex,ey);if(sign){if(dd<0)sg+=Math.min(30,-dd*.4)}else d=Math.min(d,dd)}d=Math.min(d,60)-sg;if(cy<200&&cx-cw<560)d-=40;if(d>bd+1){bd=d;best=[cx,cy]}}window.__cp={k:ck,b:best,d:bd}}
      {let pd=1e9;for(const [x0,x1,y0,y1,sign] of bodies)if(!sign){const ex=Math.max(x0-(best[0]+cw),(best[0]-cw)-x1),ey=Math.max(y0-(best[1]+ch),(best[1]-ch)-y1);pd=Math.min(pd,Math.max(ex,ey))}capBox=[best[0]-cw,best[0]+cw,best[1]-ch,best[1]+ch,pd]}
      g.save();g.translate(best[0],best[1]);g.rotate(-.04);g.scale(s,s);g.globalAlpha=1-sm(2.1,2.4,u2);stroke(cap,0,0,sz,'#ff5fa8',14);g.restore()}
    if(t<.6){g.fillStyle=`rgba(0,0,0,${1-sm(0,.6,t)})`;g.fillRect(0,0,W,H)}
    if(t>tl.end-1.2){g.fillStyle=`rgba(0,0,0,${sm(tl.end-1.2,tl.end,t)})`;g.fillRect(0,0,W,H)}
    window.__last={cur,subW,capBox};
    return window.__nojpg?'':cv.toDataURL('image/jpeg',.9)};
  // 자동 검사: 줄 가운데 시각에 ① 자막 띠(아래 270px)에 얼굴이 들어오는지 ② 말하는 사람 얼굴이 화면 안인지 ③ 분홍 자막이 몸과 겹치는지
  window.__check=(t)=>{window.__cp=null;window.__nojpg=1;for(let u=t-.6;u<=t+1e-6;u+=.1)window.__frame(u);window.__nojpg=0;const {cur,subW,capBox}=window.__last,S=cur.S,out={n:cur.n||('s'+cur.sec),cam:S.cam,bad:[]};
    const pr=w=>{const a=wp(w,'head');a.y+=.08;a.project(cam);return [(a.x+1)/2*W,(1-a.y)/2*H,a.z]};
    for(const w of WS){if(!C[w].root.visible)continue;const [x,y,z]=pr(w);if(z>1)continue;const inF=x>40&&x<W-40&&y>30&&y<H;
      if(cur.en&&inF&&y>H-290&&Math.abs(x-W/2)<subW/2+70)out.bad.push('자막이 '+w+' 얼굴');
      if(cur.who&&cur.who.length===1&&cur.who===w&&!cur.off&&!(x>60&&x<W-60&&y>60&&y<H-270))out.bad.push('말하는 '+w+' 화면 밖 '+Math.round(x)+','+Math.round(y))}
    if(cur.who&&cur.who.length===1&&!S.on.includes(cur.who)&&!cur.off)out.bad.push('말하는 '+cur.who+' 안 보임');
    if(capBox&&capBox[4]<-12)out.bad.push('분홍 자막이 몸 위 '+Math.round(capBox[4]));
    out.vis=WS.filter(w=>{if(!C[w].root.visible)return false;const [x,y,z]=pr(w);return z<1&&x>0&&x<W&&y>0&&y<H}).length;return out};
  window.__lines=L.map(e=>({n:e.n,sec:e.sec,t:e.t,d:e.d,cam:e.S.cam,ct:e.ct,en:!!e.en,cap:e.cap,who:e.who}));
  window.__dbg={merr:window.__merr,mo:Object.fromEntries(WS.map(w=>[w,!!C[w].mo])),hh:Object.fromEntries(WS.map(w=>[w,+C[w].hh.toFixed(2)])),lights:LI.map(([o,i])=>[o.type,i]),bones:Object.keys(C.k.K.B).slice(0,80)};
},[POSE,tl,SCR,W,H,process.env.PT||'']);
const shot=async(t,name)=>{let d;d=await p.evaluate(t=>{window.__cp=null;window.__norender=window.__nojpg=1;for(let i=10;i>0;i--)window.__frame(t-i*.1);window.__norender=window.__nojpg=0;return window.__frame(t)},t);fs.writeFileSync(name,Buffer.from(d.split(',')[1],'base64'))};
if(process.env.PROF){const o=await p.evaluate(()=>{const r=window.__R,gl=r.getContext(),px=new Uint8Array(4),R={};const run=(n,f)=>{const a=performance.now();for(let i=0;i<20;i++)f(i);R[n]=Math.round((performance.now()-a)/20)};const T0=250;window.__norender=window.__nojpg=1;run('자세·입',i=>window.__frame(T0+i/30));window.__norender=0;run('자세+3D',i=>{window.__frame(T0+i/30)});window.__nojpg=0;run('전부',i=>window.__frame(T0+i/30));R.aa=gl.getParameter(gl.SAMPLES);R.calls=r.info.render.calls;R.tri=r.info.render.triangles;R.pr=r.getPixelRatio();R.shadow=r.shadowMap.enabled;return R});console.log(JSON.stringify(o));await b.close();process.exit(0)}
if(process.env.DBG){console.log(JSON.stringify(await p.evaluate(()=>window.__dbg)),errs.slice(0,3));await b.close();process.exit(0)}
if(process.env.STILLS){for(const t of process.env.STILLS.split(',').map(Number))await shot(t,OUT+'_'+t.toFixed(1).padStart(6,'0')+'.jpg');console.log(errs.slice(0,3));await b.close();process.exit(0)}
if(process.env.CUTS){const ls=await p.evaluate(()=>window.__lines);let pc='',k=0;const a=+(process.env.A||0),z=+(process.env.Z||1e9);for(const e of ls){if(process.env.CUTS==='all'?!e.en&&!e.sec:e.ct===pc&&!e.sec)continue;pc=e.ct;if(e.t<a||e.t>z)continue;const t=e.t+Math.min(e.d*.6,1.4);await shot(t,OUT+'_'+String(k++).padStart(3,'0')+'_'+(e.n||'s'+e.sec)+'.jpg')}console.log('장수',k,errs.slice(0,3));await b.close();process.exit(0)}
if(process.env.CHECK){await p.evaluate(()=>{window.__norender=1});const ls=await p.evaluate(()=>window.__lines);{const cs=[...new Set(ls.map(e=>e.ct))].concat(tl.end),h=cs.slice(1).map((c,i)=>c-cs[i]).sort((a,b)=>a-b);console.log('컷',h.length,'평균',(tl.end/h.length).toFixed(1)+'초','2초 미만',h.filter(x=>x<2).length,'9초 넘음',h.filter(x=>x>9).length);const f={};ls.forEach(e=>{const k=e.cam[1]===':'?e.cam.slice(0,1)+':':e.cam;f[k]=(f[k]||0)+1});console.log(JSON.stringify(f))}const bad=[];let n=0,v=[0,0,0,0,0,0,0];for(const e of ls){if(e.sec)continue;const o=await p.evaluate(t=>window.__check(t),e.t+Math.min(e.d*.5,1.2));n++;v[o.vis]++;if(o.bad.length)bad.push(o.n+'('+o.cam+'): '+o.bad.join(' / '))}
  console.log('검사한 줄',n,'문제 줄',bad.length,'화면 속 사람 수 분포(0~6명)',v.join(','));console.log(bad.join('\n'));console.log(errs.slice(0,3));await b.close();process.exit(0)}
const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate',String(fps),'-c:v','mjpeg','-i','-','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p',OUT]);
const N=Math.round((t1-t0)*fps),st=Date.now();
for(let u=Math.max(0,t0-1.5);u<t0;u+=1/fps)await p.evaluate(t=>{window.__nojpg=1;window.__frame(t);window.__nojpg=0},u);   // 조각 이음매에서 고개·입이 튀지 않게 미리 돌림
for(let i=0;i<N;i++){const t=t0+i/fps;const d=await p.evaluate(t=>window.__frame(t),t);if(!ff.stdin.write(Buffer.from(d.split(',')[1],'base64')))await new Promise(r=>ff.stdin.once('drain',r));
  if(i%300===0)console.log(`${i}/${N} ${((Date.now()-st)/1000/(i+1)).toFixed(2)}s/장`)}
ff.stdin.end();await new Promise(r=>ff.on('close',r));console.log('끝',errs.slice(0,3));await b.close()})();
