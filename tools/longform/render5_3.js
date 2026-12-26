// 롱폼 예능 '하루 분식집' 10분 3편 "떡볶이 대결"(2026-12-26, 세션 "분식집 10분 3"). render5.js를 복사해 넓힘
// node tools/longform/render5_3.js <timeline.json> <한글글꼴.ttf> <저장.mp4> [시작초] [끝초] [fps]   (대본 tools/longform/ep_bunsik10_3.json, 시간표 timeline_bunsik10_3.py)
// 시험: STILLS=초,초(그 시각 그림 jpg, STILLS=shots면 컷마다 한 장) · CHECK=1(줄마다 얼굴·자막 겹침·화면 안 사람 수를 숫자로) · DBG=1
// 달라진 것: 무대 여섯 곳(SETS: 홀·재료 창고·주방·시식 탁자·점수판·문 앞)을 20m씩 떨어뜨려 세우고 지금 장의 무대만 보이게 함.
//   자리는 LAY(줄의 lay), 구도는 '사람들@방위,높이각,거리배수'(그 사람들이 다 들어오게 카메라가 스스로 물러섬), 무대 효과는 줄의 fx(국자·젓가락·대왕 떡·김밥 모자·점수)
const {chromium}=require('playwright'),fs=require('fs'),{spawn}=require('child_process');
const [TL,FONT,OUT,T0='0',T1='',FPS='30']=process.argv.slice(2);const tl=JSON.parse(fs.readFileSync(TL,'utf8'));const SCR=JSON.parse(fs.readFileSync(__dirname+'/ep_bunsik10_3.json','utf8'));
const rd=f=>JSON.parse(fs.readFileSync(__dirname+'/'+f,'utf8')),POSE={...rd('pose_trio.json'),...rd('pose_trio2.json'),...rd('pose_c.json')};
const W=1920,H=1080,fps=+FPS,t0=+T0,t1=T1?+T1:tl.end;
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
const p=await b.newPage({viewport:{width:W,height:H}});const errs=[];p.on('pageerror',x=>{if(!/far/.test(x.message))errs.push(x.message)});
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
  const BG_IN=new T.Color(0xf1e2c6).multiplyScalar(STG),BG_OUT=new T.Color(0xa9d8f2).multiplyScalar(STG);sc.background=BG_IN;sc.fog=null;
  const G0=new T.Group();G0.scale.setScalar(.1);sc.add(G0);   // 무대는 0.1m 단위
  const M=(c,o={})=>{const m=new T.MeshLambertMaterial({color:c,...o});m.color.multiplyScalar(STG);return m},mat=c=>typeof c==='number'?M(c):c;
  const B=(g,w,h,d,c,x,y,z,ry=0)=>{const m=new T.Mesh(new T.BoxGeometry(w,h,d),mat(c));m.position.set(x,y,z);m.rotation.y=ry;g.add(m);return m};
  const Cy=(g,r1,r2,h,c,x,y,z,s=16)=>{const m=new T.Mesh(new T.CylinderGeometry(r1,r2,h,s),mat(c));m.position.set(x,y,z);g.add(m);return m};
  const Sp=(g,r,c,x,y,z)=>{const m=new T.Mesh(new T.SphereGeometry(r,14,10),mat(c));m.position.set(x,y,z);g.add(m);return m};
  let sd=7;const rnd=()=>(sd=(sd*16807)%2147483647)/2147483647;
  // 글자를 작은 상자로 쌓음(3D 간판). cw·ch 그림 크기, fs 글자 크기, Wd 실제 너비
  const vt=(g,txt,cw,ch,fs,col,cx,cy,cz,Wd,dep,ry=0)=>{const c=document.createElement('canvas');c.width=cw;c.height=ch;const q=c.getContext('2d');q.fillStyle='#fff';q.font='900 '+fs+'px KR';q.textAlign='center';q.textBaseline='middle';txt.split('|').forEach((t,i,a)=>q.fillText(t,cw/2,ch/2+(i-(a.length-1)/2)*fs*1.2));const d=q.getImageData(0,0,cw,ch).data,px=Wd/cw,pts=[];for(let y=0;y<ch;y++)for(let x=0;x<cw;x++)if(d[(y*cw+x)*4+3]>110)pts.push([x,y]);
    const im=new T.InstancedMesh(new T.BoxGeometry(px*1.02,px*1.02,dep),M(col),pts.length),o=new T.Object3D();pts.forEach(([x,y],i)=>{o.position.set((x-cw/2)*px,-(y-ch/2)*px,dep/2);o.updateMatrix();im.setMatrixAt(i,o.matrix)});const h=new T.Group();h.position.set(cx,cy,cz);h.rotation.y=ry;h.add(im);g.add(h);return h};
  const SETX={hall:0,taste:0,pantry:300,kitchen:600,score:900,door:1200},SG={},PG={};
  const grp=(n,par)=>{const g=new T.Group();(par||G0).add(g);return g};
  // 방 껍데기: 바닥(바둑판)·뒷벽·옆벽·걸레받이
  const room=(g,wall,fa,fb,trim)=>{B(g,150,.3,140,fa,0,.15,45);const im=new T.InstancedMesh(new T.BoxGeometry(6.9,.34,6.9),M(fb),200),o=new T.Object3D();let n=0;for(let i=-10;i<10;i++)for(let j=-3;j<17;j++)if((i+j)&1&&n<200){o.position.set(i*7+3.5,.16,j*7-10);o.updateMatrix();im.setMatrixAt(n++,o.matrix)}im.count=n;g.add(im);
    B(g,150,64,1,wall,0,32,-16.5);B(g,1,64,140,wall,-72,32,45);B(g,1,64,140,wall,72,32,45);B(g,150,1.6,1.2,trim,0,.8,-15.9)};
  const lamp=(g,x,z)=>{Cy(g,.1,.1,8,0x333333,x,36,z,6);const sh=new T.Mesh(new T.ConeGeometry(2.4,2.2,16,1,true),M(0x2f5d50,{side:T.DoubleSide}));sh.position.set(x,31.2,z);g.add(sh);Sp(g,.9,M(0xfff2c0,{emissive:0xffd77a}),x,30.4,z)};
  const bunting=(g,x0,x1,y,z)=>{const n=Math.round((x1-x0)/3.2);for(let i=0;i<=n;i++){const x=x0+(x1-x0)*i/n,yy=y-2.2*Math.sin(Math.PI*i/n);const m=new T.Mesh(new T.ConeGeometry(1.25,2.6,3),M(i&1?0x2b2b33:0xff7fb2));m.position.set(x,yy,z);m.rotation.set(Math.PI,0,0);m.scale.z=.25;g.add(m)}};
  const tteokPan=(g,x,y,z,sauce,piece,r=4)=>{Cy(g,r,r,.8,0x333333,x,y+.4,z,24);Cy(g,r*.9,r*.9,.4,sauce,x,y+.9,z,24);for(let i=0;i<16;i++){const m=Cy(g,.24,.24,1.5,piece,x+(rnd()-.5)*r*1.2,y+1.2,z+(rnd()-.5)*r*1.2,8);m.rotation.z=Math.PI/2;m.rotation.y=rnd()*3}};
  const kimbap=(g,x,y,z,n,dx=1.5)=>{for(let i=0;i<n;i++){const xx=x+i*dx;for(const [r,c,l] of [[.62,0x1a1a1a,.7],[.47,0xf4f0e0,.76],[.16,0xffc830,.8]]){const m=Cy(g,r,r,l,c,xx,y+.62,z,14);m.rotation.z=Math.PI/2}}};
  const onigiri=(g,x,y,z,s=1)=>{const m=Cy(g,1.05*s,1.05*s,.8*s,0xf7f3e6,x,y+.95*s,z,3);m.rotation.x=Math.PI/2;m.rotation.z=Math.PI;B(g,.6*s,.55*s,.9*s,0x1c1c1c,x,y+.3*s,z)};
  const plate=(g,x,y,z,r)=>Cy(g,r,r*.8,.35,0xf6f2ea,x,y+.18,z,24);
  const giantTteok=g=>{const q=grp('',g);const body=Cy(q,3.1,3.1,26,0xfaf6ec,0,0,0,18);body.rotation.z=Math.PI/2;Sp(q,3.1,0xfaf6ec,-13,0,0);Sp(q,3.1,0xfaf6ec,13,0,0);return q};
  // ── 홀(가게 앞): 뒤에 간판·차림표·붉은 카운터, 장에 따라 뽑기 탁자(#1)나 긴 시식 탁자(#4) ──
  {const g=SG.hall=grp();room(g,0xe9cfa0,0xbfb39f,0xa89c88,0x9a6a40);
    B(g,34,5.4,1.6,0xd23a2a,0,32,-15.2);B(g,35,6.2,1,0x7a1a14,0,32,-15.9);vt(g,'떡볶이 · 김밥',300,45,35,0xfff2c8,0,32,-14.4,32,.7);
    B(g,10,12.5,.8,0x6b4a2a,-25,16,-15.9);B(g,9,11.5,1,0x2d2d2d,-25,16,-15.6);vt(g,'메뉴|떡볶이 4|김밥 3|어묵 2',70,76,13,0xffe9a8,-25,16,-15.1,8.2,.35);
    B(g,12,12.5,.8,0x6b4a2a,25,16,-15.9);B(g,11,11.5,1,0x1f6f4a,25,16,-15.6);vt(g,'오늘은|대결',64,70,22,0xffffff,25,16,-15.1,9.6,.45);
    B(g,60,1,5,0xb08a60,0,13.5,-13.5);for(const x of [-20,-8,4,16])Cy(g,2,2,3,0x9aa0a8,x,15.5,-13.5,16);
    B(g,44,8,5,0xd94a4a,0,4,2);B(g,45,.6,6,0xcfc6b8,0,8.3,2);tteokPan(g,-13,8.6,2.3,0xd0331d,0xf06a3a);kimbap(g,9,8.6,2.6,6);
    for(let i=0;i<4;i++){Cy(g,.08,.08,5,0xd9b98a,-20+i*1.3,11,3.4,6);for(let k=0;k<3;k++){const fc=B(g,1,.9,.25,0xe8c47a,-20+i*1.3,9.6+k*1.1,3.4);fc.rotation.z=.3*(k-1)}}
    for(const x of [-16,0,16])lamp(g,x,-2);bunting(g,-40,40,23,-13);
    for(const x of [-46,46]){Cy(g,4,4,.5,0xcfc6b8,x,7.5,6,20);Cy(g,.4,.6,7.5,0x555566,x,3.75,6,8);for(const dz of [-6,6])Cy(g,1.8,1.8,.6,0xf29bb5,x,5,6+dz,16)}
    const d=PG.draw=grp('',g);B(d,26,8.4,8,0xf7a8c4,0,4.2,29);B(d,27.5,.6,9.4,0xd2c8b8,0,8.7,29);Cy(d,.75,.6,1.8,0x3a6ea5,0,9.9,29,14);for(let i=0;i<6;i++){const m=Cy(d,.05,.05,2.4,0xd9b98a,(rnd()-.5)*.8,11.3,29+(rnd()-.5)*.7,5);m.rotation.z=(rnd()-.5)*.5}
    vt(d,'팀 뽑기',70,26,22,0xffffff,0,4.4,33.05,12,.3);
    const t=PG.taste=grp('',g);B(t,46,8,9,0xd2c8b8,0,4,23);B(t,47,.6,10,0xd2c8b8,0,8.3,23);B(t,46,2.2,.3,0xff7fb2,-11.5,6.5,27.6);B(t,46,2.2,.3,0x2b2b33,11.5,6.5,27.6);
    // 오른쪽(검정팀이 먹는 분홍팀 음식): 붉은 떡볶이 + 딸기·생크림 / 왼쪽(분홍팀이 먹는 검정팀 음식): 까만 떡볶이·대왕 떡 조각·세모 김밥
    plate(t,11,8.6,23,5.4);tteokPan(t,11,8.7,23,0xd0331d,0xf06a3a,4.2);for(let i=0;i<7;i++)Sp(t,.55,i&1?0xffffff:0xe8204a,11+(rnd()-.5)*5,10.4,23+(rnd()-.5)*5);
    plate(t,-11,8.6,23,5.4);tteokPan(t,-11,8.7,23,0x16161c,0x3a3a44,4.2);for(let i=0;i<3;i++)Cy(t,1.5,1.5,.5,0xfaf6ec,-12.5+i*1.6,10.2,22+i*.9,16);
    for(let i=0;i<3;i++)onigiri(t,-19+i*2.4,8.6,24.5,.9);kimbap(t,17.5,8.6,25,4,1.4);
    
    B(t,5,2.4,5,0xb08a60,0,1.2,12.5)}   // 픽시 발판(심사위원 키 맞추기)
  // ── 재료 창고 ──
  {const g=SG.pantry=grp();g.position.x=SETX.pantry;room(g,0xc9b08a,0xa08d74,0x8c7a65,0x6b4a2a);
    B(g,26,5,1,0x6b4a2a,0,34,-15.6);vt(g,'재료 창고',150,40,30,0xffe9a8,0,34,-15,22,.5);
    const jar=[0xd0331d,0xf2c230,0x3f9b4f,0xf4f0e0,0xe8823a,0x8a5a3a,0xc23b6a];
    for(const y of [8,15.5,23]){B(g,96,.8,6,0x8a6238,0,y,-13);for(let x=-45;x<=45;x+=3.6+rnd()*1.6){const k=Math.floor(rnd()*4),c=jar[Math.floor(rnd()*jar.length)];if(k<2){Cy(g,1.25,1.25,3.6,c,x,y+2.2,-13,10);Cy(g,1.3,1.3,.5,0x333333,x,y+4.2,-13,10)}else if(k<3)B(g,2.6,3.2,3,c,x,y+2,-13);else{Sp(g,1.5,c,x,y+1.9,-13)}}}
    for(const x of [-47,47]){B(g,1.2,27,6,0x7a5530,x,13.5,-13)}
    B(g,14,26,9,0xc9d2d8,-60,13,-10);B(g,.5,22,.6,0x8d979e,-54.5,14,-5.3);   // 냉장고
    for(const [x,z] of [[55,-6],[60,2],[52,3]]){const s=Cy(g,3.6,4.2,7,0xe7dcc0,x,3.5,z,12);Sp(g,3.6,0xe7dcc0,x,7,z).scale.y=.55}   // 쌀 자루
    // 앞쪽 나무 상자 줄(채소)과 두 팀 바구니
    for(let i=-3;i<=3;i++){B(g,7.6,8,7,i&1?0xb08450:0xa3773f,i*8,4,28);B(g,7.9,.5,7.3,0x7a5530,i*8,8.2,28)}
    for(let i=0;i<7;i++){const m=Cy(g,.3,.3,6,0x5fae4f,-24+(rnd()-.5)*3,9,28+(rnd()-.5)*3,6);m.rotation.z=Math.PI/2+(rnd()-.5)*.4;m.rotation.y=(rnd()-.5)}
    for(let i=0;i<5;i++){const m=new T.Mesh(new T.ConeGeometry(.6,3.4,8),M(0xf08a2a));m.position.set(24+(rnd()-.5)*4,9,28+(rnd()-.5)*3);m.rotation.z=Math.PI/2;g.add(m)}
    for(const [x,c] of [[-8,0xff7fb2],[8,0x2b2b33]]){Cy(g,2.1,1.7,2,c,x,9.5,28,16);Cy(g,2.25,2.25,.3,0xd2c8b8,x,10.6,28,16)}
    Sp(g,1.5,0xb7dd8a,-16,10,28);Sp(g,1.3,0xb7dd8a,-14,9.8,29.5);for(let i=0;i<4;i++)Sp(g,.75,0xf7f1dc,15+i*1.3,9.3,27+(i&1));
    B(g,7,12.5,5,0x4a2f6a,16,6.25,17.5);B(g,7.6,.6,5.6,0x2a1a40,16,12.8,17.5);vt(g,'심사',40,22,18,0xffe9a8,16,7,20.05,5,.25);   // 심사대(딥다크 앞)
    const k=PG.ink=grp('',g);Cy(k,.75,.65,1.6,0x8fa3ad,13.6,13.9,17.5,12);PG.blob=Sp(k,.68,0x0c0c10,13.6,15,17.5);
    for(const x of [-30,0,30])lamp(g,x,4)}
  // ── 주방: 분홍팀 조리대(왼쪽)·검정팀 조리대(오른쪽) ──
  {const g=SG.kitchen=grp();g.position.x=SETX.kitchen;room(g,0xa9cdc4,0xb9b3a6,0xa29c8f,0x5f7f78);
    for(let i=-8;i<=8;i++)B(g,.25,40,.3,0x8fb8ae,i*8,22,-15.9);for(const y of [10,18,26,34])B(g,150,.25,.3,0x8fb8ae,0,y,-15.9);
    for(const [x,c,nm,tc] of [[-21,0xff7fb2,'분홍팀',0xffffff],[21,0x2b2b33,'검정팀',0xffe9a8]]){
      B(g,26,3.4,6,0xb9c0c6,x,27.5,-12.5);B(g,20,2,4,0x8d979e,x,30,-13.5);   // 후드
      B(g,14,4.6,.6,c,x,21.5,-15.4);vt(g,nm,60,24,20,tc,x,21.5,-15.05,11,.3);
      B(g,26,.4,.4,0x666666,x,17.5,-15.2);for(let i=-4;i<=4;i+=2){Cy(g,.12,.12,4,0x999999,x+i*2.4,15.4,-15,6);Cy(g,1.2,1.2,.3,0x777777,x+i*2.4,13,-15,12).rotation.x=Math.PI/2}
      B(g,27,9,7.5,c,x,4.5,10.5);B(g,28,.6,8.5,x<0?0xd2c8b8:0xc9ced4,x,9.3,10.5)}
    tteokPan(g,-27,9.6,10.5,0xd0331d,0xf06a3a,4.4);B(g,8,.5,5,0xd9b98a,-14.5,9.85,10.8);kimbap(g,-17,10.1,10.8,3,1.6);Cy(g,1.2,1,2.4,0xe8204a,-21,10.8,12.6,12);
    B(g,9,.5,5.4,0xd9b98a,14,9.85,10.8);kimbap(g,11.2,10.1,10.2,3,1.5);for(let i=0;i<3;i++)onigiri(g,12+i*2.3,10.1,12.2,.9);
    tteokPan(g,23,9.6,10.5,0x16161c,0x3a3a44,3.6);Cy(g,2.6,2.3,4,0x25252c,30.5,11.6,10.5,18);Cy(g,2.4,2.4,.3,0x0c0c10,30.5,13.5,10.5,18);
    PG.steam=[];for(const [x,y] of [[-27,11],[23,11],[30.5,14]])for(let i=0;i<4;i++){const m=Sp(g,.9,M(0xffffff,{transparent:true,opacity:.35}),x,y,10.5);m.userData={x,y,ph:i/4};PG.steam.push(m)}
    PG.giant=giantTteok(g);PG.giant.position.set(19,12.7,12.6);PG.giant.visible=false;
    for(const x of [-21,21,0])lamp(g,x,6)}
  // ── 점수판 ──
  {const g=SG.score=grp();g.position.x=SETX.score;room(g,0xe9cfa0,0xbfb39f,0xa89c88,0x9a6a40);
    B(g,64,33,1,0x6b4a2a,0,23,-15.9);B(g,61,30.5,1,0x1f4f3a,0,23,-15.5);vt(g,'떡볶이 대결',170,36,28,0xffe9a8,0,34.5,-14.95,30,.4);
    vt(g,'분홍팀',60,24,20,0xff8fc0,-15,29,-14.95,11,.4);vt(g,'검정팀',60,24,20,0xdfe3ea,15,29,-14.95,11,.4);vt(g,':',14,40,36,0xffffff,0,15,-14.95,3,.4);
    PG.p1=vt(g,'1',34,48,46,0xff8fc0,-15,15,-14.95,9,.5);PG.p3=vt(g,'3',34,48,46,0xff8fc0,-15,15,-14.95,9,.5);PG.b2=vt(g,'2',34,48,46,0xdfe3ea,15,15,-14.95,9,.5);
    bunting(g,-44,44,41,-14);for(const x of [-38,38]){B(g,3,22,3,0x9a6a40,x,11,-12);Sp(g,3,x<0?0xff7fb2:0x2b2b33,x,24.5,-12)}
    B(g,30,8.4,8,0xd23a2a,0,4.2,26);B(g,31.5,.6,9.4,0xd2c8b8,0,8.7,26);vt(g,'심사',40,22,18,0xffffff,0,4.4,30.05,7,.3);
    plate(g,-8,9,26,4.4);for(let i=0;i<4;i++){for(const [r,c,l] of [[.62,0x1a1a1a,.8],[.47,0xf4f0e0,.86]]){const m=Cy(g,r,r,l,c,-10.2+i*1.5,9.9,26,14);m.rotation.z=Math.PI/2}}
    plate(g,8,9,26,4.4);for(let i=0;i<3;i++)onigiri(g,5.8+i*2.2,9.2,26,.9);
    for(const x of [-24,0,24])lamp(g,x,4)}
  // ── 문 앞(가게 바깥) ──
  {const g=SG.door=grp();g.position.x=SETX.door;B(g,170,.3,140,0x6f6b64,0,.15,45);for(let j=0;j<10;j++)B(g,170,.34,.4,0x5c5952,0,.16,-4+j*9);
    B(g,170,70,2,0xb8563c,0,35,-15);for(let y=4;y<60;y+=4)B(g,170,.3,.3,0x94412c,0,y,-13.9);
    B(g,13,23,1.2,0x6b3f22,0,11.5,-13.6);B(g,10.4,20.5,.6,0x2a3b44,0,11,-13.1);Sp(g,.5,0xe3c25a,4,11,-12.6);B(g,13,1.4,5,0x8a8a8a,0,.7,-11);
    for(const x of [-22,22]){B(g,22,15,1.2,0x6b3f22,x,15,-13.6);B(g,20,13,.6,0xffe2a0,x,15,-13.1);B(g,.6,13,.8,0x6b3f22,x,15,-12.8);B(g,20,.6,.8,0x6b3f22,x,15,-12.8)}
    for(let i=-12;i<=12;i++){const m=B(g,4.05,.6,9,i&1?0xffffff:0xd23a2a,i*4,27.5,-9.5);m.rotation.x=.42}
    B(g,44,7,1.4,0x7a1a14,0,36,-13.4);vt(g,'하루 분식집',200,40,32,0xfff2c8,0,36,-12.6,38,.6);
    // 입간판·화분 줄·가로등
    {const q=grp('',g);q.position.set(19,0,16);q.rotation.y=-.35;const a=B(q,7,11,.6,0x2d2d2d,0,5.6,1.4);a.rotation.x=-.2;const c=B(q,7,11,.6,0x2d2d2d,0,5.6,-1.4);c.rotation.x=.2;vt(q,'어서|오세요',52,50,18,0xffe9a8,0,5.9,1.75,6,.25).rotation.x=-.2}
    for(let i=-4;i<=4;i++){if(i===0)continue;B(g,9,4.4,4.4,0x7a5530,i*10,2.2,33);for(let k=0;k<3;k++)Sp(g,2.3,k&1?0x4f9a4a:0x63b35a,i*10-3+k*3,5.6,33)}
    Cy(g,.5,.7,34,0x2d2d2d,-44,17,6,8);Sp(g,1.8,M(0xfff2c0,{emissive:0xffd77a}),-44,35,6);
    B(g,170,.36,60,0x3c3f45,0,.1,78);for(let i=-8;i<=8;i++)B(g,5,.4,.8,0xf2f2f2,i*10,.14,78);B(g,170,.5,20,0x6f6b64,0,.2,118);
    {const cols=[0xd9b38c,0x9fb8c8,0xc98f7a,0xb7c79a,0xd8c27a,0xa99ac2];let x=-84,i=0;const wn=new T.InstancedMesh(new T.BoxGeometry(3,4,.4),M(0x35506b),400),o=new T.Object3D();let n=0;while(x<84){const w2=24+rnd()*14,h2=55+rnd()*40;B(g,w2-1,h2,20,cols[i++%6],x+w2/2,h2/2,140);for(let yy=14;yy<h2-5;yy+=9)for(let xx=x+4;xx<x+w2-4;xx+=6)if(n<400){o.position.set(xx,yy,129.9);o.updateMatrix();wn.setMatrixAt(n++,o.matrix)}x+=w2}wn.count=n;g.add(wn)}
    PG.giant2=giantTteok(g);PG.giant2.position.set(27,11.2,33);PG.giant2.rotation.y=.12;PG.giant2.visible=false}
  const amb=new T.AmbientLight(0xffffff,.05),dl=new T.DirectionalLight(0xfff2dc,.25);dl.position.set(-6,10,8);sc.add(amb,dl,dl.target);
  // 밝기(2026-12-26 사용자가 D판에서 고른 A): LUM=모든 빛 세기 배수 0.8, STG=무대 색 배수 0.85
  const LT=[];sc.traverse(o=>{if(o.isLight){o.intensity*=LUM;LT.push([o,o.intensity])}});
  // 손에 드는 것·머리에 쓰는 것(미터 단위, 장면에 바로 붙임)
  const mk=(geo,c)=>new T.Mesh(geo,mat(c));
  const ladle=new T.Group();{const gold=M(0xf2c230,{emissive:0x5a4200});const h=mk(new T.CylinderGeometry(.011,.011,.36,8),gold);h.position.y=.12;const bw=mk(new T.SphereGeometry(.055,14,10,0,Math.PI*2,Math.PI/2,Math.PI/2),gold);bw.material.side=T.DoubleSide;bw.position.y=.34;ladle.add(h,bw);sc.add(ladle)}
  const stickOf={},hatOf={};
  const mkStick=c=>{const g=new T.Group();const a=mk(new T.CylinderGeometry(.006,.006,.24,6),0xd9b98a);a.position.y=.1;const b2=mk(new T.CylinderGeometry(.009,.009,.06,6),c);b2.position.y=.22;g.add(a,b2);sc.add(g);g.visible=false;return g};
  const mkHat=tri=>{const g=new T.Group();if(tri){const a=mk(new T.CylinderGeometry(.14,.14,.09,3),0xf7f3e6);a.rotation.x=Math.PI/2;a.rotation.z=Math.PI;a.position.y=.13;const b2=mk(new T.BoxGeometry(.11,.09,.1),0x1c1c1c);b2.position.y=.06;g.add(a,b2)}else{const a=mk(new T.CylinderGeometry(.125,.125,.1,20),0x1a1a1a);a.position.y=.05;const b2=mk(new T.CylinderGeometry(.105,.105,.012,20),0xf4f0e0);b2.position.y=.104;g.add(a,b2);[[0xffc830,-.03,.02],[0xf08a2a,.035,.03],[0x4f9a4a,0,-.04],[0xe86a7a,.03,-.03]].forEach(([c,x,z])=>{const d=mk(new T.CylinderGeometry(.026,.026,.012,10),c);d.position.set(x,.112,z);g.add(d)})}sc.add(g);g.visible=false;return g};
  const WS=['k','s','r','p','b','d'],TEAM={k:'p',p:'p',b:'p',r:'b',s:'b',d:'b'};
  const CH={k:'kay',s:'ember',b:'bess',p:'pixie',r:'blackred',d:'deepdark'},FIT={k:'tee',s:'coat',b:'dress'};
  // 자리[x,z,몸 방향 도(0=카메라 쪽 +z, +는 화면 오른쪽), 바닥 높이]. 무대마다 그 무대 원점 기준(미터)
  const LAY={
    h1:{set:'hall',k:[0,1.9,0],s:[-.78,1.72,10],r:[1.0,1.55,-20],b:[-1.85,2.25,40],p:[1.95,2.45,-48],d:[2.75,1.35,-52]},
    h1b:{set:'hall',k:[-.75,1.95,18],s:[-.05,1.6,6],p:[-1.55,2.35,42],b:[-2.3,1.75,38],r:[1.05,1.6,-22],d:[2.05,1.75,-42]},
    h1c:{set:'hall',k:[-.75,1.95,18],p:[-1.55,2.35,42],b:[-2.3,1.75,38],r:[.9,1.6,-18],s:[1.7,2.25,-40],d:[2.45,1.5,-48]},
    p2a:{set:'pantry',d:[1.6,1.1,-30],k:[-.35,1.45,12],p:[-1.25,1.9,36],b:[.55,1.85,-6]},
    p2b:{set:'pantry',d:[1.6,1.1,-30],r:[.3,1.55,14],s:[-.65,1.85,30]},
    p2c:{set:'pantry',d:[1.6,1.1,-30],r:[.3,1.55,14],s:[-.65,1.85,30],k:[-1.6,1.5,44]},
    k3a:{set:'kitchen',k:[-2.65,.28,10],p:[-1.55,.4,-16],b:[-.2,.75,-38],r:[1.45,.35,10],s:[2.4,.25,-8],d:[3.3,.42,-28]},
    k3b:{set:'kitchen',k:[-2.65,.28,10],p:[-1.55,.4,-16],b:[.2,.75,38],r:[1.45,.35,10],s:[2.4,.25,-8],d:[3.3,.42,-28]},
    k3c:{set:'kitchen',k:[-2.65,.28,10],p:[-1.75,.45,-8],s:[-.95,.35,-30],b:[.2,.75,38],r:[1.45,.35,10],d:[3.3,.42,-28]},
    t4a:{set:'taste',p:[0,1.25,0,.24],r:[.95,1.45,-10],s:[1.8,1.5,-22],d:[2.7,1.8,-46],k:[-1.05,1.45,14],b:[-1.95,1.6,30]},
    t4b:{set:'taste',p:[0,1.25,0,.24],k:[-.95,1.45,10],b:[-1.85,1.55,26],d:[1.0,1.4,-16],r:[1.95,1.55,-32],s:[2.8,1.9,-50]},
    t4c:{set:'taste',k:[-.95,1.45,10],p:[-1.5,.95,24],b:[-2.15,1.6,30],d:[1.0,1.4,-16],r:[1.95,1.55,-32],s:[2.8,1.9,-50]},
    s5:{set:'score',s:[0,1.75,0],k:[-1.25,1.9,20],p:[-2.0,2.4,44],b:[-2.6,1.7,34],r:[1.25,1.9,-20],d:[2.15,2.05,-42]},
    f6:{set:'door',r:[.15,1.5,0],s:[-.8,1.85,14],d:[1.1,1.9,-18],k:[-1.45,4.0,152],b:[-2.4,4.15,142],p:[-3.25,3.5,122]}};
  // 팔 자세(몸 기준 가로축으로 돌림, −가 앞으로 듦). [위팔, 아래팔]
  const AP={hold:[-34,-92,0],stir:[-34,-52,8],cross:[-14,-98,52],stick:[-22,-84,14],eat:[-30,-138,48],chop:[-38,-48,12],reach:[-78,-12,0]};   // [위팔, 아래팔, 안쪽으로 비틀기]
  // 자리마다 일하는 자세: {사람:[오른팔, 왼팔]}
  const WORK={k3a:{k:['stir','stir'],p:[null,'reach'],r:['chop','chop'],s:['stir','stir'],d:['stir','stir']},k3b:{k:['stir','stir'],p:[null,'reach'],r:['chop','chop'],s:['stir','stir'],d:['stir','stir']},k3c:{k:['stir','stir'],r:['cross','cross'],s:['reach',null],d:['stir','stir']},
    h1:{r:['cross','cross'],d:['cross','cross']},p2a:{b:[null,null]},t4a:{k:['cross','cross']},t4b:{r:['cross','cross']},t4c:{},s5:{d:['cross','cross']},f6:{k:['cross','cross']}};
  const C={};
  for(const w of WS){QS.set('char',CH[w]);if(FIT[w])QS.set('fit',FIT[w]);else QS.delete('fit');reset();const _r=Math.random;Math.random=()=>0;const Mo=await kayModel();Math.random=_r;
    const {root,K}=kayInst(Mo);root.position.set(0,.03,0);sc.add(root);kayWalk(K,0,0);
    C[w]={root,K,base:null,raw:null,hy:0,hx:0,g:0,y0:.03,hh:0,yaw:0,x:0,z:0};
    const rot=(bn,ax,dg,wd)=>{const bo=K.B[bn];if(!bo)return;const R=new T.Quaternion().setFromAxisAngle(new T.Vector3(...ax),dg*Math.PI/180);if(wd){root.updateMatrixWorld(true);const Pw=new T.Quaternion(),Gw=new T.Quaternion();bo.parent.getWorldQuaternion(Pw);K.g2.getWorldQuaternion(Gw);const Rw=Gw.clone().multiply(R).multiply(Gw.clone().invert());bo.quaternion.premultiply(Pw.clone().invert().multiply(Rw).multiply(Pw))}else bo.quaternion.premultiply(R)};
    C[w].rot=rot;C[w].raw=Object.fromEntries(Object.entries(K.B).map(([n,bo])=>[n,bo.quaternion.clone()]));
    for(const [bn,ax,dg,wd] of (POSE[CH[w]]||[]))rot(bn,ax,dg,wd);
    root.updateMatrixWorld(true);{const v=new T.Vector3();K.B.head.getWorldPosition(v);C[w].hh=v.y-root.position.y;const q=new T.Quaternion();K.B.head.getWorldQuaternion(q);C[w].hq0=q.clone()}
    C[w].base=Object.fromEntries(Object.entries(K.B).map(([n,bo])=>[n,bo.quaternion.clone()]));
    const bodyN=Mo.meshes.find(m=>m.name==='body').pos.length;let bg=null;root.traverse(o=>{if(o.isSkinnedMesh&&o.geometry.attributes.position.count===bodyN)bg=o.geometry});
    if(bg){try{C[w].mo=Mouth.setup(Mo,bg,K.B.head,{id:CH[w]})}catch(e){(window.__merr=window.__merr||[]).push(w+':'+e.message)}}
    stickOf[w]=mkStick(TEAM[w]==='p'?0xff5fa8:0x16161c);hatOf[w]=mkHat(w==='r');
  }
  window.requestAnimationFrame=()=>0;
  // 조명은 여름 낮 15시 값으로 고정(동시에 여럿 돌리면 게임이 늦게 켜져 밤 조명으로 찍힌 적이 있음). 값은 게임에서 읽은 것 × LUM .8
  {const h=LT.find(([o])=>o.isHemisphereLight)[0],d=LT.find(([o])=>o.isDirectionalLight&&o!==dl)[0];h.intensity=1.6625*LUM;h.color.setRGB(232/255,227/255,243/255);h.groundColor.setRGB(97/255,88/255,98/255);h.position.set(0,1,0);d.intensity=1.1*LUM;d.color.setRGB(1,243/255,219/255);d.position.set(-220,157,-60);d.target.position.set(0,0,0);d.target.updateMatrixWorld()}
  window.__lt=LT.map(([o])=>[o.type,o.intensity,o.color.toArray(),o.groundColor?o.groundColor.toArray():0,o.position.toArray(),o.target?o.target.position.toArray():0]);
  const r=window.__R;r.setSize(W,H,false);const cam=new T.PerspectiveCamera(36,W/H,.05,300);
  const cv=document.createElement('canvas');cv.width=W;cv.height=H;const g=cv.getContext('2d');
  // 대본과 시간표를 합치고, 줄마다 이어지는 상태(구도·보이는 사람·자리·무대 효과)를 미리 풂
  const SM={},SEC={};{const st={cam:'ksr@0',on:'ksr',lay:'h1',ladle:'k',set:'hall',stick:'',eat:'',flags:{},sec:1,title:''};
    for(const x of SCR){if(x.sec){st.sec=x.sec;st.title=x.title;st.stick='';st.eat='';st.flags={}}
      for(const k of ['cam','on','lay'])if(x[k])st[k]=x[k];st.camT=x.cam?1:0;
      for(const f of (x.fx||'').split(',').filter(Boolean)){const [a,v]=f.split(':');if(a==='ladle')st.ladle=v;else if(a==='set')st.set=v;else if(a==='stick')st.stick+=v;else if(a==='eat')st.eat=v;else if(a==='noeat')st.eat='';else if(a.startsWith('no'))delete st.flags[a.slice(2)];else if(a==='sc32'){delete st.flags.sc12;st.flags.sc32=1}else st.flags[a]=1}
      const snap={...st,flags:{...st.flags},cap:x.cap,look:x.look,newCam:!!x.cam,must:!!x.cam&&(x.who==='-'||!!x.cut||/stick|giant|hats|ink|flash|sc32|eat:/.test(x.fx||'')),flash:/flash/.test(x.fx||'')};if(x.sec)SEC[x.sec]=snap;else SM[x.n]=snap}}
  const EV=tl.L.map(e=>Object.assign(e,e.sec?SEC[e.sec]:SM[e.n],e.sec?{isSec:1,d:e.sec>1?2.8:2.2,who:''}:{}));
  const L=EV.filter(e=>!e.isSec&&e.who&&e.who!=='-');
  for(const e of L)if(e.F){const q=Mouth.track(e.F,60,.8);e.op=q.open;e.rd=q.round}
  // 컷 규칙(2026-12-26 사용자 "5~7초마다, 웃음 줄에서만 짧게"). 대본의 구도를 그대로 쓰지 않고 다음 때만 바꿈:
  //  ⓪ 행동 줄·무대 효과 줄·cut 표시 줄 ① 장·자리·보이는 사람이 바뀜 ② 웃음 줄(분홍 자막·행동)이고 앞 컷에서 5초 지남 ③ 말하는 사람이 지금 화면에 없음(1.6초보다 짧은 대답은 화면 밖 목소리로 둠, 이때는 앞의 여럿 화면으로 돌아감) ④ 여럿 화면으로 바꾸는 것이고 6초 지남
  {const ids=c=>c.split('@')[0];let eff=null,tc=0,pl=null,po=null,lastG=null;for(const e of EV){const scr=e.cam,spk=(e.who||'').replace('-','').slice(0,1),inShot=eff!==null&&[...spk].every(w=>ids(eff).includes(w));
    const forced=e.isSec||eff===null||e.lay!==pl||e.on!==po,punch=e.cap||e.who==='-';let want=null;
    if(forced){want=scr;lastG=null}else if(e.must||(e.newCam&&punch&&e.t-tc>=5))want=scr;
    else if(!inShot&&!(e.d<1.6&&!punch&&ids(eff).length>=2))want=(lastG&&[...spk].every(w=>ids(lastG).includes(w)))?lastG:scr;
    else if(e.newCam&&e.t-tc>=6&&ids(scr).length>=2)want=scr;
    const cut=forced||(want&&want!==eff);if(cut){eff=want;tc=e.t}if(ids(eff).length>=2)lastG=eff;e.cam=eff;e.newCam=!!cut;e.camT0=tc;pl=e.lay;po=e.on}}
  // 컷 두 배(2026-12-27 사용자 "컷수 두배로"): 위에서 정한 컷 사이를 더 잘게 나눔. 줄이 바뀌거나 긴 줄 가운데에서 말하는 사람 단독·얼굴 가까이·둘·듣는 사람 반응·여럿을 돌아가며 씀
  const SHOTS=[];{const DOUBLE=+(window.__cutx||2),bases=EV.filter(e=>e.newCam),END=tl.end,AZ={};
    for(const x of SCR)if(x.n&&SM[x.n].cam){const m=SM[x.n],i=m.cam.split('@');(AZ[m.lay]=AZ[m.lay]||{})[i[0]]=+(i[1]||'0').split(',')[0]}
    const az=(lay,w)=>{const a=(AZ[lay]||{})[w];if(a!==undefined)return a;const y=LAY[lay][w][2];return Math.round(Math.abs(y)>90?y:y*.6)};
    const near=(lay,on,w)=>on.split('').filter(v=>v!==w&&LAY[lay][v]).sort((a,b)=>{const d=v=>Math.hypot(LAY[lay][v][0]-LAY[lay][w][0],LAY[lay][v][1]-LAY[lay][w][1]);return d(a)-d(b)});
    let k=0;bases.forEach((e0,i)=>{const a=e0.t,b=i+1<bases.length?bases[i+1].t:END;SHOTS.push({t:a,cam:e0.cam});
      const pts=[];for(const e of EV){if(e.isSec||e.t+e.d<=a||e.t>=b)continue;const nx=EV.find(q=>q.t>e.t),en=Math.min(b,nx?nx.t:END);if(e.t>a+.05)pts.push([e.t,e,0]);const st0=Math.max(a,e.t),ln=en-st0;if(ln>2.4)for(let q=1,n=Math.round(ln/2);q<n;q++)pts.push([st0+ln*q/n,e,1])}
      let lt=a;for(const [t,e,mid] of pts.sort((x,y)=>x[0]-y[0])){const prev=SHOTS[SHOTS.length-1].cam,w=(e.who||'-')[0]==='-'?e0.cam[0]:e.who[0],miss=!mid&&!prev.split('@')[0].includes(w);if(t-lt<(miss?.4:1.15)||b-t<(miss?.4:1.05))continue;if(!LAY[e.lay][w])continue;
        const z=az(e.lay,w),nb=near(e.lay,e.on,w),op=[`${w}@${z}`,`${w}@${z},4,.8`,nb[0]?`${w}${nb[0]}@${Math.round((z+az(e.lay,nb[0]))/2)}`:null,e0.cam.split('@')[0].includes(w)?e0.cam:null].filter(o=>o&&!/^(t4c-p|p2a-b)@/.test(e.lay+'-'+o));   // 옆 사람 머리가 잘리거나 자막 자리가 없는 단독 구도는 뺌
       
        if(mid&&nb[0]&&k%3===2)op.unshift(`${nb[k%2&&nb[1]?1:0]}@${az(e.lay,nb[k%2&&nb[1]?1:0])}`);   // 듣는 사람 반응
        let c=null;for(let q=0;q<op.length;q++){const o=op[(mid&&k%3===2?q:q+k)%op.length];if(o!==prev&&!(o.split('@')[0]===prev.split('@')[0]&&!/,\.8|,0\.8/.test(o+prev))){c=o;break}}
        if(!c)continue;k++;lt=t;SHOTS.push({t,cam:c})}})}
  const shotAt=t=>{let r0=SHOTS[0];for(const q of SHOTS){if(q.t<=t+.05)r0=q;else break}return r0};
  const NAME={k:['케이','#3ad6a8'],s:['세리나','#ff4a4a'],b:['베스','#ff8ad8'],p:['픽시','#bfeaff'],r:['블랙레이','#ff7a3a'],d:['딥다크','#b98aff']};
  const JUDGE={1:'케이',2:'딥다크',3:'베스',4:'픽시',5:'세리나',6:'블랙레이'};
  const sm=(a,b,x)=>{x=Math.min(1,Math.max(0,(x-a)/(b-a)));return x*x*(3-2*x)};
  const wp=(w,bn)=>{const v=new T.Vector3();C[w].K.B[bn].getWorldPosition(v);return v};
  const R=(a,b)=>{const v=Math.sin(a*12.9898+b*78.233)*43758.5453;return v-Math.floor(v)};
  let hatsNow=false;const headTop=w=>C[w].y0+C[w].hh+.27+(hatsNow&&TEAM[w]==='b'?.12:0);
  // 구도: '사람들@방위,높이각,거리배수' → 그 사람들 머리가 다 들어오는 자리
  const camOf=(spec)=>{const [ids,rest='0']=spec.split('@'),[az=0,el=5,zm=1]=rest.split(',').map(Number);const ws=ids.split('').filter(w=>C[w]);const a=az*Math.PI/180,dir=[Math.sin(a),Math.cos(a)],rt=[Math.cos(a),-Math.sin(a)];
    let cx=0,cz=0,top=0;for(const w of ws){cx+=C[w].x;cz+=C[w].z;top=Math.max(top,headTop(w))}cx/=ws.length;cz/=ws.length;
    let hw=0,dep=0;for(const w of ws){const dx=C[w].x-cx,dz=C[w].z-cz;hw=Math.max(hw,Math.abs(dx*rt[0]+dz*rt[1]));dep=Math.max(dep,dx*dir[0]+dz*dir[1])}
    const n=ws.length,Hf=Math.max(n===1?1.22:n===2?1.45:1.65,2*(hw+.5)/(W/H)),Hz=Hf*zm,d=Hz/(2*Math.tan(18*Math.PI/180))+dep,ly=top+(n===1?.13:.19)*Hz-.5*Hz;
    return {pos:[cx+dir[0]*d,ly+d*Math.tan(el*Math.PI/180),cz+dir[1]*d],look:[cx,ly,cz]}};
  let curLay=null,curSet=null,last=-1;
  const setLay=(name)=>{const Ly=LAY[name],ox=SETX[Ly.set]/10;for(const w of WS){const q=Ly[w];if(!q)continue;const c=C[w];c.x=q[0]+ox;c.z=q[1];c.yaw=q[2]*Math.PI/180;c.y0=.03+(q[3]||0);c.root.position.set(c.x,c.y0,c.z);c.root.rotation.y=c.yaw;c.hy=0;c.hx=0}curLay=name};
  const info={},capPos={};
  window.__frame=(t)=>{const dt=last<0?1/30:Math.min(.1,Math.max(0,t-last));last=t;
    const cur=EV.filter(e=>e.t<=t+.05).pop()||EV[0];const vis=cur.on,Ly=LAY[cur.lay];
    if(cur.lay!==curLay)setLay(cur.lay);
    if(cur.set!==curSet){for(const k in SG)SG[k].visible=(k===cur.set)||(k==='hall'&&cur.set==='taste');PG.draw.visible=cur.set==='hall';PG.taste.visible=cur.set==='taste';sc.background=cur.set==='door'?BG_OUT:BG_IN;curSet=cur.set}
    const fl=cur.flags;PG.ink.visible=!!fl.ink;if(fl.ink)PG.blob.scale.set(1+.12*Math.sin(t*5),1+.18*Math.sin(t*7+1),1+.1*Math.sin(t*6+2));
    for(const m of PG.steam){const u=(t*.35+m.userData.ph)%1;m.position.y=m.userData.y+u*7;m.position.x=m.userData.x+Math.sin(u*6+m.userData.ph*9)*.8;m.material.opacity=.22*(1-u);m.scale.setScalar(.3+.4*u)}
    const pop=(o,on,e)=>{o.visible=!!on;if(on){const u=Math.max(0,t-e.t0);const s=u<.35?1.25*sm(0,.35,u):1.25-.25*sm(.35,.6,u);o.scale.setScalar(Math.max(.01,s))}};
    {const ge=EV.find(e=>e.flags&&e.flags.giant&&e.sec===3);pop(PG.giant,fl.giant&&cur.sec===3,{t0:ge?ge.t:0});const g2=EV.find(e=>e.flags&&e.flags.giant2);pop(PG.giant2,fl.giant2,{t0:g2?g2.t:0})}
    PG.p1.visible=!fl.sc32;PG.p3.visible=!!fl.sc32;if(fl.sc32){const e=EV.find(e=>e.flags&&e.flags.sc32),u=t-e.t;PG.p3.scale.setScalar(1+.35*Math.max(0,1-u/.6)*Math.abs(Math.sin(u*14)))}
    try{kayWalk(C.p.K,dt,0)}catch(e){}
    hatsNow=!!fl.hats;
    // 카메라
    const sh=shotAt(t),cs=camOf(sh.cam),u=Math.min(1,(t-sh.t)/6),push=1-.035*u;
    cam.fov=36;cam.updateProjectionMatrix();cam.position.set(cs.look[0]+(cs.pos[0]-cs.look[0])*push,cs.pos[1],cs.look[2]+(cs.pos[2]-cs.look[2])*push);cam.lookAt(...cs.look);cam.updateMatrixWorld();
    const spk=cur.who&&cur.who!=='-'?cur.who[0]:null,look={};for(const pr of (cur.look||'').split(',').filter(Boolean)){const [a,b2]=pr.split('>');look[a]=b2}
    const hatsOn=fl.hats,hatT=hatsOn?(EV.find(e=>e.flags&&e.flags.hats).t):0;
    WS.forEach((w,i)=>{const c=C[w];c.root.visible=vis.includes(w)&&!!Ly[w];stickOf[w].visible=false;hatOf[w].visible=false;if(!c.root.visible)return;for(const n in c.base)c.K.B[n].quaternion.copy(c.base[n]);
      const ph=i*1.37,sp=L.some(e=>e.who.includes(w)&&t>=e.t&&t<=e.t+e.d);
      // 팔: 일하는 자세 → 젓가락 → 국자 → 먹기 순으로 덮어씀
      let ar=((WORK[cur.lay]||{})[w]||[null,null]).slice();const hasStick=cur.stick.includes(w)&&cur.set==='hall';
      if(hasStick)ar[1]='stick';if(cur.ladle===w)ar[0]='hold';if(cur.eat===w){if(cur.ladle===w)ar[1]='eat';else ar[0]='eat'}
      ['r','l'].forEach((sd2,j)=>{const nm=ar[j];if(!nm)return;for(const bn of ['clavicle_','upperarm_','lowerarm_','hand_'])c.K.B[bn+sd2].quaternion.copy(c.raw[bn+sd2]);let [ua,la,tw]=AP[nm];
        if(nm==='stir'){ua+=4*Math.sin(t*3.1+ph+j*2);la+=9*Math.sin(t*3.1+ph+j*2+1)}
        if(nm==='chop'){const fast=fl.chop?16:4,am=fl.chop?20:5;la+=am*Math.sin(t*fast+j*Math.PI);ua+=am*.4*Math.sin(t*fast+j*Math.PI)}
        if(nm==='eat'){const k2=.5+.5*Math.sin(t*4.2);ua+=10*k2;la+=22*k2}
        if(nm==='hold'){la+=3*Math.sin(t*1.3+ph)+(sp?6*Math.sin(t*5.2):0)}
        c.rot('upperarm_'+sd2,[1,0,0],ua,1);c.rot('lowerarm_'+sd2,[1,0,0],la,1);if(tw)c.rot('upperarm_'+sd2,[0,1,0],sd2==='r'?tw:-tw,1)});
      c.rot('spine_02',[1,0,0],1.2*Math.sin(t*1.75+ph),1);c.rot('pelvis',[0,0,1],.8*Math.sin(t*.45+ph),0);
      // 고개: 말하는 사람은 카메라 쪽, 듣는 사람은 말하는 사람 쪽(사람마다 반응이 조금씩 늦음). look이 있으면 그 사람 쪽
      let target=null;const hp=new T.Vector3(c.x,c.y0+c.hh+.08,c.z);
      if(look[w]&&C[look[w]])target=new T.Vector3(C[look[w]].x,C[look[w]].y0+C[look[w]].hh+.08,C[look[w]].z);
      else if(sp)target=cam.position.clone();else if(spk&&spk!==w&&C[spk].root.visible&&t>cur.t+.2+.8*R(i,cur.n))target=new T.Vector3(C[spk].x,C[spk].y0+C[spk].hh+.08,C[spk].z);
      let ty=3*Math.sin(t*.41+ph*2.3),tx=2*Math.sin(t*.33+ph*1.7);
      if(target){const a=Math.atan2(target.x-hp.x,target.z-hp.z)-c.yaw;let d=Math.atan2(Math.sin(a),Math.cos(a))*180/Math.PI;ty=Math.max(-58,Math.min(58,d));tx=Math.max(-14,Math.min(14,-(target.y-hp.y)/Math.max(.3,Math.hypot(target.x-hp.x,target.z-hp.z))*40))}
      const k=1-Math.exp(-dt*(4.5+4*R(i,99)));c.hy+=(ty-c.hy)*k;c.hx+=(tx-c.hx)*k;c.g+=((sp?1:0)-c.g)*(1-Math.exp(-dt*5));
      const nod=c.g*(2.6*Math.sin(t*6.1+ph)+1.4*Math.sin(t*9.7+ph*2));
      c.rot('spine_03',[0,1,0],c.hy*.18,1);c.rot('neck_01',[0,1,0],c.hy*.32,1);c.rot('head',[0,1,0],c.hy*.5,1);c.rot('head',[1,0,0],c.hx+nod,1);
      const gs=c.g*(14+10*Math.sin(t*3.3+ph));
      if(!ar[1]){if(w==='k')c.rot('lowerarm_l',[1,0,0],-gs,1);if(w==='r'){c.rot('lowerarm_l',[1,0,0],-gs*1.5,1);c.rot('upperarm_l',[1,0,0],-c.g*(10+8*Math.sin(t*2.3)),1)}if(w==='d')c.rot('lowerarm_l',[1,0,0],-gs*.35,1);if(w==='s')c.rot('lowerarm_l',[1,0,0],-gs*.4,1)}
      if(!ar[0]){if(w==='s')c.rot('lowerarm_r',[1,0,0],-gs,1);if(w==='p')c.rot('lowerarm_r',[1,0,0],-c.g*(18+12*Math.sin(t*4.1+ph)),1)}
      if(w==='b'||w==='d'||w==='r')c.rot('spine_03',[0,1,0],c.g*3*Math.sin(t*1.8+ph),1);
      if(w==='p'){c.rot('spine_03',[0,1,0],c.g*5*Math.sin(t*2.6),1);c.root.position.y=c.y0+.04*c.g*Math.abs(Math.sin(t*8.5))}
      if(c.mo){let o=0,rr=0;for(const e of L){if(e.who.includes(w)&&e.op&&t>=e.t&&t<e.t+e.d+.1){const q=Math.round((t-e.t)*60);if(q<e.op.length&&e.op[q]>o){o=e.op[q];rr=e.rd[q]}}}c.mo.set(o,rr)}
      c.root.updateMatrixWorld(true);
      // 손·머리에 붙는 것
      if(cur.ladle===w){const h=wp(w,'hand_r');ladle.position.set(h.x,h.y-.07,h.z);ladle.rotation.set(.12*Math.sin(t*1.3+ph),c.yaw,-.18+(sp?.1*Math.sin(t*5.2):0))}
      if(hasStick){const h=wp(w,'hand_l'),s=stickOf[w];s.visible=true;s.position.set(h.x,h.y-.04,h.z);s.rotation.set(0,c.yaw,.15)}
      if(hatsOn&&TEAM[w]==='b'){const h=hatOf[w],hq=new T.Quaternion();c.K.B.head.getWorldQuaternion(hq);const rq=new T.Quaternion().setFromAxisAngle(new T.Vector3(0,1,0),c.yaw);const dq=hq.clone().multiply(c.hq0.clone().invert());const off=new T.Vector3(0,HATY[w],HATZ[w]||0).applyQuaternion(dq.clone().multiply(rq));const hpw=wp(w,'head');const drop=Math.max(0,1-(t-hatT)/.45);h.visible=true;h.position.set(hpw.x+off.x,hpw.y+off.y+drop*drop*.8,hpw.z+off.z);h.quaternion.copy(dq.multiply(rq))}
    });
    ladle.visible=!!(C[cur.ladle]&&C[cur.ladle].root.visible);
    if(C.p.K.dust)C.p.K.dust.visible=C.p.root.visible;
    if(!window.__noimg){r.render(sc,cam);g.drawImage(r.domElement,0,0,W,H)}   // CHECK는 자리 계산만 필요해 그리지 않음(빠름)
    const stroke=(txt,x,y,sz,col,lw=8)=>{g.font=`900 ${sz}px KR`;const mw=g.measureText(txt).width;if(mw>W-140){sz=Math.floor(sz*(W-140)/mw);g.font=`900 ${sz}px KR`}g.textAlign='center';g.lineJoin='round';g.lineWidth=lw;g.strokeStyle='rgba(0,0,0,.85)';g.strokeText(txt,x,y);g.fillStyle=col;g.fillText(txt,x,y);return g.measureText(txt).width};
    // 머리 자리(화면)
    const heads=WS.filter(w=>C[w].root.visible).map(w=>{const a=wp(w,'head');a.y+=.1;const d=a.distanceTo(cam.position);a.project(cam);return {w,x:(a.x+1)/2*W,y:(1-a.y)/2*H,r:.15/(d*Math.tan(18*Math.PI/180))*H/2,z:a.z}}).filter(h=>h.z<1);
    info.heads=heads;info.cap=null;info.sub=null;info.n=cur.n||0;info.cam=sh.cam;
    if(cur.flash){const u2=t-cur.t-cur.d+.25;if(u2>0&&u2<.7){g.fillStyle=`rgba(255,240,250,${.9*(1-u2/.7)})`;g.fillRect(0,0,W,H)}}
    // 제목: 처음엔 큰 제목, 장이 바뀔 때는 장 이름
    if(t<3.3){const a=sm(0,.4,t)*(1-sm(2.8,3.3,t));g.fillStyle=`rgba(20,10,10,${.55*(1-sm(2.8,3.3,t))})`;g.fillRect(0,0,W,H);g.globalAlpha=a;stroke('하루 분식집',W/2,150,60,'#ffd34a',10);stroke('떡볶이 대결',W/2,268,112,'#fff',16);stroke('분홍팀 케이 · 픽시 · 베스   vs   검정팀 블랙레이 · 세리나 · 딥다크',W/2,338,36,'#ff9fc8',9);g.globalAlpha=1}
    else if(cur.isSec&&cur.sec>1){const u2=t-cur.t,a=sm(0,.25,u2)*(1-sm(2.4,2.8,u2)),s=u2<.2?.7+.3*u2/.2*1.1:u2<.32?1.1-(u2-.2)/.12*.1:1;g.fillStyle=`rgba(20,10,10,${.4*a})`;g.fillRect(0,0,W,H);g.save();g.globalAlpha=a;g.translate(W/2,250);g.scale(s,s);stroke('#'+cur.sec+' '+cur.title,0,0,112,'#fff',16);stroke('이번 심사: '+JUDGE[cur.sec],0,76,44,'#ffd34a',10);g.restore()}
    if(t>=3.3&&!(cur.isSec&&cur.sec>1)){g.font='700 30px KR';g.textAlign='left';const lab='#'+cur.sec+' '+cur.title+'  ·  심사 '+JUDGE[cur.sec];const wd=g.measureText(lab).width;g.fillStyle='rgba(0,0,0,.5)';g.fillRect(40,40,wd+36,52);g.fillStyle='#fff';g.fillText(lab,58,77)}
    const subs=L.filter(e=>t>=e.t-.05&&t<=e.t+e.d+.35);if(subs.length){const la=subs[subs.length-1];const nm=la.who.length>1?(la.who.length>3?'다 같이':'분홍팀'):NAME[la.who][0],tm=TEAM[la.who[0]];g.font='900 34px KR';const nw=g.measureText(nm).width;g.fillStyle=la.who.length>3?'#ffd34a':tm==='p'?'#ff7fb2':'#26262e';g.fillRect(W/2-nw/2-18,H-262,nw+36,48);g.fillStyle=la.who.length>3?'#111':tm==='p'?'#111':'#fff';g.textAlign='center';g.fillText(nm,W/2,H-226);
      const w1=stroke(la.ko,W/2,H-128,58,'#ffffff',10),w2=stroke(la.en,W/2,H-66,34,'#fff200',7);info.sub=[W/2-Math.max(w1,w2,nw+36)/2,H-262,W/2+Math.max(w1,w2,nw+36)/2,H-40]}
    // 분홍 예능 자막(사람 몸을 피해 놓음)
    {const act=EV.filter(e=>e.cap&&!e.isSec&&t>=3.3&&t-e.t-.15>=0&&t-e.t-.15<=2.3).pop();for(const e of act?[act]:[]){const cap=e.cap,u2=t-e.t-.15;const s=u2<.18?.6+.4*u2/.18*1.15:u2<.3?1.15-(u2-.18)/.12*.15:1;
      const key=e.n+'|'+sh.t;let best=capPos[key];
      if(!best){   // 자리는 컷마다 한 번만 정함(머리 상자 + 어깨~골반 상자를 피함). 자리가 없으면 글자를 줄여 다시 찾음
        const bodies=[];for(const h of heads){const pv=wp(h.w,'pelvis');pv.project(cam);const py=(1-pv.y)/2*H;bodies.push([h.x-1.3*h.r,h.x+1.3*h.r,h.y-1.6*h.r,h.y+1.4*h.r],[h.x-2.4*h.r,h.x+2.4*h.r,h.y+1.3*h.r,Math.max(py+40,h.y+3*h.r)])}
        bodies.push([0,560,0,110],[W/2-560,W/2+560,H-270,H]);
        const cand=[[W/2,128],[W*.7,128],[W*.36,128],[W*.82,128],[W*.24,170],[W*.2,260],[W*.8,260],[W*.18,380],[W*.82,380],[W/2,300],[W*.18,520],[W*.82,520],[W*.18,660],[W*.82,660],[W/2,560]];
        for(const s0 of [84,66,52]){g.font=`900 ${s0}px KR`;let tw=g.measureText(cap).width,sz=s0;if(tw>700){sz=Math.max(46,Math.floor(s0*700/tw));g.font=`900 ${sz}px KR`;tw=g.measureText(cap).width}
          const cw=tw*1.15/2+16,ch=sz*.72;let bd=-1e9,bb=null;
          for(const [c0x,cy0] of cand){const cx=Math.min(Math.max(c0x,cw+30),W-cw-30),cy=Math.max(cy0,ch+50);let d=1e9;for(const [x0,x1,y0,y1] of bodies){const ex=Math.max(x0-(cx+cw),(cx-cw)-x1),ey=Math.max(y0-(cy+ch),(cy-ch)-y1);d=Math.min(d,ex>0&&ey>0?Math.hypot(ex,ey):Math.max(ex,ey))}if(d>bd+1&&!(bd>=30&&d>=30)){bd=d;bb=[cx,cy,d,sz,cw,ch]}}
          if(!best||bd>best[2])best=bb;if(bd>=8)break}
        capPos[key]=best}
      const sz=best[3],cw=best[4],ch=best[5];
      info.cap=[best[0]-cw,best[1]-ch,best[0]+cw,best[1]+ch,Math.round(best[2])];
      g.save();g.translate(best[0],best[1]);g.rotate(-.04);g.scale(s,s);g.globalAlpha=1-sm(2.0,2.3,u2);g.font=`900 ${sz}px KR`;g.textAlign='center';g.lineJoin='round';g.lineWidth=sz*.3;g.strokeStyle='rgba(0,0,0,.9)';g.strokeText(cap,0,0);g.lineWidth=sz*.13;g.strokeStyle='#fff';g.strokeText(cap,0,0);g.fillStyle='#ff3f98';g.fillText(cap,0,0);g.restore()}}
    if(t>tl.end-1.2){g.fillStyle=`rgba(0,0,0,${sm(tl.end-1.2,tl.end,t)})`;g.fillRect(0,0,W,H)}
    return window.__noimg?'':cv.toDataURL('image/jpeg',.9)};
  const HATY={r:.11,s:.12,d:.12},HATZ={};window.__HAT=[HATY,HATZ];window.__info=info;
  window.__lines=EV.map(e=>({n:e.n||0,sec:e.isSec?e.sec:0,t:e.t,d:e.d,who:e.who||'',cam:e.cam,on:e.on,cap:e.cap||'',newCam:!!e.newCam}));
  window.__shots=SHOTS;window.__dbg={lt:window.__lt,merr:window.__merr,mo:Object.fromEntries(WS.map(w=>[w,!!C[w].mo])),hh:Object.fromEntries(WS.map(w=>[w,+C[w].hh.toFixed(2)]))};
},[POSE,tl,SCR,W,H,+(process.env.LUM||.8),+(process.env.STG||.85)]);

if(process.env.DBG){console.log(JSON.stringify(await p.evaluate(()=>window.__dbg)),errs.slice(0,3));await b.close();process.exit(0)}
if(process.env.STILLS){const TS=process.env.STILLS==='shots'?(await p.evaluate(()=>window.__shots)).filter(q=>q.t>=t0&&q.t<t1).map(q=>+(q.t+.6).toFixed(2)):process.env.STILLS.split(',').map(Number);for(const t of TS){let d;for(let u=t-1.0;u<=t+1e-6;u+=.2)d=await p.evaluate(t=>window.__frame(t),u);fs.writeFileSync(OUT+'_'+t.toFixed(1).padStart(5,'0')+'.jpg',Buffer.from(d.split(',')[1],'base64'))}console.log(errs.slice(0,3));await b.close();process.exit(0)}
if(process.env.CHECK){   // 줄마다 가운데 시각에서: 말하는 사람 얼굴이 화면 안인지, 얼굴이 자막·분홍 자막에 가리는지, 화면 안 얼굴 수
  const LN=await p.evaluate(()=>{window.__noimg=1;return window.__lines});const bad=[];let off=0;const cnt={};let nShot=0,shots=[],prev=null;
  shots=(await p.evaluate(()=>window.__shots)).map(q=>({...q,n:Math.round(q.t)}));const LC=[...LN,...shots.map((q,i)=>({n:'컷'+i,t:q.t,d:1,who:'-',sm:1}))].sort((x,y)=>x.t-y.t);
  for(let i=0;i<shots.length;i++)shots[i].d=(i+1<shots.length?shots[i+1].t:tl.end)-shots[i].t;
  for(const e of LC){if(e.sec)continue;const tm=e.t+(e.sm?.5:Math.min(e.d*.6,.7));for(let u=tm-.4;u<tm;u+=.2)await p.evaluate(t=>window.__frame(t),u);await p.evaluate(t=>window.__frame(t),tm);const I=await p.evaluate(()=>window.__info);
    const inF=(I.heads||[]).filter(h=>h.x>h.r*.6&&h.x<W-h.r*.6&&h.y>h.r*.7&&h.y<H);if(!e.sm)cnt[inF.length]=(cnt[inF.length]||0)+1;
    for(const w of e.who.replace('-','').slice(0,1)){const h=I.heads.find(h=>h.w===w);if((!h||h.x<h.r||h.x>W-h.r||h.y<h.r*.8||h.y>H-262-h.r)&&e.d<1.6&&!e.cap)off++;else if(!h||h.x<h.r||h.x>W-h.r||h.y<h.r*.8||h.y>H-262-h.r)bad.push(`${e.n} 말하는 사람 ${w} 얼굴이 화면 밖/자막 자리 (${h?Math.round(h.x)+','+Math.round(h.y):'안 보임'}) ${I.cam}`)}
    if(I.sub)for(const h of inF){if(h.y+h.r>I.sub[1]&&h.x+h.r>I.sub[0]&&h.x-h.r<I.sub[2])bad.push(`${e.n} 자막이 ${h.w} 얼굴을 가림 ${I.cam}`)}
    if(I.cap){for(const h of inF){if(h.x+h.r>I.cap[0]&&h.x-h.r<I.cap[2]&&h.y+h.r>I.cap[1]&&h.y-h.r<I.cap[3])bad.push(`${e.n} 분홍 자막이 ${h.w} 얼굴을 가림 ${I.cam}`)}if(I.cap[4]<0)bad.push(`${e.n} 분홍 자막이 몸에 걸침(${I.cap[4]}) ${I.cam}`)}
    if(inF.length>5)bad.push(`${e.n} 화면에 ${inF.length}명 ${I.cam}`)}
  console.log('줄',LN.filter(e=>!e.sec).length,'화면 안 얼굴 수별 줄 수',JSON.stringify(cnt));console.log('구도 수',shots.length,'평균',(tl.end/shots.length).toFixed(1)+'초','2초 미만',shots.filter(s=>s.d<2).length,'4초 이상',shots.filter(s=>s.d>=4).length,'9초 초과',shots.filter(s=>s.d>9).map(s=>s.n+':'+s.d.toFixed(1)).join(' '));
  console.log('화면 밖 목소리(짧은 대답)',off);console.log('문제',bad.length);bad.forEach(x=>console.log(' ',x));console.log(errs.slice(0,3));await b.close();process.exit(0)}
const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate',String(fps),'-c:v','mjpeg','-i','-','-c:v','libx264','-preset','veryfast','-crf','14','-pix_fmt','yuv420p',OUT]);
const N=Math.round((t1-t0)*fps),st=Date.now();
for(let u=Math.max(0,t0-1.5);u<t0;u+=1/fps)await p.evaluate(t=>window.__frame(t),u);   // 조각 이음매에서 고개·입이 튀지 않게 미리 돌림
for(let i=0;i<N;i++){const t=t0+i/fps;const d=await p.evaluate(t=>window.__frame(t),t);if(!ff.stdin.write(Buffer.from(d.split(',')[1],'base64')))await new Promise(r=>ff.stdin.once('drain',r));
  if(i%300===0)console.log(`${i}/${N} ${((Date.now()-st)/1000/(i+1)).toFixed(2)}s/장`)}
ff.stdin.end();await new Promise(r=>ff.on('close',r));console.log('끝',errs.slice(0,3));await b.close()})();
