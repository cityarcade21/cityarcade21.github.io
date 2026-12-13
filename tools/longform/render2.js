// 롱폼 2화(잭·오크·픽시) 그림 만들기(2026-12-12): render.js(1화)를 복사해 인물·연출만 바꿈. node tools/longform/render2.js <timeline.json> <한글글꼴.ttf> <저장.mp4> [시작초] [끝초] [fps]
// 실제 사이트 맨해튼 브라이언트 파크(B 잔디밭 앞 길)에 잭·오크·픽시를 세우고, 시간표대로 고개·손짓·카메라를 움직여 한 장씩 찍어 ffmpeg로 넘긴다(소리는 따로 합침).
const {chromium}=require('playwright'),fs=require('fs'),{spawn}=require('child_process');
const [TL,FONT,OUT,T0='0',T1='',FPS='30']=process.argv.slice(2);const tl=JSON.parse(fs.readFileSync(TL,'utf8'));
const POSE=JSON.parse(fs.readFileSync(__dirname+'/pose_trio2.json','utf8'));
// 소리 분석(tools/characters/mouth_talk.js feats와 같음): 60분의 1초마다 다섯 띠(150~500, 500~900, 900~1800, 1800~3200, 3200~7500Hz) 세기. 목소리 wav는 timeline.json 옆 wav/ 폴더(WAV=<폴더>로 바꿈), 번호는 대본 줄 순서
const {execFileSync}=require('child_process'),path=require('path'),WAV=process.env.WAV||path.join(path.dirname(TL),'wav'),SR=16000;
function fft(re,im){const n=re.length;for(let i=1,j=0;i<n;i++){let b=n>>1;for(;j&b;b>>=1)j^=b;j^=b;if(i<j){[re[i],re[j]]=[re[j],re[i]];[im[i],im[j]]=[im[j],im[i]]}}
  for(let len=2;len<=n;len<<=1){const a=-2*Math.PI/len;for(let i=0;i<n;i+=len)for(let k=0;k<len/2;k++){const c=Math.cos(a*k),s=Math.sin(a*k),xr=re[i+k+len/2]*c-im[i+k+len/2]*s,xi=re[i+k+len/2]*s+im[i+k+len/2]*c;re[i+k+len/2]=re[i+k]-xr;im[i+k+len/2]=im[i+k]-xi;re[i+k]+=xr;im[i+k]+=xi}}}
function feats(file){const pcm=execFileSync('ffmpeg',['-v','error','-i',file,'-ac','1','-ar',SR,'-f','f32le','-'],{maxBuffer:1<<28}),x=new Float32Array(pcm.buffer,pcm.byteOffset,pcm.length>>2),N=512,hop=SR/60,F=[];
  for(let p=0;p<x.length;p+=hop){const re=new Float64Array(N),im=new Float64Array(N),s=Math.round(p)-N/2;for(let i=0;i<N;i++){const v=x[s+i]||0;re[i]=v*(.5-.5*Math.cos(2*Math.PI*i/N))}fft(re,im);
    const b=[0,0,0,0,0];for(let k=1;k<N/2;k++){const f=k*SR/N,e=re[k]*re[k]+im[k]*im[k];if(f<150||f>=7500)continue;b[f<500?0:f<900?1:f<1800?2:f<3200?3:4]+=e}F.push(b)}
  return F}
const FE=tl.L.map((e,i)=>{const f=path.join(WAV,String(i).padStart(3,'0')+'.wav');return e.who&&fs.existsSync(f)?feats(f):null});
const W=1920,H=1080,fps=+FPS,t0=+T0,t1=T1?+T1:tl.end;
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
const p=await b.newPage({viewport:{width:W,height:H}});const errs=[];p.on('pageerror',x=>errs.push(x.message));
await p.route(/fonts\.|open-meteo|script\.google|googleusercontent/,r=>r.abort());
await p.route(/__kr\.ttf/,r=>r.fulfill({path:FONT,contentType:'font/ttf'}));
await p.route(/cityarcade21\.(github\.io|com)\/(index\.html)?(\?.*)?$/,async r=>{const res=await r.fetch();let t=await res.text();t=t.replace('let kayMP=null;','let kayMP=null;window.__TA={QS,kayModel,kayInst,kayWalk,reset:()=>{kayMP=null},ENV,applyEnv,sunAt,localHour};');r.fulfill({response:res,body:t,headers:{...res.headers(),'content-type':'text/html'}})});
await p.addInitScript(()=>{try{localStorage.setItem('ca-player',JSON.stringify({char:'kay',pid:'qa0',name:'ClaudeTest',sent:1}))}catch(e){}});
await p.goto('https://cityarcade21.com/?city=manhattan&hour=15&date=2026-07-01&char=kay&at=-73.9837,40.7536');await p.waitForTimeout(5000);
await p.click('#tapStart').catch(()=>{});await p.waitForTimeout(800);await p.evaluate(()=>document.getElementById('start')&&document.getElementById('start').click());await p.waitForTimeout(8000);
await p.waitForFunction(()=>window.__TA&&window.__TA.ENV.hs!==undefined,null,{timeout:90000}).catch(()=>console.log('낮밤 적용 안 됨'));await p.waitForTimeout(2500);   // 게임이 다 켜져 낮 15시 하늘이 적용될 때까지 기다린다(안 기다리면 밤으로 찍힘)
await p.addScriptTag({content:fs.readFileSync(__dirname+'/../characters/mouth.js','utf8')});
if(process.env.TEXDBG)await p.evaluate(()=>window.__texdbg=1);
if(process.env.CORNER)await p.evaluate(()=>window.__corner=1);
await p.evaluate(async([POSE,tl,W,H,FE])=>{const T=THREE,sc=window.__scene,{QS,kayModel,kayInst,kayWalk,reset}=window.__TA,wk=window.__walker;
  const f=new FontFace('KR','url(/__kr.ttf)');await f.load();document.fonts.add(f);
  sc.traverse(o=>{if(o.isMesh)o.visible=true});if(wk.P)wk.P.root.traverse(o=>o.visible=false);
  const CAM=[244.2,1.55,816.3],POS={j:[243.45,814.2,22],o:[244.05,813.8,0],p:[244.8,814.2,-22]},CH={j:'jack',o:'oak',p:'pixie'},C={},WS=['j','o','p'],TOP={j:.24,o:.52,p:.24};
  for(const w of WS){QS.set('char',CH[w]);QS.set('fit',w==='j'?'suit_01':'');reset();const _r=Math.random;Math.random=()=>0;const M=await kayModel();Math.random=_r;
    const {root,K}=kayInst(M);const [x,z,yo]=POS[w];root.position.set(x,0.0,z);root.rotation.y=Math.atan2(CAM[0]-x,CAM[2]-z)+yo*Math.PI/180;sc.add(root);kayWalk(K,0,0);
    const rc=new T.Raycaster();rc.camera=new T.PerspectiveCamera();rc.set(new T.Vector3(x,60,z),new T.Vector3(0,-1,0));const h=rc.intersectObjects(sc.children,true).filter(q=>q.object.isMesh);if(h.length)root.position.y=h[0].point.y;
    C[w]={root,K,base:null,hy:0,hx:0,g:0,fx:0,y0:0,hh:0};
    const rot=(bn,ax,dg,wd)=>{const bo=K.B[bn];if(!bo)return;const R=new T.Quaternion().setFromAxisAngle(new T.Vector3(...ax),dg*Math.PI/180);if(wd){root.updateMatrixWorld(true);const Pw=new T.Quaternion(),Gw=new T.Quaternion();bo.parent.getWorldQuaternion(Pw);K.g2.getWorldQuaternion(Gw);const Rw=Gw.clone().multiply(R).multiply(Gw.clone().invert());bo.quaternion.premultiply(Pw.clone().invert().multiply(Rw).multiply(Pw))}else bo.quaternion.premultiply(R)};
    C[w].rot=rot;for(const [bn,ax,dg,wd] of POSE[CH[w]])rot(bn,ax,dg,wd);
    root.updateMatrixWorld(true);C[w].y0=root.position.y;{const v=new T.Vector3();K.B.head.getWorldPosition(v);C[w].hh=v.y-root.position.y}
    C[w].base=Object.fromEntries(Object.entries(K.B).map(([n,bo])=>[n,bo.quaternion.clone()]));
    // 입(2026-12-12 롱폼1 알림: 예전 방식은 입 속이 시커멓게 나옴 → 공용 입 모듈 tools/characters/mouth.js, 스킬 talk-mouth). 입 자리는 모듈이 찾고, 입 속·윗니·혀도 모듈이 머리뼈에 붙인다
    const bodyN=M.meshes.find(m=>m.name==='body').pos.length;let bg=null;root.traverse(o=>{if(o.isSkinnedMesh&&o.geometry.attributes.position.count===bodyN)bg=o.geometry});
    C[w].mo=bg?Mouth.setup(M,bg,K.B.head,{id:CH[w]}):null;
    // 입꼬리 흰 자국(2026-12-12 사용자: "픽시 왼쪽 윗입술 옆에 하얀 게 묻은 것 같다"): 몸 그림의 입 안쪽 칸(uv[1]<.08, .74<uv[0]<.93)에 흰 이 조각이 그려져 있어, 비스듬히 보면 입꼬리 안쪽 면에서 비친다.
    // 그 칸에 쓰이는 삼각형만 입 속 분홍(칸 가운데 색을 조금 어둡게)으로 덮어 칠한 그림을 이 인물 몸에만 쓴다. 오크는 얼굴이 그림이라 그대로
    if(bg&&w!=='o'){let bm=null;root.traverse(o=>{if(o.isSkinnedMesh&&o.geometry===bg)bm=o});const mt=bm&&bm.material,img=mt&&mt.map&&mt.map.image;
      if(img){const cw=img.width,ch=img.height,cv2=document.createElement('canvas');cv2.width=cw;cv2.height=ch;const g2=cv2.getContext('2d');g2.drawImage(img,0,0);
        const px=g2.getImageData(Math.round(.835*cw),Math.round((1-.045)*ch),1,1).data,col=`rgb(${px[0]*.86|0},${px[1]*.8|0},${px[2]*.8|0})`;g2.fillStyle=g2.strokeStyle=col;g2.lineWidth=2;g2.lineJoin='round';
        const bm0=M.meshes.find(m=>m.name==='body'),U=bm0.uv,ix=bm0.idx,ok=i=>U[i][1]<.08&&U[i][0]>.74&&U[i][0]<.93;
        for(let t=0;t<ix.length;t+=3){const q=[ix[t],ix[t+1],ix[t+2]];if(!q.every(ok))continue;g2.beginPath();q.forEach((i,k)=>{const x=U[i][0]*cw,y=(1-U[i][1])*ch;k?g2.lineTo(x,y):g2.moveTo(x,y)});g2.closePath();g2.fill();g2.stroke()}
        // 입꼬리 바깥 살: 이 자리 그림이 밝아 비스듬히 보면 입꼬리에서 흰 쐐기처럼 튀어나와 보인다 → 양쪽 입꼬리 둘레(입 안쪽 칸 가장 바깥 점에서 .07 안 바깥 점들의 그림 자리)를 입꼬리 그늘색으로 곱해 어둡게
        if(window.__corner){const P0=bm0.pos,I=[];   /* 2026-12-13: 픽시는 게임 모델·그림이 고쳐져(main 26cc1a2c·74fafb42) 기본은 끔. 켜기 CORNER=1 */for(let i=0;i<P0.length;i++)if(ok(i))I.push(i);g2.globalCompositeOperation='multiply';C[w].cuv=[];
          let zt=-1e9;for(const i of I)zt=Math.max(zt,P0[i][2]);const IF=I.filter(i=>P0[i][2]>zt-.15);   /* 앞쪽(입술 쪽) 안쪽 점만: 목구멍 쪽 점이 더 바깥일 수 있음 */
          const mo=C[w].mo;if(!mo)IF.length=0;
          for(const sg of [1,-1]){if(!IF.length)break;let c=IF[0];const cd=i=>Math.abs(P0[i][0]-sg*mo.hw)+Math.abs(P0[i][1]-mo.yL);for(const i of IF)if(cd(i)<cd(c))c=i;   /* 입꼬리 = 입 모듈이 찾은 입술 선 양 끝(±hw, yL)에 가장 가까운 안쪽 점 */let su=0,sv=0,nn=0;const pts=[];
            for(let i=0;i<P0.length;i++){if(ok(i))continue;const d=Math.hypot(P0[i][0]-P0[c][0],P0[i][1]-P0[c][1],P0[i][2]-P0[c][2]);if(d<.1){su+=U[i][0];sv+=U[i][1];nn++;pts.push(U[i])}}
            if(!nn)continue;const uc=su/nn,vc=sv/nn;let rr=0;for(const q of pts)rr=Math.max(rr,Math.hypot(q[0]-uc,q[1]-vc));const x=uc*cw,y=(1-vc)*ch,R=rr*cw+6;C[w].cuv.push([uc,vc,R,nn]);(window.__cuv=window.__cuv||{})[w]=C[w].cuv;
            const gr=g2.createRadialGradient(x,y,0,x,y,R);gr.addColorStop(0,'rgb(214,184,188)');gr.addColorStop(.6,'rgb(232,212,214)');gr.addColorStop(1,'rgb(255,255,255)');g2.fillStyle=gr;g2.beginPath();g2.arc(x,y,R,0,7);g2.fill()}
          g2.globalCompositeOperation='source-over'}
        if(window.__texdbg){g2.fillStyle='#0040ff';g2.beginPath();g2.arc(.91*cw,(1-.499)*ch,9,0,7);g2.fill();g2.fillStyle='#ff00ff';g2.fillRect(.905*cw,(1-.5)*ch,10,60)}   // 시험: 입꼬리 그림 자리 표시
        const nt=new T.CanvasTexture(cv2);nt.flipY=mt.map.flipY;nt.anisotropy=mt.map.anisotropy;nt.wrapS=mt.map.wrapS;nt.wrapT=mt.map.wrapT;nt.encoding=mt.map.encoding;
        const nm=mt.clone();nm.map=nt;if(mt.emissiveMap)nm.emissiveMap=nt;nm.needsUpdate=true;root.traverse(o=>{if(o.isSkinnedMesh&&o.material===mt)o.material=nm})}}const hb=M.bones.find(q=>q.name==='head');C[w].ms=(hb.tail[1]-hb.head[1])/1.29;   // ms: 머리 크기(케이=1), 한 사람 화면 거리에 씀
  }
  // 소리 → 입 모양(줄마다 다섯 띠 세기 F를 받아 Mouth.track, 60분의 1초 간격). peak는 기본값(.8) 그대로
  for(let i=0;i<tl.L.length;i++)if(FE[i]){const tr=Mouth.track(FE[i],60);tl.L[i].mt={o:Array.from(tr.open),r:Array.from(tr.round)}}
  // 소품: 동전(잭), 낙엽(오크). 반짝이는 2D로 그린다
  const coin=new T.Mesh(new T.CylinderGeometry(.036,.036,.006,20),new T.MeshBasicMaterial({color:0xffd040}));coin.visible=false;sc.add(coin);
  const leaf=new T.Mesh(new T.PlaneGeometry(.11,.06),new T.MeshBasicMaterial({color:0x6fbf3a,side:T.DoubleSide}));leaf.visible=false;sc.add(leaf);
  try{window.__TA.applyEnv(5)}catch(e){}
  window.requestAnimationFrame=()=>0;   // 게임 반복을 멈춘다(우리가 직접 그림)
  const r=window.__R;r.setSize(W,H,false);const cam=new T.PerspectiveCamera(42,W/H,.1,1500);
  const cv=document.createElement('canvas');cv.width=W;cv.height=H;const g=cv.getContext('2d');
  const L=tl.L.filter(e=>e.who||e.act),SEC=tl.L.filter(e=>e.sec);
  const NAME={j:['JACK','#5aa9ff'],o:['OAK','#9ad65a'],p:['PIXIE','#bfeaff'],jo:['JACK·OAK','#ffd34a']};
  const CAP={5:'A compliment...?',6:'Skincare secret',9:'Coin: missing',10:'Playing dumb',12:'Traitor tree',15:'Dead serious',17:'Denial',20:'Prior record',24:'Acorn alert',30:'He smiled',33:'Wise words',37:'Convertible dreams',43:'Polite apology',47:'Confirmed',53:'Bombshell',54:'In sync',55:'Science (?)',57:'Glitter attack',58:'Sincere',64:'Taking it well',65:'A compliment...?',69:'Thinking...',70:'Keeping the coin'};   // 2026-12-13 사용자: 예능 자막도 영어로
  const E=n=>L.find(e=>e.n===n&&e.who),ACT=L.find(e=>e.n===8&&!e.who),e22=E(22),e29=E(29),e40=E(40),e54=E(54),e56=E(56),e60=E(60),e69=E(69),e74=E(74);
  const HOP=[2,12,21,25,29,46,50,67,73];   // 픽시가 신나서 통통 뛰는 줄
  // 화면 고르기: 1.6초 넘는 한 사람 줄은 그 사람 가까이, 나머지는 셋 다
  // 화면(1화 세 번째 판과 같음): W 셋 다, G 말하는 사람 쪽으로 다가간 셋, U 한 사람 상체, F 한 사람 얼굴(U·F는 옆 사람을 숨겨 잘린 얼굴이 안 나오게)
  {const cyc=['U','G','F','U','F','G'],FORCE={10:'F',12:'U',22:'U',30:'F',40:'W',53:'F',54:'W',57:'F',58:'G',69:'F',74:'W'};let k=0,sec1=false;
    for(const e of tl.L){if(e.sec){sec1=true;continue}if(!e.who)continue;
      if(FORCE[e.n])e.shot=FORCE[e.n];else if(e.who.length>1||e.sim||e.d<1.3||sec1)e.shot='W';else e.shot=cyc[k++%cyc.length];sec1=false}}
  for(const w of WS){C[w].root.updateMatrixWorld(true);C[w].hp0=new T.Vector3();C[w].K.B.head.getWorldPosition(C[w].hp0)}
  const sm=(a,b,x)=>{x=Math.min(1,Math.max(0,(x-a)/(b-a)));return x*x*(3-2*x)};
  const rnd=i=>{const v=Math.sin(i*12.9898)*43758.5453;return v-Math.floor(v)};
  const wp=(w,bn)=>{const v=new T.Vector3();C[w].K.B[bn].getWorldPosition(v);return v};
  const pj=v=>{const q=v.clone().project(cam);return [(q.x+1)/2*W,(1-q.y)/2*H]};
  const star=(x,y,rr,col,a)=>{if(a<=0||rr<=0)return;g.save();g.globalAlpha=Math.min(1,a);g.translate(x,y);g.fillStyle=col;g.shadowColor=col;g.shadowBlur=rr*1.2;g.beginPath();for(let k=0;k<8;k++){const an=k*Math.PI/4,q=k%2?rr*.28:rr;g.lineTo(Math.cos(an)*q,Math.sin(an)*q)}g.closePath();g.fill();g.restore()};
  const SC=['#ffffff','#fff3a0','#ffc0ea','#bff4ff'];
  let last=-1;
  window.__frame=(t)=>{const dt=last<0?1/30:Math.min(.1,Math.max(0,t-last));last=t;
    // 지금 줄·말하는 사람
    let cur=null,nxt=null;for(const e of L){if(e.t<=t)cur=e;else{nxt=e;break}}
    const speaking=w=>L.some(e=>e.who&&e.who.includes(w)&&t>=e.t&&t<=e.t+e.d);
    const lastSpk=(()=>{let s=null;for(const e of L){if(e.t>t)break;if(e.who)s=e.who}return s})();
    try{kayWalk(C.p.K,dt,0)}catch(e){}   // 픽시 요정 가루 움직임
    const HY={};for(const w of WS)HY[w]=C[w].y0+C[w].hh;
    const cu=ACT?t-ACT.t:-9;   // 동전 던지기 시간
    for(const w of WS){const c=C[w],B=c.K.B;for(const n in c.base)B[n].quaternion.copy(c.base[n]);
      const ph={j:0,o:1.7,p:3.1}[w],sp=speaking(w);
      c.rot('spine_02',[1,0,0],(w==='o'?.8:1.2)*Math.sin(t*(w==='o'?1.2:1.75)+ph),1);c.rot('pelvis',[0,0,1],.8*Math.sin(t*.45+ph),0);
      // 고개: 말하는 사람은 카메라 쪽, 듣는 사람은 말하는 사람 쪽(키 차이만큼 올려다보거나 내려다봄)
      let ty={j:8,o:0,p:-8}[w],tx=0;const who=sp?w:(lastSpk&&!lastSpk.includes(w)?lastSpk[lastSpk.length-1]:null);
      if(!sp&&who){const order='jop';ty=order.indexOf(who)>order.indexOf(w)?26:-26;tx=Math.max(-14,Math.min(14,-(HY[who]-HY[w])*32))}
      if(cu>.5&&cu<1.5){ty={j:-6,o:-14,p:-30}[w];tx=-14}   // 동전을 올려다봄
      if(e22&&w==='o'&&t>e22.t-.7&&t<e22.t+e22.d+.2){ty=36;tx=6}   // 다람쥐 쪽
      if(e29&&w==='j'&&t>e29.t+.3&&t<e29.t+e29.d+.2){ty=-20;tx=4}   // 웃은 것 들켜 딴 데 봄
      if(e40&&w==='p'&&t>e40.t-.3&&t<e40.t+e40.d){ty=-28;tx=-6}   // 떨어지는 잎
      if(e54&&t>=e54.t&&t<e54.t+e54.d+1.2&&w!=='p'){ty=30;tx=w==='o'?8:4}
      if(e69&&w==='j'&&t>e69.t-1.5&&t<e69.t){ty=-10;tx=-12}   // 고민: 위를 봄
      if(e74&&t>e74.t+.4){ty=w==='p'?40:34;tx=0}   // 다람쥐 쪽
      const k=1-Math.exp(-dt*(w==='o'?4.5:7));c.hy+=(ty-c.hy)*k;c.hx+=(tx-c.hx)*k;c.g+=((sp?1:0)-c.g)*(1-Math.exp(-dt*5));
      const nod=c.g*(w==='o'?(1.8*Math.sin(t*3.2+ph)):(2.6*Math.sin(t*6.1+ph)+1.4*Math.sin(t*9.7+ph*2)));
      c.rot('neck_01',[0,1,0],c.hy*.4,1);c.rot('head',[0,1,0],c.hy*.6,1);c.rot('head',[1,0,0],c.hx+nod,1);
      // 손짓: 잭은 작게, 오크는 느리게, 픽시는 크게
      if(w==='j'){const gs=c.g*(9+6*Math.sin(t*2.6+ph));c.rot('lowerarm_l',[1,0,0],-gs,1)}
      if(w==='o'){const gs=c.g*(12+8*Math.sin(t*1.6+ph));c.rot('lowerarm_r',[1,0,0],-gs,1);c.rot('lowerarm_l',[1,0,0],-gs*.7,1)}
      if(w==='p'){const gs=c.g*(18+12*Math.sin(t*4.1+ph));c.rot('lowerarm_r',[1,0,0],-gs,1);c.rot('spine_03',[0,1,0],c.g*5*Math.sin(t*2.6),1);
        const on=L.some(e=>e.who==='p'&&HOP.includes(e.n)&&t>=e.t-.05&&t<=e.t+e.d+.15);c.hs=(c.hs||0)+((on?1:0)-(c.hs||0))*(1-Math.exp(-dt*8));
        c.root.position.y=c.y0+.04*c.hs*Math.abs(Math.sin(t*8.5))}
      // 동전 던지기(잭 오른팔), 사라질 때 픽시 지팡이 살짝
      if(ACT&&cu>-.2&&cu<ACT.d+.3){if(w==='j'){const up=sm(-.2,.2,cu)*(1-sm(1.7,2.2,cu)),fl=sm(.42,.56,cu);c.rot('upperarm_r',[1,0,0],-22*up-14*fl*up,1);c.rot('lowerarm_r',[1,0,0],(-55-35*fl)*up,1)}
        if(w==='p'){const a=sm(.85,1.1,cu)*(1-sm(1.5,1.9,cu));c.rot('upperarm_r',[1,0,0],-30*a,1);c.rot('lowerarm_r',[1,0,0],-55*a,1)}}
      // 요정 가루(56): 지팡이를 높이 들어 흔듦
      if(w==='p'&&e56){const a=sm(e56.t-.25,e56.t+.15,t)*(1-sm(e56.t+e56.d+1.0,e56.t+e56.d+1.5,t));c.wa=a;if(a>0){c.rot('upperarm_r',[1,0,0],-70*a,1);c.rot('lowerarm_r',[1,0,0],(-45+18*Math.sin(t*14))*a,1)}}
    }
    for(const w of WS){let o=0,rd=0;for(const e of L){if(e.who&&e.who.includes(w)&&e.mt&&t>=e.t&&t<e.t+e.d){const i=Math.min(e.mt.o.length-1,Math.floor((t-e.t)*60));if(e.mt.o[i]>=o){o=e.mt.o[i];rd=e.mt.r[i]}}}if(C[w].mo)C[w].mo.set(window.__mt?window.__mt.v:o,window.__mt?0:rd)}
    for(const w of WS)C[w].root.updateMatrixWorld(true);
    // 동전
    coin.visible=false;let coinP=null;if(ACT&&cu>.5){const u2=cu-.5,hp=wp('j','hand_r');coinP=new T.Vector3(hp.x+.02,hp.y+.08+.5*(1-Math.pow((Math.min(u2,.6)-.6)/.6,2)),hp.z+.05);if(u2<.6){coin.visible=true;coin.position.copy(coinP);coin.rotation.set(u2*38,0,.4)}}
    // 낙엽
    leaf.visible=false;if(e40){const u=t-(e40.t-.6);if(u>0&&u<3.4){const hp=wp('o','head');leaf.visible=true;leaf.position.set(hp.x+.2+.1*Math.sin(u*2.6),hp.y+.38-.42*u,hp.z+.28+.05*Math.cos(u*2.1));leaf.rotation.set(u*2.2,u*1.3,.6*Math.sin(u*2.6))}}
    // 카메라: 세 사람 머리(오크는 가지 끝까지)가 다 들어올 때까지 물러선다
    const e2=L.filter(e=>e.who&&e.t<=t+.05).pop();let sh=e2?e2.shot:'W',sw=e2?e2.who[0]:'o',st=e2?e2.t:0;
    if(t<3)sh='W';if(cur&&!cur.who)sh='W';if(e40&&t>e40.t-.6&&t<e40.t+e40.d)sh='W';
    if(e69&&t>e69.t-1.5&&t<e69.t){sh='F';sw='j';st=e69.t-1.5}
    if(window.__faceCam)sh='W';const solo=sh==='F'||sh==='U';for(const w of WS)C[w].root.visible=!solo||w===sw;if(C.p.K.dust)C.p.K.dust.visible=C.p.root.visible;
    const push=1-.035*Math.min(1,(t-st)/4);
    const dr=Math.sin(t*.37)*.015,dz=Math.sin(t*.29)*.01,gx=244.1,gz=814.0;let ax=gx,az=gz,dist=2.35;
    if(sh==='G'){const [x,z]=POS[sw];ax=gx+(x-gx)*.55;az=gz+(z-gz)*.55;dist=1.8}
    const dx=CAM[0]-ax,dz2=CAM[2]-az,l=Math.hypot(dx,dz2),hv=WS.map(w=>[C[w].hp0,sh==='W'?TOP[w]:Math.min(TOP[w],.3)]);
    for(let k=0;k<20;k++){cam.position.set(ax+dx/l*dist+dr,1.62+dz,az+dz2/l*dist);cam.lookAt(ax,1.5,az);cam.updateMatrixWorld();
      let ok=true;for(const [v,tp] of hv)for(const [ox,oy] of [[-.17,tp],[.17,tp],[-.17,-.1],[.17,-.1]]){const q=v.clone().add(new T.Vector3(ox,oy,0)).project(cam);if(q.x<-.94||q.x>.94||q.y>.92)ok=false}
      if(ok)break;dist+=.12}
    let cp=cam.position.toArray(),lp=[ax,1.5,az];
    if(solo){const hp=C[sw].hp0,[x,z]=POS[sw],dx=CAM[0]-x,dz2=CAM[2]-z,l=Math.hypot(dx,dz2),ms=.55+.45*(C[sw].ms||1),up=sw==='o'?.07:0,P={F:[.95,0,-.09],U:[1.6,-.02,-.33]}[sh],d=P[0]*push*ms;   // 머리 크기만큼 거리를 늘리고, 오크는 가지가 보이게 조금 위를 봄
      cp=[hp.x+dx/l*d+dr*.5,hp.y+P[1]+up+dz*.5,hp.z+dz2/l*d];lp=[hp.x,hp.y+P[2]*ms+up,hp.z]}
    if(window.__faceCam){const w=window.__faceCam,hp=wp(w,'head');const [x,z]=POS[w],dx=CAM[0]-x,dz2=CAM[2]-z;const an=Math.atan2(dx,dz2)+((window.__mt&&window.__mt.a)||0),s=C[w].ms||1;cp=[hp.x+Math.sin(an)*.42*s,hp.y+.01*s,hp.z+Math.cos(an)*.42*s];lp=[hp.x,hp.y,hp.z]}   // 시험: 얼굴만 크게(FACE=j|o|p)
    cam.position.set(...cp);cam.lookAt(...lp);r.render(sc,cam);
    g.drawImage(r.domElement,0,0,W,H);
    // 반짝이: 동전이 사라질 때 / 픽시 요정 가루가 잭 머리로 / 잭 머리에 남은 반짝이
    if(coinP&&cu>1.1&&cu<2.0){const u=cu-1.1,[x,y]=pj(coinP);for(let i=0;i<18;i++){const an=i/18*6.283+rnd(i)*.5,d=(40+110*rnd(i+40))*Math.sqrt(u/.9);star(x+Math.cos(an)*d,y+Math.sin(an)*d,(10+16*rnd(i+9))*(1-u/.9*.6),SC[i%4],1-u/.9)}}
    if(e56){const t0=e56.t+.1,wt=wp('p','hand_r');wt.y+=.22;const jh=wp('j','head');jh.y+=.2;
      for(let i=0;i<70;i++){const tb=t0+i*.022,f=(t-tb)/1.25;if(f<0||f>1)continue;const v=wt.clone().lerp(jh,f);v.x+=(rnd(i)-.5)*.35*f;v.z+=(rnd(i+7)-.5)*.2*f;v.y+=.45*Math.sin(Math.PI*f)+(rnd(i+3)-.5)*.2*f;const [x,y]=pj(v);star(x,y,(7+13*rnd(i+5))*(.6+.4*Math.sin(t*20+i)),SC[i%4],Math.min(1,f*6)*(1-f*f*.5))}
      if(C.p.wa>.05&&C.p.root.visible){const [x,y]=pj(wt);star(x,y,30*C.p.wa*(1+.2*Math.sin(t*30)),'#ffffff',.95)}
      const ge=(e60?e60.t+e60.d:e56.t+12),ga=sm(t0+1.1,t0+1.7,t)*(1-sm(ge,ge+1.5,t));if(ga>0&&C.j.root.visible)for(let i=0;i<16;i++){const v=jh.clone();v.x+=(rnd(i+20)-.5)*.3;v.y+=-.08+rnd(i+31)*.12;v.z+=(rnd(i+12)-.5)*.2;const [x,y]=pj(v);star(x,y,(5+9*rnd(i+2))*(.45+.55*Math.abs(Math.sin(t*3.5+i*1.7))),SC[i%4],ga)}}
    // 글자
    const stroke=(txt,x,y,sz,col,lw=8)=>{g.font=`900 ${sz}px KR`;const mw=g.measureText(txt).width;if(mw>W-140){sz=Math.floor(sz*(W-140)/mw);g.font=`900 ${sz}px KR`}g.textAlign='center';g.lineJoin='round';g.lineWidth=lw;g.strokeStyle='rgba(0,0,0,.85)';g.strokeText(txt,x,y);g.fillStyle=col;g.fillText(txt,x,y)};
    if(t<3.6){const a=sm(0,.5,t)*(1-sm(3,3.6,t));g.globalAlpha=a;stroke('Meet the Crew',W/2,170,96,'#fff',14);stroke('JACK · OAK · PIXIE',W/2,240,44,'#ffd34a',10);g.globalAlpha=1}
    const ss=SEC.filter(s=>s.t<=t).pop();if(ss&&t>3.6){g.font='700 30px KR';g.textAlign='left';g.fillStyle='rgba(0,0,0,.45)';const lab='#'+ss.sec+' '+(['','Opening','Jack','Oak','Pixie','Kind Words','Wrap-up'][ss.sec]||ss.title);   /* 구간 이름표도 영어 */const wd=g.measureText(lab).width;g.fillRect(40,40,wd+36,52);g.fillStyle='#fff';g.fillText(lab,58,77)}
    if(window.__faceCam)return cv.toDataURL('image/jpeg',.9);
    // 자막
    const subs=L.filter(e=>e.who&&t>=e.t-.05&&t<=e.t+e.d+.35);if(subs.length){const sim=subs.length>1&&subs.every(e=>e.sim);const one=sim?null:subs[subs.length-1];
      const en=sim?subs.map(e=>e.en).join('  /  '):one.en,ko=sim?subs.map(e=>e.ko).join('  /  '):one.ko;
      if(!sim){const [nm,col]=NAME[one.who];g.font='900 34px KR';const nw=g.measureText(nm).width;g.fillStyle=col;g.fillRect(W/2-nw/2-18,H-262,nw+36,48);g.fillStyle='#111';g.textAlign='center';g.fillText(nm,W/2,H-226)}
      stroke(en,W/2,H-140,58,'#ffffff',10);stroke(ko,W/2,H-76,40,'#fff200',8)}   // 2026-12-13 사용자: 기본 언어는 영어(위, 크게), 한글 자막은 아래(작게)
    // 예능 자막
    for(const e of L){const cap=CAP[e.n];if(!cap||!e.who)continue;const u=t-e.t-(e.n===69?-1.5:.15);if(u<0||u>2.2)continue;if(SEC.some(q=>q.t>e.t&&t>=q.t))continue;/* 다음 구간으로 넘어가면 지움 */const s=u<.18?.6+.4*u/.18*1.15:u<.3?1.15-(u-.18)/.12*.15:1;
      const heads=WS.filter(w=>C[w].root.visible).map(w=>{const v=wp(w,'head');v.y+=.08;v.project(cam);return [(v.x+1)/2*W,(1-v.y)/2*H]});
      const cand=[[W/2,150],[W*.22,170],[W*.78,170],[W*.22,520],[W*.78,520],[W/2,560]];let best=cand[0],bd=-1;
      for(const [cx,cy] of cand){let d=1e9;for(const [hx,hy] of heads){const ex=Math.max(0,Math.abs(cx-hx)-260),ey=Math.max(0,Math.abs(cy-hy)-150);d=Math.min(d,Math.hypot(ex,ey))}if(d>bd+1){bd=d;best=[cx,cy]}}
      g.save();g.translate(best[0],best[1]);g.rotate(-.04);g.scale(s,s);g.globalAlpha=1-sm(1.9,2.2,u);stroke(cap,0,0,84,'#ff5fa8',14);g.restore()}
    if(t>tl.end-1.2){g.fillStyle=`rgba(0,0,0,${sm(tl.end-1.2,tl.end,t)})`;g.fillRect(0,0,W,H)}
    return cv.toDataURL('image/jpeg',.9)};
},[POSE,tl,W,H,FE]);
const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate',String(fps),'-c:v','mjpeg','-i','-','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p',OUT]);
if(process.env.FACE)await p.evaluate(w=>window.__faceCam=w,process.env.FACE);
const N=Math.round((t1-t0)*fps),st=Date.now();
if(process.env.MT){const fr=[],MW=(process.env.MTW||'j,o,p').split(','),MA=(process.env.MTA||'0,.7').split(',').map(Number),MV=(process.env.MTV||'0,.5,1').split(',').map(Number);for(const w of MW)for(const a of MA)for(const v of MV){await p.evaluate(o=>{window.__faceCam=o.w;window.__mt=o},{w,a,v});const d=await p.evaluate(t=>window.__frame(t),40);fr.push(Buffer.from(d.split(',')[1],'base64'))}fr.forEach((b,i)=>fs.writeFileSync(OUT+'_'+String(i).padStart(2,'0')+'.jpg',b));await b.close();process.exit(0)}
if(process.env.DBG)console.log(await p.evaluate(()=>{try{const {ENV,sunAt,localHour}=window.__TA;return JSON.stringify({fh:ENV.fixedHour,lh:localHour(),hs:ENV.hs,night:ENV.night,wx:ENV.wx,sun:ENV.sun,s15:sunAt(15),url:location.href})}catch(e){return 'x '+e.message}}));
if(process.env.DBG)console.log(await p.evaluate(()=>JSON.stringify(window.__cuv)));
if(process.env.SHOTS){for(const t of process.env.SHOTS.split(',')){for(const q of [+t-.2,+t-.1,+t])var d=await p.evaluate(t=>window.__frame(t),q);fs.writeFileSync(OUT+'_'+t+'.jpg',Buffer.from(d.split(',')[1],'base64'))}console.log(errs.slice(0,3));await b.close();process.exit(0)}   // 시험: SHOTS=초,초 로 그 시각 그림만 저장
for(let i=0;i<N;i++){const t=t0+i/fps;const d=await p.evaluate(t=>window.__frame(t),t);if(!ff.stdin.write(Buffer.from(d.split(',')[1],'base64')))await new Promise(r=>ff.stdin.once('drain',r));
  if(i%150===0)console.log(`${i}/${N} ${((Date.now()-st)/1000/(i+1)).toFixed(2)}s/장`)}
ff.stdin.end();await new Promise(r=>ff.on('close',r));console.log('끝',errs.slice(0,3));await b.close()})();
