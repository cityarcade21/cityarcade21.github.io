// 롱폼 2화(잭·오크·픽시) 그림 만들기(2026-12-12): render.js(1화)를 복사해 인물·연출만 바꿈. node tools/longform/render2.js <timeline.json> <한글글꼴.ttf> <저장.mp4> [시작초] [끝초] [fps]
// 실제 사이트 맨해튼 브라이언트 파크(B 잔디밭 앞 길)에 잭·오크·픽시를 세우고, 시간표대로 고개·손짓·카메라를 움직여 한 장씩 찍어 ffmpeg로 넘긴다(소리는 따로 합침).
const {chromium}=require('playwright'),fs=require('fs'),{spawn}=require('child_process');
const [TL,FONT,OUT,T0='0',T1='',FPS='30']=process.argv.slice(2);const tl=JSON.parse(fs.readFileSync(TL,'utf8'));
const POSE=JSON.parse(fs.readFileSync(__dirname+'/pose_trio2.json','utf8'));
const W=1920,H=1080,fps=+FPS,t0=+T0,t1=T1?+T1:tl.end;
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
const p=await b.newPage({viewport:{width:W,height:H}});const errs=[];p.on('pageerror',x=>errs.push(x.message));
await p.route(/fonts\.|open-meteo|script\.google|googleusercontent/,r=>r.abort());
await p.route(/__kr\.ttf/,r=>r.fulfill({path:FONT,contentType:'font/ttf'}));
await p.route(/cityarcade21\.github\.io\/(index\.html)?(\?.*)?$/,async r=>{const res=await r.fetch();let t=await res.text();t=t.replace('let kayMP=null;','let kayMP=null;window.__TA={QS,kayModel,kayInst,kayWalk,reset:()=>{kayMP=null},ENV,applyEnv,sunAt,localHour};');r.fulfill({response:res,body:t,headers:{...res.headers(),'content-type':'text/html'}})});
await p.addInitScript(()=>{try{localStorage.setItem('ca-player',JSON.stringify({char:'kay',pid:'qa0',name:'ClaudeTest',sent:1}))}catch(e){}});
await p.goto('https://cityarcade21.github.io/?city=manhattan&hour=15&date=2026-07-01&char=kay&at=-73.9837,40.7536');await p.waitForTimeout(5000);
await p.click('#tapStart').catch(()=>{});await p.waitForTimeout(800);await p.evaluate(()=>document.getElementById('start')&&document.getElementById('start').click());await p.waitForTimeout(8000);
await p.waitForFunction(()=>window.__TA&&window.__TA.ENV.hs!==undefined,null,{timeout:90000}).catch(()=>console.log('낮밤 적용 안 됨'));await p.waitForTimeout(2500);   // 게임이 다 켜져 낮 15시 하늘이 적용될 때까지 기다린다(안 기다리면 밤으로 찍힘)
await p.evaluate(async([POSE,tl,W,H])=>{const T=THREE,sc=window.__scene,{QS,kayModel,kayInst,kayWalk,reset}=window.__TA,wk=window.__walker;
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
    // 입 벌리기(2026-12-12 사용자 "말할 때 입을 다물고 있다"): 몸 메시에서 입술 선(y≈6.98) 아래 앞쪽 점을 아래로, 윗입술은 조금 위로. 입 속은 어두운 덩어리
    const bodyN=M.meshes.find(m=>m.name==='body').pos.length;let bg=null;root.traverse(o=>{if(o.isSkinnedMesh&&o.geometry.attributes.position.count===bodyN)bg=o.geometry});
    if(bg){const A=bg.attributes.position,r0=Float32Array.from(A.array),D=[],ix=bg.index.array,n=A.count;
      // 2화: 인물마다 머리 크기·입술 높이가 달라, 입술 선(얼굴 가운데 앞쪽에서 같은 높이 점이 가장 많이 겹친 곳)을 찾아 케이 기준 좌표(o0)로 바꿔 같은 계산을 쓴다
      const hb=M.bones.find(q=>q.name==='head').head,cnt={};for(let i=0;i<n;i++){const x=r0[i*3],y=r0[i*3+1],z=r0[i*3+2];if(Math.abs(x)<.05&&z>hb[2]+.6&&y>hb[1]-.5&&y<hb[1]-.12){const k=Math.round(y*200);cnt[k]=(cnt[k]||0)+1}}
      const mk=+Object.keys(cnt).sort((a,b)=>cnt[b]-cnt[a])[0],SLr=mk/200;let zs=0;for(let i=0;i<n;i++)if(Math.abs(r0[i*3])<.05&&Math.abs(r0[i*3+1]-SLr)<.006&&r0[i*3+2]>zs)zs=r0[i*3+2];
      const S=(zs-hb[2])/.93,o0=new Float32Array(r0.length);for(let i=0;i<n;i++){o0[i*3]=r0[i*3]/S;o0[i*3+1]=6.98+(r0[i*3+1]-SLr)/S;o0[i*3+2]=.37775375+(r0[i*3+2]-hb[2])/S}
      C[w].ms=S;
      // 같은 자리 점 묶기 + 이웃 → 입술 선(y 6.96~7.0) 점이 윗입술인지 아랫입술인지 이웃 높이로 가른다
      const key=i=>Math.round(o0[i*3]*500)+','+Math.round(o0[i*3+1]*500)+','+Math.round(o0[i*3+2]*500),grp={},gid=new Int32Array(n);let gn=0;
      for(let i=0;i<n;i++){const k=key(i);if(!(k in grp))grp[k]=gn++;gid[i]=grp[k]}
      const nb=Array.from({length:gn},()=>new Set()),gy=new Float32Array(gn);for(let i=0;i<n;i++)gy[gid[i]]=o0[i*3+1];
      for(let t=0;t<ix.length;t+=3){const a=gid[ix[t]],b=gid[ix[t+1]],c=gid[ix[t+2]];nb[a].add(b).add(c);nb[b].add(a).add(c);nb[c].add(a).add(b)}
      const SL=6.98,low=new Int8Array(gn);   // 1 아래(턱 쪽), -1 위, 0 모름
      for(let g=0;g<gn;g++){const y=gy[g];if(y<SL-.014)low[g]=1;else if(y>SL+.014)low[g]=-1}
      for(let pass=0;pass<4;pass++)for(let g=0;g<gn;g++){if(low[g])continue;let s=0;for(const q of nb[g])s+=low[q];if(s>0)low[g]=1;else if(s<0)low[g]=-1}
      const cl=(x,a,b)=>Math.min(1,Math.max(0,(x-a)/(b-a)));
      for(let i=0;i<n;i++){const x=Math.abs(o0[i*3]),y=o0[i*3+1],z=o0[i*3+2];if(z<.78||x>.6||y<6.4||y>7.12)continue;const L=low[gid[i]];
        if(L>0){const hw=.25+.33*cl(SL-y,0,.3),fx=Math.cos(Math.min(1,x/hw)*Math.PI/2),fy=y>6.78?1:cl(y,6.42,6.78),fz=cl(z,.78,.95);const d=fx*fx*fy*fz;if(d>.01)D.push(i,-.115*d*S,-.02*d*S)}
        else if(L<0){const fx=Math.cos(Math.min(1,x/.25)*Math.PI/2),d=fx*fx*(1-cl(y,SL,SL+.11));if(d>.01)D.push(i,.03*d*S,0)}}
      C[w].mouth={A,o0:r0,D};
      let sz=0;for(let i=0;i<n;i++){const x=o0[i*3],y=o0[i*3+1],z=o0[i*3+2];if(Math.abs(x)<.06&&y>6.95&&y<7.02&&z>sz)sz=z}
      const hy=7.2910811,hz=.37775375,mg=new T.Group();K.B.head.add(mg);
      const dark=new T.Mesh(new T.SphereGeometry(1,16,10),new T.MeshBasicMaterial({color:0x2a0808}));dark.scale.set(.2,.14,.12);dark.position.set(0,SL-.07-hy,sz-.26-hz);mg.add(dark);   // 입 속(입술보다 훨씬 뒤)
      const teeth=new T.Mesh(new T.CylinderGeometry(.2,.2,.05,18,1,true,-.62,1.24),new T.MeshBasicMaterial({color:0xddd4c6,side:T.DoubleSide}));teeth.position.set(0,SL+.036-hy,sz-.075-.2-hz);mg.add(teeth);   // 윗니(입술 굽이를 따라 둥글게, 윗입술 뒤에 숨음)
      mg.scale.setScalar(S);mg.visible=false;C[w].mg=mg;
      if(w==='j')teeth.visible=false;   // 잭: 윗니는 그리지 않음(가운데만 튀어나와 보임)
      if(w==='o'){D.length=0;dark.visible=teeth.visible=false;   // 오크: 얼굴이 그림(웃는 입 선)이라 살을 움직이지 않고, 입 선 자리에 어두운 입을 소리만큼 벌려 그린다
        const om=new T.Mesh(new T.CircleGeometry(1,20),new T.MeshBasicMaterial({color:0x1c0d05}));om.position.set(0,0,sz+.012-hz);mg.add(om);C[w].om=om;C[w].omTop=SL+.1-hy}}
  }
  window.__mouth=(c,v)=>{const m=c.mouth;if(!m)return;const a=m.A.array;a.set(m.o0);for(let j=0;j<m.D.length;j+=3){a[m.D[j]*3+1]+=m.D[j+1]*v;a[m.D[j]*3+2]+=m.D[j+2]*v}m.A.needsUpdate=true;c.mg.visible=v>.06;if(c.om){const ry=.012+.075*v;c.om.scale.set(.1+.03*v,ry,1);c.om.position.y=c.omTop-ry}};
  // 소품: 동전(잭), 낙엽(오크). 반짝이는 2D로 그린다
  const coin=new T.Mesh(new T.CylinderGeometry(.036,.036,.006,20),new T.MeshBasicMaterial({color:0xffd040}));coin.visible=false;sc.add(coin);
  const leaf=new T.Mesh(new T.PlaneGeometry(.11,.06),new T.MeshBasicMaterial({color:0x6fbf3a,side:T.DoubleSide}));leaf.visible=false;sc.add(leaf);
  try{window.__TA.applyEnv(5)}catch(e){}
  window.requestAnimationFrame=()=>0;   // 게임 반복을 멈춘다(우리가 직접 그림)
  const r=window.__R;r.setSize(W,H,false);const cam=new T.PerspectiveCamera(42,W/H,.1,1500);
  const cv=document.createElement('canvas');cv.width=W;cv.height=H;const g=cv.getContext('2d');
  const L=tl.L.filter(e=>e.who||e.act),SEC=tl.L.filter(e=>e.sec);
  const NAME={j:['JACK','#5aa9ff'],o:['OAK','#9ad65a'],p:['PIXIE','#bfeaff'],jo:['JACK·OAK','#ffd34a']};
  const CAP={5:'칭찬…인가?',6:'보습 비결',9:'동전 실종',10:'모르는 척',12:'배신자 나무',15:'진지함',17:'정신 승리',20:'전과 있음',24:'도토리 경계 중',30:'웃었음',33:'명언',37:'오픈카의 꿈',43:'공손한 사과',47:'인정',53:'폭탄 선언',54:'동시 반응',55:'과학 (?)',57:'반짝이 테러',58:'칭찬 맞음',64:'쿨하게 수용',65:'칭찬… 맞죠?',69:'고민 중…',70:'동전은 안 돌려줌'};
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
    for(const w of WS){let v=0;for(const e of L){if(e.who&&e.who.includes(w)&&t>=e.t&&t<e.t+e.d&&e.env){const i=Math.floor((t-e.t)*30);v=Math.max(v,e.env[Math.min(e.env.length-1,i)]||0)}}C[w].mo=(C[w].mo||0)+(v-(C[w].mo||0))*.6;window.__mouth(C[w],window.__mt?window.__mt.v:Math.min(1,Math.pow(C[w].mo,.65)))}
    for(const w of WS)C[w].root.updateMatrixWorld(true);
    // 동전
    coin.visible=false;let coinP=null;if(ACT&&cu>.5){const u2=cu-.5,hp=wp('j','hand_r');coinP=new T.Vector3(hp.x+.02,hp.y+.08+.5*(1-Math.pow((Math.min(u2,.6)-.6)/.6,2)),hp.z+.05);if(u2<.6){coin.visible=true;coin.position.copy(coinP);coin.rotation.set(u2*38,0,.4)}}
    // 낙엽
    leaf.visible=false;if(e40){const u=t-(e40.t-.6);if(u>0&&u<3.4){const hp=wp('o','head');leaf.visible=true;leaf.position.set(hp.x+.2+.1*Math.sin(u*2.6),hp.y+.38-.42*u,hp.z+.28+.05*Math.cos(u*2.1));leaf.rotation.set(u*2.2,u*1.3,.6*Math.sin(u*2.6))}}
    // 카메라: 세 사람 머리(오크는 가지 끝까지)가 다 들어올 때까지 물러선다
    const e2=L.filter(e=>e.who&&e.t<=t+.05).pop();let sh=e2?e2.shot:'W',sw=e2?e2.who[0]:'o',st=e2?e2.t:0;
    if(t<3)sh='W';if(cur&&!cur.who)sh='W';if(e40&&t>e40.t-.6&&t<e40.t+e40.d)sh='W';
    if(e69&&t>e69.t-1.5&&t<e69.t){sh='F';sw='j';st=e69.t-1.5}
    const solo=sh==='F'||sh==='U';for(const w of WS)C[w].root.visible=!solo||w===sw;if(C.p.K.dust)C.p.K.dust.visible=C.p.root.visible;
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
    if(t<3.6){const a=sm(0,.5,t)*(1-sm(3,3.6,t));g.globalAlpha=a;stroke('잭·오크·픽시 자기소개',W/2,170,96,'#fff',14);stroke('JACK · OAK · PIXIE',W/2,240,44,'#ffd34a',10);g.globalAlpha=1}
    const ss=SEC.filter(s=>s.t<=t).pop();if(ss&&t>3.6){g.font='700 30px KR';g.textAlign='left';g.fillStyle='rgba(0,0,0,.45)';const lab='#'+ss.sec+' '+ss.title;const wd=g.measureText(lab).width;g.fillRect(40,40,wd+36,52);g.fillStyle='#fff';g.fillText(lab,58,77)}
    if(window.__faceCam)return cv.toDataURL('image/jpeg',.9);
    // 자막
    const subs=L.filter(e=>e.who&&t>=e.t-.05&&t<=e.t+e.d+.35);if(subs.length){const sim=subs.length>1&&subs.every(e=>e.sim);const one=sim?null:subs[subs.length-1];
      const en=sim?subs.map(e=>e.en).join('  /  '):one.en,ko=sim?subs.map(e=>e.ko).join('  /  '):one.ko;
      if(!sim){const [nm,col]=NAME[one.who];g.font='900 34px KR';const nw=g.measureText(nm).width;g.fillStyle=col;g.fillRect(W/2-nw/2-18,H-262,nw+36,48);g.fillStyle='#111';g.textAlign='center';g.fillText(nm,W/2,H-226)}
      stroke(ko,W/2,H-140,58,'#fff200',10);stroke(en,W/2,H-74,38,'#ffffff',8)}
    // 예능 자막
    for(const e of L){const cap=CAP[e.n];if(!cap||!e.who)continue;const u=t-e.t-(e.n===69?-1.5:.15);if(u<0||u>2.2)continue;const s=u<.18?.6+.4*u/.18*1.15:u<.3?1.15-(u-.18)/.12*.15:1;
      const heads=WS.filter(w=>C[w].root.visible).map(w=>{const v=wp(w,'head');v.y+=.08;v.project(cam);return [(v.x+1)/2*W,(1-v.y)/2*H]});
      const cand=[[W/2,150],[W*.22,170],[W*.78,170],[W*.22,520],[W*.78,520],[W/2,560]];let best=cand[0],bd=-1;
      for(const [cx,cy] of cand){let d=1e9;for(const [hx,hy] of heads){const ex=Math.max(0,Math.abs(cx-hx)-260),ey=Math.max(0,Math.abs(cy-hy)-150);d=Math.min(d,Math.hypot(ex,ey))}if(d>bd+1){bd=d;best=[cx,cy]}}
      g.save();g.translate(best[0],best[1]);g.rotate(-.04);g.scale(s,s);g.globalAlpha=1-sm(1.9,2.2,u);stroke(cap,0,0,84,'#ff5fa8',14);g.restore()}
    if(t>tl.end-1.2){g.fillStyle=`rgba(0,0,0,${sm(tl.end-1.2,tl.end,t)})`;g.fillRect(0,0,W,H)}
    return cv.toDataURL('image/jpeg',.9)};
},[POSE,tl,W,H]);
const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate',String(fps),'-c:v','mjpeg','-i','-','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p',OUT]);
if(process.env.FACE)await p.evaluate(w=>window.__faceCam=w,process.env.FACE);
const N=Math.round((t1-t0)*fps),st=Date.now();
if(process.env.MT){const fr=[];for(const w of ['j','o','p'])for(const a of [0,.7])for(const v of [0,.5,1]){await p.evaluate(o=>{window.__faceCam=o.w;window.__mt=o},{w,a,v});const d=await p.evaluate(t=>window.__frame(t),40);fr.push(Buffer.from(d.split(',')[1],'base64'))}fr.forEach((b,i)=>fs.writeFileSync(OUT+'_'+String(i).padStart(2,'0')+'.jpg',b));await b.close();process.exit(0)}
if(process.env.DBG)console.log(await p.evaluate(()=>{try{const {ENV,sunAt,localHour}=window.__TA;return JSON.stringify({fh:ENV.fixedHour,lh:localHour(),hs:ENV.hs,night:ENV.night,wx:ENV.wx,sun:ENV.sun,s15:sunAt(15),url:location.href})}catch(e){return 'x '+e.message}}));
if(process.env.SHOTS){for(const t of process.env.SHOTS.split(',')){for(const q of [+t-.2,+t-.1,+t])var d=await p.evaluate(t=>window.__frame(t),q);fs.writeFileSync(OUT+'_'+t+'.jpg',Buffer.from(d.split(',')[1],'base64'))}console.log(errs.slice(0,3));await b.close();process.exit(0)}   // 시험: SHOTS=초,초 로 그 시각 그림만 저장
for(let i=0;i<N;i++){const t=t0+i/fps;const d=await p.evaluate(t=>window.__frame(t),t);if(!ff.stdin.write(Buffer.from(d.split(',')[1],'base64')))await new Promise(r=>ff.stdin.once('drain',r));
  if(i%150===0)console.log(`${i}/${N} ${((Date.now()-st)/1000/(i+1)).toFixed(2)}s/장`)}
ff.stdin.end();await new Promise(r=>ff.on('close',r));console.log('끝',errs.slice(0,3));await b.close()})();
