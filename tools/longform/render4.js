// 롱폼 4화 "아홉 명 자기소개"(2026-12-12) 그림 만들기: node tools/longform/render4.js <timeline.json> <한글글꼴.ttf> <저장.mp4> [시작초] [끝초] [fps]
// 1~3화 인물 아홉 명(케이·세리나·베스·잭·오크·픽시·블랙레이·네이비스·딥다크)을 브라이언트 파크 B 잔디밭 앞 길에 한 줄(살짝 굽은 줄)로 세우고, 케이가 한 명씩 소개한다.
// render2.js(입 찾기·낮밤 기다림)를 바탕으로 아홉 명에 맞춤. 화면: W 아홉 다, G 말하는 사람과 양옆, U 상체, F 얼굴(사람을 숨기지 않음)
// 시험: STILLS=초,초(그 시각 장면 jpg), MT=1(입 시험), DBG=1
const {chromium}=require('playwright'),fs=require('fs'),{spawn}=require('child_process');
const [TL,FONT,OUT,T0='0',T1='',FPS='30']=process.argv.slice(2);const tl=JSON.parse(fs.readFileSync(TL,'utf8'));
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
await p.waitForFunction(()=>window.__TA&&window.__TA.ENV.hs!==undefined,null,{timeout:90000}).catch(()=>console.log('낮밤 적용 안 됨'));await p.waitForTimeout(2500);   // 낮 15시 하늘이 적용될 때까지 기다림
await p.addScriptTag({path:__dirname+'/../characters/mouth.js'});
await p.evaluate(async([POSE,tl,W,H])=>{const T=THREE,sc=window.__scene,{QS,kayModel,kayInst,kayWalk,reset}=window.__TA,wk=window.__walker;
  const f=new FontFace('KR','url(/__kr.ttf)');await f.load();document.fonts.add(f);
  sc.traverse(o=>{if(o.isMesh)o.visible=true});if(wk.P)wk.P.root.traverse(o=>o.visible=false);
  const WS=['o','j','s','b','k','p','n','r','d'],IX={};WS.forEach((w,i)=>IX[w]=i);   // 왼쪽부터. 케이가 가운데
  const CH={k:'kay',s:'ember',b:'bess',j:'jack',o:'oak',p:'pixie',r:'blackred',n:'navis',d:'deepdark'},FIT={k:'tee',s:'coat',b:'dress',j:'suit_01'};
  const GX=244.1,GZ=814.0,VP=[244.1,820.5],POS={},C={},TOP={o:.52,r:.3};
  WS.forEach((w,i)=>{const u=i-4;POS[w]=[GX+u*.6,GZ+.045*u*u]});
  for(const w of WS){QS.set('char',CH[w]);if(FIT[w])QS.set('fit',FIT[w]);else QS.delete('fit');reset();const _r=Math.random;Math.random=()=>0;const M=await kayModel();Math.random=_r;
    const {root,K}=kayInst(M);const [x,z]=POS[w];root.position.set(x,0.0,z);root.rotation.y=Math.atan2(VP[0]-x,VP[1]-z);sc.add(root);kayWalk(K,0,0);
    const rc=new T.Raycaster();rc.camera=new T.PerspectiveCamera();rc.set(new T.Vector3(x,60,z),new T.Vector3(0,-1,0));const h=rc.intersectObjects(sc.children,true).filter(q=>q.object.isMesh&&!Object.values(C).some(c=>{let f=false;c.root.traverse(o=>{if(o===q.object)f=true});return f}));if(h.length)root.position.y=h[0].point.y;
    C[w]={root,K,base:null,hy:0,hx:0,g:0,y0:0,hh:0};
    const rot=(bn,ax,dg,wd)=>{const bo=K.B[bn];if(!bo)return;const R=new T.Quaternion().setFromAxisAngle(new T.Vector3(...ax),dg*Math.PI/180);if(wd){root.updateMatrixWorld(true);const Pw=new T.Quaternion(),Gw=new T.Quaternion();bo.parent.getWorldQuaternion(Pw);K.g2.getWorldQuaternion(Gw);const Rw=Gw.clone().multiply(R).multiply(Gw.clone().invert());bo.quaternion.premultiply(Pw.clone().invert().multiply(Rw).multiply(Pw))}else bo.quaternion.premultiply(R)};
    C[w].rot=rot;for(const [bn,ax,dg,wd] of (POSE[CH[w]]||[]))rot(bn,ax,dg,wd);
    root.updateMatrixWorld(true);C[w].y0=root.position.y;{const v=new T.Vector3();K.B.head.getWorldPosition(v);C[w].hh=v.y-root.position.y}
    C[w].base=Object.fromEntries(Object.entries(K.B).map(([n,bo])=>[n,bo.quaternion.clone()]));
    // 입(2026-12-12 롱폼1 알림·사용자 선택): 공용 입 모듈 tools/characters/mouth.js(인물별 입 속·이·혀 값, .claude/skills/talk-mouth). 머리 크기 ms는 카메라 거리용
    const bodyN=M.meshes.find(m=>m.name==='body').pos.length;let bg=null;root.traverse(o=>{if(o.isSkinnedMesh&&o.geometry.attributes.position.count===bodyN)bg=o.geometry});
    if(bg){const r0=bg.attributes.position.array,n=bodyN,hb=M.bones.find(q=>q.name==='head').head,cnt={};for(let i=0;i<n;i++){const x=r0[i*3],y=r0[i*3+1],z=r0[i*3+2];if(Math.abs(x)<.05&&z>hb[2]+.6&&y>hb[1]-.5&&y<hb[1]-.12){const k=Math.round(y*200);cnt[k]=(cnt[k]||0)+1}}
      const mk=+Object.keys(cnt).sort((a,b)=>cnt[b]-cnt[a])[0],SLr=mk/200;let zs=0;for(let i=0;i<n;i++)if(Math.abs(r0[i*3])<.05&&Math.abs(r0[i*3+1]-SLr)<.006&&r0[i*3+2]>zs)zs=r0[i*3+2];C[w].ms=(zs-hb[2])/.93||1;
      try{C[w].mo=Mouth.setup(M,bg,K.B.head,{id:CH[w]})}catch(e){(window.__merr=window.__merr||[]).push(w+':'+e.message)}}
  }
  for(const e of tl.L)if(e.F){const q=Mouth.track(e.F,60,.8);e.op=q.open;e.rd=q.round}   // 줄마다 소리 → 입 벌림·오므림(60분의 1초 단위)
  try{window.__TA.applyEnv(5)}catch(e){}
  window.requestAnimationFrame=()=>0;   // 게임 반복을 멈춘다(우리가 직접 그림)
  const r=window.__R;r.setSize(W,H,false);const cam=new T.PerspectiveCamera(42,W/H,.1,1500);
  const cv=document.createElement('canvas');cv.width=W;cv.height=H;const g=cv.getContext('2d');
  const L=tl.L.filter(e=>e.who||e.act),SEC=tl.L.filter(e=>e.sec);
  const NAME={k:['KAY','#3ad6a8'],s:['SERENA','#ff4a4a'],b:['BESS','#ff8ad8'],j:['JACK','#5aa9ff'],o:['OAK','#9ad65a'],p:['PIXIE','#bfeaff'],r:['BLACKRAY','#ff7a3a'],n:['NAVIS','#38e8ff'],d:['DEEPDARK','#b98aff']};
  const SIMT={1:['(다 같이) 안녕!!','(All) Hello!!'],95:['(다 같이) 아이스크림!!','(All) Ice cream!!']};
  const CAP={5:'Spell check',7:'Denied',9:'Ice cream truck',11:'Spice addict',12:'Crime',15:'Excuses',19:'Advanced tech',22:'Scary button',26:'5 a.m. shift',28:'1/9',31:'Always me',33:'Very',35:'Hide-and-seek pro',37:'Right next to it',40:'Third lunch',43:'Good rain',47:'Past tense',48:'Sunglasses dog',52:"Cat's side",56:'Handsome blobs',59:'Bye, balloon',61:'STOP',64:'Silence…',65:'Audience of one',72:'Navi song',76:'On purpose',79:'Fair question',85:'40% accurate',88:'Plot twist',90:'Meltdown',95:'ICE CREAM!'};   // 2026-12-13 사용자 "기본 언어 영어, 아래 한글 자막 빼고 다 영어"
  const E=n=>L.find(e=>e.n===n&&e.who),e54=E(54),e89=E(89),e94=E(94),A90=L.find(e=>e.n===90&&!e.who);
  // 딴소리 때 보는 곳: 줄 번호 → {인물:[좌우,위아래]}(+는 화면 오른쪽·아래). 말하는 사람 말고 한두 명만 따라 봄
  const LOOK={9:{p:[40,4],k:[-20,0]},20:{r:[10,24],b:[-30,10],d:[-26,8]},48:{n:[38,2],r:[30,0]},57:{b:[34,-22],s:[30,-18]},67:{j:[30,-6],p:[-34,-10]},68:{p:[-38,-10],j:[24,-4]},77:{s:[40,0],k:[-26,0],b:[-20,0]}};
  const HOP=[1,9,36,45,47,68,75,84,94,95];   // 픽시가 신나서 통통 뛰는 줄
  // 화면 고르기(G·U·F에서도 옆 사람은 그대로 보임): 같이 말하는 줄·소개 첫 줄은 W, 짧은 줄은 G, 나머지는 U·G·F를 번갈아
  {const cyc=['U','G','F','U','F','G'],FORCE={2:'G',7:'G',61:'F',63:'U',85:'F',89:'F',91:'W',94:'G'};let k=0,sec1=false;
    for(const e of tl.L){if(e.sec){sec1=true;continue}if(!e.who)continue;
      if(FORCE[e.n])e.shot=FORCE[e.n];else if(e.sim||sec1)e.shot='W';else if(e.d<1.1)e.shot='G';else e.shot=cyc[k++%cyc.length];sec1=false}}
  for(const w of WS){C[w].root.updateMatrixWorld(true);C[w].hp0=new T.Vector3();C[w].K.B.head.getWorldPosition(C[w].hp0)}
  const R=(a,b)=>{const v=Math.sin(a*12.9898+b*78.233)*43758.5453;return v-Math.floor(v)};
  const sm=(a,b,x)=>{x=Math.min(1,Math.max(0,(x-a)/(b-a)));return x*x*(3-2*x)};
  const wp=(w,bn)=>{const v=new T.Vector3();C[w].K.B[bn].getWorldPosition(v);return v};
  const box=(w,q)=>{const v=C[w].hp0,tp=TOP[w]||.24;let ok=true;for(const [ox,oy] of [[-.17,tp],[.17,tp],[-.17,-.12],[.17,-.12]]){const s=v.clone().add(new T.Vector3(ox,oy,0)).project(cam);if(s.x<-q||s.x>q||s.y>.93||s.y<-.9||s.z>1)ok=false}return ok};
  // 카메라 자리 미리 계산(W: 아홉 다, G: 말하는 사람+양옆이 다 들어올 때까지 물러섬)
  const FITC={};const fit=(ws,ax,az,d0,ly)=>{const dx=VP[0]-ax,dz=VP[1]-az,l=Math.hypot(dx,dz);let dist=d0;for(let k=0;k<40;k++){cam.position.set(ax+dx/l*dist,ly+.12,az+dz/l*dist);cam.lookAt(ax,ly,az);cam.updateMatrixWorld();if(ws.every(w=>box(w,.93)))break;dist+=.12}return [cam.position.toArray(),[ax,ly,az]]};
  FITC.W=fit(WS,GX,GZ+.25,3.2,1.42);
  for(const w of WS){const i=IX[w],nb=WS.slice(Math.max(0,i-1),i+2),[x,z]=POS[w],ax=x*.8+GX*.2;FITC['G'+w]=fit(nb,ax,z,1.6,1.46)}
  let last=-1;
  window.__frame=(t)=>{const dt=last<0?1/30:Math.min(.1,Math.max(0,t-last));last=t;
    let cur=null;for(const e of L){if(e.t<=t)cur=e;else break}
    const speaking=w=>L.some(e=>e.who===w&&t>=e.t&&t<=e.t+e.d);
    const lastSpk=(()=>{let s=null;for(const e of L){if(e.t>t)break;if(e.who&&!e.sim)s=e.who}return s})();
    try{kayWalk(C.p.K,dt,0)}catch(e){}   // 픽시 요정 가루 움직임
    const HY={};for(const w of WS)HY[w]=C[w].y0+C[w].hh;
    const allRight=e94&&t>e94.t+.4, allSim=L.some(e=>e.sim&&t>=e.t&&t<=e.t+e.d);
    for(const w of WS){const c=C[w],i=IX[w];for(const n in c.base)c.K.B[n].quaternion.copy(c.base[n]);
      const ph=i*1.37,sp=speaking(w);
      c.rot('spine_02',[1,0,0],(w==='o'?.8:1.2)*Math.sin(t*(w==='o'?1.2:1.75)+ph),1);c.rot('pelvis',[0,0,1],.8*Math.sin(t*.45+ph),0);
      // 고개: 말하는 사람은 카메라 쪽, 듣는 사람은 말하는 사람 쪽(멀수록 많이 돌리고, 키 차이만큼 올려다보거나 내려다봄)
      // 고개(2026-12-12 사용자 "고개 다 같이 움직이는 거 어색함"): 듣는 사람마다 반응 시간(0.15~1.1초)·속도가 다르고, 말하는 사람을 다 보지 않음(일부는 반만 돌리거나 딴 데를 봄)
      let ty=(4-i)*2.5+4*Math.sin(t*.41+ph*2.3),tx=2*Math.sin(t*.33+ph*1.7);
      let tg=null;for(const e of L){if(e.t>t)break;if(!e.who||e.sim)continue;if(e.who===w||e.t+.15+.95*R(i,e.n)<=t)tg=e}
      if(!sp&&tg&&tg.who!==w&&!allSim){const di=IX[tg.who]-i,full=Math.sign(di)*Math.min(42,16+5*Math.abs(di)),ch=R(i+11,tg.n),tl0=Math.max(-14,Math.min(14,-(HY[tg.who]-HY[w])*32));
        if(ch<.6){ty=full;tx=tl0}else if(ch<.85){ty=full*.5+ty*.5;tx=tl0*.5}else{ty+=(R(i+3,tg.n)-.5)*36;tx+=(R(i+5,tg.n)-.5)*10}}
      if(allSim)ty+=(R(i,7)-.5)*16;
      for(const n in LOOK){const e=L.find(q=>q.n===+n&&q.who),v=LOOK[n][w];if(e&&v&&t>e.t-.2+.3*R(i,+n)&&t<e.t+e.d+.5){ty=v[0];tx=v[1]}}
      if(e89&&w==='k'&&t>e89.t&&A90&&t<A90.t+A90.d+.3){ty=0;tx=14}   // 고개 숙임
      if(allRight&&t>e94.t+.4+.5*R(i,94)){ty=44-6*R(i,95);tx=0}
      const k=1-Math.exp(-dt*(w==='o'?3.5:4.5+4*R(i,99)));c.hy+=(ty-c.hy)*k;c.hx+=(tx-c.hx)*k;c.g+=((sp||(allSim&&L.some(e=>e.sim&&e.who===w&&t>=e.t&&t<=e.t+e.d))?1:0)-c.g)*(1-Math.exp(-dt*5));
      const nod=c.g*(w==='o'?(1.8*Math.sin(t*3.2+ph)):(2.6*Math.sin(t*6.1+ph)+1.4*Math.sin(t*9.7+ph*2)));
      c.rot('neck_01',[0,1,0],c.hy*.4,1);c.rot('head',[0,1,0],c.hy*.6,1);c.rot('head',[1,0,0],c.hx+nod,1);
      // 손짓(1~3화와 같음)
      const gs=c.g*(14+10*Math.sin(t*3.3+ph));
      if(w==='k')c.rot('lowerarm_l',[1,0,0],-gs,1);
      if(w==='s'){c.rot('lowerarm_r',[1,0,0],-gs,1);c.rot('lowerarm_l',[1,0,0],-gs*.4,1)}
      if(w==='b')c.rot('spine_03',[0,1,0],c.g*3*Math.sin(t*1.8),1);
      if(w==='j'){const g2=c.g*(9+6*Math.sin(t*2.6+ph));c.rot('lowerarm_l',[1,0,0],-g2,1)}
      if(w==='o'){const g2=c.g*(12+8*Math.sin(t*1.6+ph));c.rot('lowerarm_r',[1,0,0],-g2,1);c.rot('lowerarm_l',[1,0,0],-g2*.7,1)}
      if(w==='p'){const g2=c.g*(18+12*Math.sin(t*4.1+ph));c.rot('lowerarm_r',[1,0,0],-g2,1);c.rot('spine_03',[0,1,0],c.g*5*Math.sin(t*2.6),1)}
      if(w==='r'){c.rot('lowerarm_l',[1,0,0],-gs*1.5,1);c.rot('upperarm_l',[1,0,0],-c.g*(10+8*Math.sin(t*2.3)),1);c.rot('spine_03',[0,1,0],c.g*4*Math.sin(t*2.6),1)}
      if(w==='d'){c.rot('spine_03',[0,1,0],c.g*3*Math.sin(t*1.6),1);c.rot('lowerarm_l',[1,0,0],-gs*.35,1)}
      if(w==='n')c.rot('head',[0,0,1],c.g*2*Math.sin(t*1.1),0);
      // 블랙레이: "Hi mom"에서 카메라에 손 흔들기(줄 54, 손이 얼굴 높이)
      if(w==='r'&&e54){const a=sm(e54.t+1.0,e54.t+1.4,t)*(1-sm(e54.t+2.6,e54.t+3.0,t));if(a>0){c.rot('upperarm_l',[1,0,0],-48*a,1);c.rot('lowerarm_l',[1,0,0],-62*a,1);c.rot('lowerarm_l',[0,0,1],24*a*Math.sin(t*9),1)}}
      // 픽시 통통 뛰기
      if(w==='p'){const on=L.some(e=>e.who==='p'&&HOP.includes(e.n)&&t>=e.t-.05&&t<=e.t+e.d+.15);c.hs=(c.hs||0)+((on?1:0)-(c.hs||0))*(1-Math.exp(-dt*8));c.root.position.y=c.y0+.04*c.hs*Math.abs(Math.sin(t*8.5))}
    }
    for(const w of WS){const c=C[w];if(!c.mo)continue;let o=0,rr=0;for(const e of L){if(e.who===w&&e.op&&t>=e.t&&t<e.t+e.d+.1){const k=Math.round((t-e.t)*60);if(k<e.op.length&&e.op[k]>o){o=e.op[k];rr=e.rd[k]}}}if(window.__mt){o=window.__mt.v;rr=0}c.mo.set(o,rr)}
    for(const w of WS)C[w].root.updateMatrixWorld(true);
    // 카메라
    const e2=L.filter(e=>e.who&&e.t<=t+.05).pop();let sh=e2?e2.shot:'W',sw=e2?e2.who:'k',st=e2?e2.t:0;
    if(t<3.2)sh='W';if(cur&&!cur.who){if(cur.n===90){sh='F';sw='k'}else sh='W'}
    const dr=Math.sin(t*.37)*.015,dz=Math.sin(t*.29)*.01,push=1-.035*Math.min(1,(t-st)/4);let cp,lp;
    if(sh==='U'||sh==='F'){const hp=C[sw].hp0,[x,z]=POS[sw],dx=VP[0]-x,dz2=VP[1]-z,l=Math.hypot(dx,dz2),ms=.55+.45*(C[sw].ms||1),up=sw==='o'?.07:0,P={F:[.95,0,-.09],U:[1.6,-.02,-.33]}[sh],d=P[0]*push*ms;
      cp=[hp.x+dx/l*d+dr*.5,hp.y+P[1]+up+dz*.5,hp.z+dz2/l*d];lp=[hp.x,hp.y+P[2]*ms+up,hp.z]}
    else{const [c0,l0]=sh==='W'?FITC.W:FITC['G'+sw],pk=sh==='W'?1:push;cp=[l0[0]+(c0[0]-l0[0])*pk+dr,c0[1]+dz,l0[2]+(c0[2]-l0[2])*pk];lp=l0}
    if(window.__faceCam){const w=window.__faceCam,hp=wp(w,'head');const [x,z]=POS[w],dx=VP[0]-x,dz2=VP[1]-z;const an=Math.atan2(dx,dz2)+((window.__mt&&window.__mt.a)||0),s=C[w].ms||1;cp=[hp.x+Math.sin(an)*.42*s,hp.y+.01*s,hp.z+Math.cos(an)*.42*s];lp=[hp.x,hp.y,hp.z]}
    cam.position.set(...cp);cam.lookAt(...lp);cam.updateMatrixWorld();
    // 보이는 사람: U·F는 말하는 사람만, G는 얼굴이 화면 안에 다 들어오는 사람만(잘린 얼굴 안 나오게)
    for(const w of WS)C[w].root.visible=window.__faceCam?w===window.__faceCam:true;   // 2026-12-12 사용자 "사람이 있다가 사라지는 오류": 화면에 따라 사람을 숨기지 않음
    if(C.p.K.dust)C.p.K.dust.visible=C.p.root.visible;
    r.render(sc,cam);g.drawImage(r.domElement,0,0,W,H);
    // 글자
    const stroke=(txt,x,y,sz,col,lw=8)=>{g.font=`900 ${sz}px KR`;const mw=g.measureText(txt).width;if(mw>W-140){sz=Math.floor(sz*(W-140)/mw);g.font=`900 ${sz}px KR`}g.textAlign='center';g.lineJoin='round';g.lineWidth=lw;g.strokeStyle='rgba(0,0,0,.85)';g.strokeText(txt,x,y);g.fillStyle=col;g.fillText(txt,x,y)};
    if(t<3.8){const a=sm(0,.5,t)*(1-sm(3.2,3.8,t));g.globalAlpha=a;stroke('MEET THE NINE',W/2,170,96,'#fff',14);stroke('KAY · SERENA · BESS · JACK · OAK · PIXIE · BLACKRAY · NAVIS · DEEPDARK',W/2,236,36,'#ffd34a',9);g.globalAlpha=1}
    const ss=SEC.filter(s=>s.t<=t).pop();if(ss&&t>3.8){g.font='700 30px KR';g.textAlign='left';g.fillStyle='rgba(0,0,0,.45)';const lab='#'+ss.sec+' '+ss.title;const wd=g.measureText(lab).width;g.fillRect(40,40,wd+36,52);g.fillStyle='#fff';g.fillText(lab,58,77)}
    if(window.__faceCam)return cv.toDataURL('image/jpeg',.9);
    // 자막: 한 번에 한 줄, 아홉이 같이 말하는 줄은 한 줄로 묶음
    const subs=L.filter(e=>e.who&&t>=e.t-.05&&t<=e.t+e.d+.35);if(subs.length){const la=subs[subs.length-1];
      if(la.sim&&SIMT[la.n]){stroke(SIMT[la.n][1],W/2,H-136,54,'#ffffff',10);stroke(SIMT[la.n][0],W/2,H-70,42,'#fff200',8)}   // 자막: 영어 위·한국어 아래(2026-12-13 사용자)
      else{const [nm,col]=NAME[la.who];g.font='900 34px KR';const nw=g.measureText(nm).width;g.fillStyle=col;g.fillRect(W/2-nw/2-18,H-262,nw+36,48);g.fillStyle='#111';g.textAlign='center';g.fillText(nm,W/2,H-226);
        stroke(la.en,W/2,H-136,54,'#ffffff',10);stroke(la.ko,W/2,H-70,42,'#fff200',8)}}
    // 예능 자막(얼굴을 피해 놓음)
    for(const e of L){const cap=CAP[e.n];if(!cap)continue;if(e.sim&&L.find(q=>q.n===e.n)!==e)continue;const u=t-e.t-(e.who?.15:.2);if(u<0||u>2.2)continue;const s=u<.18?.6+.4*u/.18*1.15:u<.3?1.15-(u-.18)/.12*.15:1;
      // 2026-12-13 사용자: 분홍 자막이 가슴 위에 얹힘 → 머리~골반 몸 전체(사각형)를 피함, 글자 크기도 실제로 재서 겹침을 셈
      const bodies=WS.filter(w=>C[w].root.visible).map(w=>{const a=wp(w,'head');a.y+=.16;a.project(cam);const b=C[w].K.B.pelvis?wp(w,'pelvis'):C[w].root.position.clone().setY(C[w].y0+C[w].hh*.55);b.project(cam);const ax=(a.x+1)/2*W,ay=(1-a.y)/2*H,bx=(b.x+1)/2*W,by=(1-b.y)/2*H;const hw=Math.max(60,Math.abs(by-ay)*.42);return [Math.min(ax,bx)-hw,Math.max(ax,bx)+hw,ay-20,by+40]});
      g.font='900 84px KR';const cw=Math.min(g.measureText(cap).width,W-140)*1.15/2+20,ch=62;
      const cand=[[W/2,150],[W*.25,150],[W*.75,150],[W*.15,300],[W*.85,300],[W/2,300],[W*.15,470],[W*.85,470],[W/2,560]];let best=cand[0],bd=-1e9;
      for(const [c0x,cy] of cand){const cx=Math.min(Math.max(c0x,cw+30),W-cw-30);let d=1e9;for(const [x0,x1,y0,y1] of bodies){const ex=Math.max(x0-(cx+cw),(cx-cw)-x1),ey=Math.max(y0-(cy+ch),(cy-ch)-y1);d=Math.min(d,ex>0&&ey>0?Math.hypot(ex,ey):Math.max(ex,ey))}if(d>bd+1&&!(bd>=40&&d>=40)){bd=d;best=[cx,cy]}}
      g.save();g.translate(best[0],best[1]);g.rotate(-.04);g.scale(s,s);g.globalAlpha=1-sm(1.9,2.2,u);stroke(cap,0,0,84,'#ff5fa8',14);g.restore()}
    if(t>tl.end-1.2){g.fillStyle=`rgba(0,0,0,${sm(tl.end-1.2,tl.end,t)})`;g.fillRect(0,0,W,H)}
    return cv.toDataURL('image/jpeg',.9)};
  window.__dbg={hh:Object.fromEntries(WS.map(w=>[w,[+C[w].hh.toFixed(2),C[w].ms?+C[w].ms.toFixed(2):null,!!C[w].mo]])),W:FITC.W,merr:window.__merr};
},[POSE,tl,W,H]);
if(process.env.DBG){console.log(JSON.stringify(await p.evaluate(()=>window.__dbg)),errs.slice(0,3));await b.close();process.exit(0)}
if(process.env.STILLS){for(const t of process.env.STILLS.split(',').map(Number)){let d;for(let u=t-1.2;u<=t+1e-6;u+=.1)d=await p.evaluate(t=>window.__frame(t),u);fs.writeFileSync(OUT+'_'+t.toFixed(1)+'.jpg',Buffer.from(d.split(',')[1],'base64'))}console.log(errs.slice(0,3));await b.close();process.exit(0)}
if(process.env.MT){const fr=[];for(const w of ['k','s','b','j','o','p','n','r','d'])for(const v of [0,.45]){await p.evaluate(o=>{window.__faceCam=o.w;window.__mt=o},{w,a:0,v});const d=await p.evaluate(t=>window.__frame(t),40);fr.push(Buffer.from(d.split(',')[1],'base64'))}fr.forEach((b,i)=>fs.writeFileSync(OUT+'_'+String(i).padStart(2,'0')+'.jpg',b));await b.close();process.exit(0)}
const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate',String(fps),'-c:v','mjpeg','-i','-','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p',OUT]);
const N=Math.round((t1-t0)*fps),st=Date.now();
for(let u=Math.max(0,t0-1.5);u<t0;u+=1/fps)await p.evaluate(t=>window.__frame(t),u);   // 조각 이음매에서 고개·입이 튀지 않게 미리 돌림
for(let i=0;i<N;i++){const t=t0+i/fps;const d=await p.evaluate(t=>window.__frame(t),t);if(!ff.stdin.write(Buffer.from(d.split(',')[1],'base64')))await new Promise(r=>ff.stdin.once('drain',r));
  if(i%150===0)console.log(`${i}/${N} ${((Date.now()-st)/1000/(i+1)).toFixed(2)}s/장`)}
ff.stdin.end();await new Promise(r=>ff.on('close',r));console.log('끝',errs.slice(0,3));await b.close()})();
